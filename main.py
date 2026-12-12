#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short letter to <output>/entry.txt, where <output> is
$MAKEFUN_OUTPUT_DIR or /output. The letter's one lesson: tell one
person before the excuses start — hiding a first loss costs more
than the loss, because secrecy starts costing you your people.

Stdlib only, deterministic, no network. The letter is 537 characters,
inside the 1-700 character gate, written byte-exact with no trailing
newline, then read back and verified against its pinned sha256.
"""

import hashlib
import os
import sys

LETTER = (
    "Hey Sam,\n"
    "\n"
    "I'm glad you told me your first coin went wrong. After mine did, "
    "I kept telling my brother I was busy whenever he asked me round. "
    "I couldn't afford the train, and I didn't want to explain why. "
    "A month went by like that.\n"
    "\n"
    "When I finally told him, he came to mine instead. The loss was "
    "the same, but I could answer the phone again. That's the lesson "
    "I'd pass on: tell one person before the excuses start.\n"
    "\n"
    "You've already done that. Come Thursday and I'll bring dinner; "
    "no good news required. We can talk, or just eat.\n"
    "\n"
    "Love, Alex"
)
LETTER_SHA256 = "303d5abb2d785614de1e568fc1e019209064dd3d4ce8fa6ea27625e35ae86a9d"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LETTER.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    if digest != LETTER_SHA256:
        print(f"entry.txt sha256 {digest} != expected", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} bytes sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
