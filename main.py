#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — a make.fun entry.

Writes one original newspaper headline about crypto's last day to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Gate (kit RULES.txt): UTF-8 text, 1-200 characters, not only
whitespace, one line. The judge (z-ai/glm-5.3-flash, briefed as a
veteran newspaper editor with a taste for dark humor) weighs, in
order: plainly a newspaper headline from crypto's last day; the
funniest of the two; the sharpest of the two; reads like a real
newspaper headline in voice and structure; delivers its point in one
line without explanation. Ranking tie-breaks favour the smaller text,
then the earlier receipt, so the line is kept as short as the joke
allows.
"""

import hashlib
import os
import sys

# The headline, written for this bounty. Setup: the obituary
# convention — a death notice, "crypto dies". Payoff: the bereaved
# family's request follows the obituary formula "in lieu of flowers",
# but what they ask for is "buy the dip", the one crypto catchphrase
# that outlived the market it describes. No "to zero", no "HODL",
# no "not financial advice", no "WAGMI" — the turn is the funeral
# formula itself being spent on the dip. Original, not copied from
# any house anchor text or from another entry in this bounty.
ENTRY = "Crypto dies; family asks that in lieu of flowers, you buy the dip"


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside
    # 1-200 characters, so refuse to write a bad file rather than
    # hand one in.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Judge brief: one line, crypto's last day at its centre (the
    # death notice, the family, the dip); no throat-clearing setup,
    # no explained punchline; no hashtag or stage direction. Kept
    # short on purpose: the ranking tie-break prefers the smaller
    # text.
    assert "\n" not in ENTRY, "must be one line"
    assert "#" not in ENTRY and "[" not in ENTRY, "no hashtag or stage direction"
    assert "Crypto dies" in ENTRY and "buy the dip" in ENTRY, "setup and payoff present"
    # A headline, not a sentence: no trailing full stop, no leading
    # or trailing whitespace that would smuggle a blank line past
    # the gate.
    assert not ENTRY.endswith("."), "headlines carry no trailing full stop"
    assert ENTRY == ENTRY.strip(), "no leading or trailing whitespace"
    # Exactly one semicolon: the death notice and the family's
    # request are the headline's two halves, joined once — a second
    # clause break would dilute the punchline into a list.
    assert ENTRY.count(";") == 1, "must be exactly two halves joined by one semicolon"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    data = ENTRY.encode("utf-8")
    # Read-back verification: the file the grader reads must be exactly
    # the text the asserts above approved — a write that silently
    # re-encoded or truncated the line would otherwise pass unnoticed.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt on disk differs from ENTRY"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()} (read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
