"""Every page of a Daily Collegian issue, as a page folder for xword-ocr's folder source (pages.tsv).

The Collegian's scans are on Penn State's newspaper archive (panewsarchive.psu.edu, LCCN sn85054904), served
over IIIF. archive.org and a ready page folder are xword-ocr's sources; this archive is neither, so this is the
per-publication code design/rethink.md section 2b allows: it writes a page folder, and the harvest reads that.

One issue a date: its key is `collegian-pages-<date>` (distinct from the crop folder in collegian-scans, whose
items are `collegian-<date>`), its pages in the archive's order, a page's leaf = its seq - 1. Each image is
the archive's page scaled to WIDTH pixels wide (about half the native 4900): grids, keys and print stay
readable and a page is about a megabyte. The archive's full size is in the note.

    uv run python rules/fetch_pages.py <out folder> <date> [<date> ...] [--dates-file f]

Manifests are read from collegian-scans/cache/manifest/<date>.json when there, else fetched. A page already
saved is not fetched again. Writes <out>/pages.tsv (all issues saved so far, in date and seq order).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = "https://pana.ulprod.k8s.libraries.psu.edu"
LCCN = "sn85054904"
WIDTH = 2400
HEAD = {"User-Agent": "EPP-blitz collegian harvest (research; github.com/EveryPuzzleProject)"}
MANIFESTS = Path.home() / "Projects" / "collegian-scans" / "cache" / "manifest"
COLS = ["file", "issue", "date", "page", "url", "captured", "note"]


def get(url: str, tries: int = 4) -> bytes:
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=HEAD), timeout=120).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))
    raise RuntimeError(url)


def manifest(date: str) -> dict:
    f = MANIFESTS / f"{date}.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    return json.loads(get(f"{BASE}/lccn/{LCCN}/{date}/ed-1.json"))


def issue_key(date: str) -> str:
    return f"collegian-pages-{date}"


def pages_of(date: str) -> list[dict]:
    out = []
    for i, c in enumerate(manifest(date)["sequences"][0]["canvases"], 1):
        svc = c["images"][0]["resource"]["service"]["@id"]
        out.append({"seq": i, "iiif": BASE + svc, "w": c["width"], "h": c["height"],
                    "url": f"{BASE}/lccn/{LCCN}/{date}/ed-1/seq-{i}/"})
    return out


def save(out: Path, date: str, p: dict) -> dict:
    rel = f"{date}/seq-{p['seq']}.jpg"
    f = out / rel
    if not f.exists() or f.stat().st_size == 0:
        f.parent.mkdir(parents=True, exist_ok=True)
        data = get(f"{p['iiif']}/full/{WIDTH},/0/default.jpg")
        tmp = f.with_suffix(".part")
        tmp.write_bytes(data)
        tmp.replace(f)
        time.sleep(0.3)
    return {"file": rel, "issue": issue_key(date), "date": date, "page": str(p["seq"]), "url": p["url"],
            "captured": time.strftime("%Y-%m-%d"),
            "note": f"the archive's page {p['w']}x{p['h']} scaled to {WIDTH} px wide (IIIF full/{WIDTH},)"}


def write_tsv(out: Path) -> int:
    """pages.tsv from what is on disk and in rows.jsonl (the rows saved so far)."""
    rows = {}
    rl = out / "rows.jsonl"
    if rl.exists():
        for line in rl.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if (out / r["file"]).exists():
                rows[r["file"]] = r
    order = sorted(rows.values(), key=lambda r: (r["date"], int(r["page"])))
    lines = ["\t".join(COLS)] + ["\t".join(r[c] for c in COLS) for r in order]
    (out / "pages.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return len(order)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("dates", nargs="*")
    ap.add_argument("--dates-file")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    dates = list(a.dates)
    if a.dates_file:
        dates += [l.split("\t")[0] for l in Path(a.dates_file).read_text(encoding="utf-8").splitlines()
                  if l[:2].isdigit()]
    t0 = time.time()
    jobs = [(d, p) for d in dict.fromkeys(dates) for p in pages_of(d)]
    print(f"{len(jobs)} pages of {len(set(dates))} issues", flush=True)
    rl = (out / "rows.jsonl").open("a", encoding="utf-8")
    done = fail = 0
    with ThreadPoolExecutor(a.workers) as ex:
        for r in ex.map(lambda j: _safe(out, *j), jobs):
            if r is None:
                fail += 1
            else:
                rl.write(json.dumps(r) + "\n")
                done += 1
            if (done + fail) % 100 == 0:
                rl.flush()
                print(f"  {done + fail}/{len(jobs)} ({fail} failed) {time.time() - t0:.0f}s", flush=True)
    rl.close()
    n = write_tsv(out)
    print(f"saved {done}, failed {fail}, pages.tsv {n} rows, {time.time() - t0:.0f}s")
    return 1 if fail else 0


def _safe(out, date, p):
    try:
        return save(out, date, p)
    except Exception as e:
        print(f"  {date} seq {p['seq']}: {e}", file=sys.stderr, flush=True)
        return None


if __name__ == "__main__":
    sys.exit(main())
