# Name the Robot Band entry (Python 3.13, standard library only).
# Writes one funny robot band name plus a few words on its hit song
# to /output/entry.txt. Deterministic: the same fixed line on every
# run, no clock, no randomness, no network, no model call.
# Gate: 1-200 UTF-8 characters, not only whitespace.
# Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# One line: a band of self-checkout machines, whose hit single is the
# machine's own immortal catchphrase. The first laugh is recognition —
# everyone has fought one of these machines. The second laugh lands in
# the kicker: six years at number one, and nobody has ever managed to
# bag the thing. No filler, no explaining the joke. The joke is built
# from the machines' own words, so it reads as one line, not two jokes
# glued together.
ENTRY = (
    "The Self-Checkout Machines \u2014 hit single "
    "'Unexpected Item in the Bagging Area' has been number one "
    "for six years. Nobody has ever successfully bagged it."
)

os.makedirs(OUTPUT_DIR, exist_ok=True)
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY.strip(), "entry must not be only whitespace"
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
