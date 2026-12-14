# Re-ship for the publication rules (2026-12-13)

The owner gave the go on 2026-12-14. This is the run that applied the rules in `fixes/fixes.toml`
(Feature "Crossword" from 1977-12-01; the "(Answers in …)" note line) to the shipped Collegian puzzles. The
rules were applied by Claude for the owner.

Run folder: `C:/Users/adeja/Projects/blitz-work/runs/collegian`. Code: xword-ocr `0.x` fff5226 (#108) and
blitz main cb60bf6.

1. `xword-ocr apply-rules --proof RUN/proof/run2 --fixes fixes/fixes.toml` changed 548 of 797 packets in
   place (no rebuild). A second run changed 0. Log: `RUN/logs/apply-rules-2026-12-13.log`. Before the
   run, the text files of every packet were backed up in `RUN/proof/run2-text-before-apply-rules-2026-12-13/`.
2. `blitz ship collegian --proof RUN/proof/run2 --batch collegian-1976-81 --repo . --reform --write` (it reads
   the review site) wrote 82 xds. Editions: 95 made again, 22 unchanged. A second run wrote 0 xds and
   left all 117 editions unchanged.

| check | expected (12-13 scratch run) | actual |
|---|---|---|
| shipped after the rules, without `--reform` | 117 stay shipped | 117 |
| re-ship with `--reform` | 82, all only with `--reform` | 82, none without |
| the rule each re-ship's reform row names | 42 Feature, 75 notes | 42 Feature, 75 notes (7 Feature alone, 40 note alone, 35 both) |
| provenance rows with `reform` | 82 | 82 |
| xds and editions with "Answers in …" | 101 / 101 | 101 / 101 |
| second `--write --reform` | 0 changed | 0 |

The real run's xd/ and edition/ match the 12-13 scratch run byte for byte. In provenance only the packet path
differs.

`reshipped.tsv` lists the 82 re-shipped puzzles and the rule behind each. The screenshots are of the local
proof page (`tools/review_dev.py` over the run's packets and this ship record):
- `collegian1978-09-15-L001-*`: a Feature carry. The checks box and "why it still counts" name the rule.
  The Feature header shows its source (the publication rule).
- `collegian1977-01-20-L001-*`: a notes carry. Line B9 "(answers on page 8)" shows its crop and is
  "labelled and kept by a publication rule". The ship section shows the note in the xd and in the edition.

Left for later: the six re-read crops of 2026-12-13 (`collegian-reread-6-result`). Five sources are to be
recorded, and 1979-12-04 A28 is to re-ship as "Mrs. —: Sheridan's misspeaker". Both wait for an xword-ocr
command that records a read crop in a packet in place.
