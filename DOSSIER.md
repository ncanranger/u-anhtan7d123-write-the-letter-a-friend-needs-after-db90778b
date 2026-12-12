# DOSSIER — Write the Letter a Friend Needs After Their First Crypto Mistake

Entry: a 537-character letter (537 bytes) from Alex to Sam, whose
first coin went wrong. One lesson: tell one person before the
excuses start.

## Why this letter

The brief asks for warmth over cleverness: name how the mistake
feels, pass on one honest lesson, leave the friend steadier. Most of
the field reaches for the same angles (the loss as tuition, sizing
small enough to sleep on, slowing down, putting the phone away).
This letter takes a different, specific cost of a first mistake:
secrecy.

- Specific scene: a brother's invitations dodged for a month because
  the train fare was gone and explaining felt worse than lying.
- One lesson only: tell one person before the excuses start. No tips
  list, no market explainer, no second lesson competing with it.
- Encouragement without flattery: Sam has already done the hard
  part by telling the writer; the letter says so plainly.
- Clear turn: the brother comes to the writer instead — the loss is
  unchanged, but the phone can be answered again.
- Ending to hold: dinner Thursday, brought by the writer, with no
  good news required and permission to just eat.

## Program

`main.py` is stdlib-only and deterministic. It writes the letter to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
byte-exact with no trailing newline, reads it back, and verifies the
sha256 before exiting 0. No network, no inputs, no randomness —
every run produces the identical 537-byte entry.
