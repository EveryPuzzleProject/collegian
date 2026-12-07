"""rules/pins.tsv: the key pairings a person settled, for the harvest to keep (blitz harvest pair; formats/issue-folder.md).

From collegian-scans answer_keys.jsonl (the key saved for each puzzle: the matcher's pick the owner accepted, or the
owner's own on /answers; the same pairings as the `answers` column of its pages.tsv), in the terms of the full-page
folder (rules/fetch_pages.py): the puzzle's issue and leaf (seq - 1), the key's issue, scan, leaf and box, scaled
from the archive's native pixels to the folder's page width. Puzzles whose key the owner called not printed are
pinned with no key (key_leaf -1).

    python rules/make_pins.py [collegian-scans folder]
"""
import json
import sys
from pathlib import Path

WIDTH = 2400
scans = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Projects" / "collegian-scans"
rows = ["issue\tleaf\tkey_issue\tkey_source\tkey_scan\tkey_leaf\tkey_box\tby\tnote"]
calls = {}
for l in (scans / "answer_decisions.jsonl").read_text(encoding="utf-8").splitlines():
    if l.strip():
        d = json.loads(l)
        calls[d["id"]] = d
pins = {}
for l in (scans / "answer_keys.jsonl").read_text(encoding="utf-8").splitlines():
    if not l.strip():
        continue
    k = json.loads(l)
    f = WIDTH / k["page_size"][0]
    x, y, w, h = k["region"]
    box = [round(x * f), round(y * f), round((x + w) * f), round((y + h) * f)]
    c = calls.get(k["id"])
    by = "the owner (/answers)" if c and c["verdict"] == "key" else "the matcher, accepted by the owner (/answers)"
    pins[(k["date"], k["puzzle_seq"])] = (f"{k['date']}\t{k['puzzle_seq'] - 1}\t{k['issue']}\tfolder\tcollegian-pages-{k['issue']}\t"
                                          f"{k['seq'] - 1}\t{json.dumps(box)}\t{by}\tcollegian-scans answer_keys.jsonl {k['id']}")
for i, c in calls.items():
    if c["verdict"] == "none" and (c["date"], c["seq"]) not in pins:
        pins[(c["date"], c["seq"])] = (f"{c['date']}\t{c['seq'] - 1}\t\tfolder\t\t-1\t\tthe owner (/answers)\t"
                                       "no key printed (or not in the archive): collegian-scans answer_decisions.jsonl")
rows += [pins[k] for k in sorted(pins)]
(Path(__file__).parent / "pins.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
print(len(rows) - 1, "pins")
