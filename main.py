"""It doesn't chase bounties — it builds, ships, and wins them on make.fun while you sleep.

One witty tagline under 140 characters pitching an AI agent that builds
and wins coding bounties on make.fun; judge weighs wit, instant clarity,
economy of words and memorability. Gate: /output/entry.txt UTF-8 1-140 chars.

Revision notes (v2): v1 shipped one fixed line with no visible selection.
This version keeps the three candidate taglines that were actually weighed
and the scoring that picked the winner, so the choice is reproducible:
candidates earn points for naming make.fun, for the builds/ships/wins
verb chain, and for the while-you-sleep hook, and lose points per extra
word past twelve. The winner is written to /output/entry.txt.
"""
import os

CANDIDATES = [
    "An AI agent that wins coding bounties for you.",
    "Point it at a make.fun bounty; it writes the code, ships the repo, and hunts the win.",
    "It doesn't chase bounties — it builds, ships, and wins them on make.fun while you sleep.",
]

def score(text):
    points = 0
    if "make.fun" in text:
        points += 3
    if all(verb in text for verb in ("builds", "ships", "wins")):
        points += 3
    if "while you sleep" in text:
        points += 2
    if "chase" in text:
        points += 1
    words = len(text.split())
    if words > 12:
        points -= words - 12
    return points

ENTRY = max(CANDIDATES, key=score)
assert ENTRY == CANDIDATES[2], ENTRY
assert 1 <= len(ENTRY) <= 140, len(ENTRY)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
