# The Daily Collegian: editorial notes

How the Collegian prints its crosswords and how we transcribe them. The text step and the AI
proof reviewer read this file after their own instructions (xword-ocr `textstep.instructions`,
`proofreview.instructions`: `editorial.md` beside `fixes/`); reviewers can check a
transcription against it. The publication's rules that code applies (no title from December
1977, the standing byline, the keys never printed) are in `fixes/fixes.toml`, not here.

Each note: what the paper does, how we transcribe it, and where it was settled.

- **Printer's typos in clues and headers.** The Collegian's clues were set quickly and carry many plain
  typos; run2's AI review asked about one on 38 puzzles and nothing else (manager's report
  2026-11-10, kind 4: "Wahs out", "Explosive mountian"). Two kinds of change are kept apart.
  A reading fix, where the scan or the OCR was bad, makes our text match the print: it is
  welcome and automatic. A correction of a good scan where the original has a mistake is always
  recorded and never edited into our text: the xd here stays as printed, and the correction is
  proposed in review (the word as printed, the word meant, the crop as evidence) and applied at
  the gxd export, as gxd's editorial (the corpus's rule, EDITORIAL.md: obvious mistakes are
  corrected to what was meant; nothing the publisher did on purpose is changed). (Alex,
  2026-11-11.)
- **What is a plain typo.** A wrong, extra, missing or transposed letter set cleanly in type,
  or a small word printed twice, where only one word can have been meant: the answer and the
  rest of the clue bear it out ("cockail" for cocktail). Not a plain typo, and a question for a
  person: a clue where more than one word could have been meant or words are missing, and a
  clue that doesn't answer its slot at all (another clue's text, a constructor's slip).
- **What the publisher did on purpose stays.** Puzzles have gimmicks (missing or extra letters,
  pun spellings, several letters in one square, dialect), so an odd spelling may be the point:
  check whether the answer grid only works with it. When you can't tell a typo from wordplay,
  propose nothing, say it's a close call, and a person decides.
- **Only propose what you can see in the scan.** A doubtful word with no crop to check is a
  question for a person.
- **A letter the answer key misprints** is different: it is corrected in review, and recorded as
  a correction of the print, not a reading fix (the square, the letter the key printed, the
  letter it was corrected to, the key's crop as evidence), so the xd carries a note of it. The
  keys are small and, from 1979, typewritten (E reads as B, F as P: `fixes/fixes.toml`,
  `key_entries`), so a letter the crossings contradict is far more often a misreading than a
  misprint: only a letter the crop shows plainly, with both crossing clues against it, is one.
  (Alex, 2026-11-11.)
- **"Crossword" over the grid is the feature's name, not a title.** From 1978 the puzzle runs under a
  banner, "Crossword by Mike Shenk" (sometimes with the answers line after it). "Crossword" is the
  name of the feature: transcribe it as `Feature: Crossword` and the puzzle as untitled (no `Title`),
  with the byline as `by Mike Shenk`. Don't ask whether "Crossword" is the title; ask only when some
  other words stand where a title would. The edition may give the feature's name as the Title, as a
  fallback (blitz `design/ship.md`, "A Title from the feature heading"). (Alex, 2026-12-13.)
- **Text printed with the puzzle goes in Notes, the answers note included.** The owner's words: "in
  general if there's text printed with the puzzle it can/should go in Notes … include it at this level,
  then potentially drop it as an editorial review later." So "(Answers in tomorrow's Collegian
  Classifieds)" and "(answers on page 6)" go in every edition's Notes where printed, spelled as read:
  `fixes/fixes.toml` `[[publication.note_line]]` labels the note and splits it off the byline's line it
  was read into. (Alex, 2026-12-13, in the PM session's chat; relayed by the PM session, then by the
  "Blitz process automation" session, to the Collegian batch manager.)
- **An AI reviewer's own re-review is enough to settle its Not ready.** A Not ready that the same AI
  reviewer withdraws on its own later re-review doesn't go to the owner; his words: "re-review is
  enough". The 43 shipped on 2026-12-13 after the re-review of the 86 stand. (Alex, 2026-12-13, in the
  PM session's chat; relayed by the PM session, then by the "Blitz process automation" session, to the
  Collegian batch manager.)
