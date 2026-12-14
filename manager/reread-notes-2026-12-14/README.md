# Clue and note lines read again from the crops (2026-12-14)

Step 4 of the re-read. The six clue crops read on 2026-12-13 and the 101 "(Answers in …)" note lines
read blind on 2026-12-14 are recorded in run2's packets. The 13 note lines whose reading corrects the
shipped text are shipped again, with reason `reread`. Done by Claude for the owner. The owner's decision:
"Yes correct ocr errors." (2026-12-14, relayed by the PM session).

Run folder: `C:/Users/adeja/Projects/blitz-work/runs/collegian` (RUN). Code: xword-ocr `0.x` f73831e (#111)
and blitz main 7a2235e (#213).

1. `xword-ocr record-reads --proof RUN/proof/run2 --reads reads-clues.json`: 6 recorded, 1 changing the xd.
   That one is A28 of 1979-12-04, "Sheridan misspeaker" → "Sheridan's misspeaker". It is a new version of the
   packet (xd 65668f060a45), so the Readys given before no longer count. It needs a fresh Ready before it ships
   again. It is not shipped here, and its xd in `xd/` stays as it was shipped.
2. `xword-ocr record-reads --proof RUN/proof/run2 --reads reads-notes.json`: 99 recorded, 13 correcting a
   printed line, 2 not recorded. Packet files changed: 104 `review.json`, 1 `puzzle.xd` (1979-12-04), 0
   `ocr.json`. Running both again records nothing.
3. `blitz ship collegian --proof RUN/proof/run2 --batch collegian-1976-81 --repo . --no-site --write` wrote
   13 xds, one note line each (`reread.tsv`). It wrote 13 new provenance rows; the 229 rows already there
   are untouched. 13 editions were made again and 104 left unchanged. A second run writes 0.

Each of the 13 new provenance rows carries the following:
- `reread`: the line, the old and new text, and `by` "Claude for the owner" with the owner's words.
- The reading record: the crop's box on page.jpg and the two or three blind readings.
- `reform`: the earlier row's record of the publication rules, carried forward (`carried`, from 2026-12-13).
  The record is carried because the rules' lines are still in the xd.

Not changed, by decision:
- **A case doubted by the readers is kept as shipped.** This is the PM's decision ("Claude (PM), 2026-12-14";
  the owner may overrule it). A case-only change on a letter the readers doubted is not made: in this face
  the i of "in" prints like an I. So 1980-12-17, 1981-05-14 and 1979-11-29 stay as shipped. 1979-03-22 and
  1979-07-23 get their spelling fixed and keep "In". Each such row records `kept_case`.
- **1976-12-14 B11 and 1977-01-20 B9 are not recorded.** One reader was unsure of the page digit ("could be
  6 or 8"). Both lines stay as shipped, for the owner.
- **1979-03-08 is corrected and stays cut where the fold cuts it** ("…Collegian Classified").

The 1979-12-04 file `pipeline/ship/collegian-1976-81/as-shipped/collegian1979-12-04-L001.json` is removed.
Ship keeps as-shipped files only for puzzles that pass, and 1979-12-04 is now held until a fresh Ready. Its
`xd/` file and its `shipped.tsv` row are unchanged. The as-shipped file is written again when the puzzle
ships again.

Checked on a scratch copy first (`blitz-work/scratch-step4-1214`: run2's packets and this repo at 48afcf8),
with the same commands. The real run matches it byte for byte, apart from the write time (`at`) in the 13
re-shipped as-shipped files and in the ship record.

Files here:
- `reads-clues.json`, `reads-notes.json`: the reads as recorded. The crops are in
  `RUN/reread-2026-12-13/` and `RUN/reread-notes-2026-12-14/crops/`.
- `doubts.md`: each note line's readers' doubts. The word "case" or "letter" for each doubt is the
  recorder's classification of what the reader wrote.
- `reread.tsv`: the 13 corrected lines.

**Re-run with blitz main 17b1c53 (#214), 2026-12-14.** The first write listed each re-read line a second
time in the rows' `edits.packet`, credited to the AI reviewer's text review. Before the merge, the 13 rows
were written again in a new commit: the ship outputs were put back as they are on main, and the same
`ship --write` was run again. The 13 rows now credit each read to its reader (stage "read from the crop").
Nothing else changed: the xds, editions, `shipped.tsv`, `pipeline/edition.json` and `gxd-exports.tsv` are
identical to a21b207, and the 229 older rows are untouched. It was checked on scratch first, as before.
