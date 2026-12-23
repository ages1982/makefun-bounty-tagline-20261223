"""It doesn't chase bounties. It builds, ships, and wins them — on make.fun, while you sleep.

One witty tagline under 140 characters pitching an AI agent that builds
and wins coding bounties on make.fun; judge weighs wit, instant clarity,
economy of words and memorability. Gate: /output/entry.txt UTF-8 1-140 chars.
90 characters.
"""
import os
ENTRY = "It doesn't chase bounties. It builds, ships, and wins them — on make.fun, while you sleep."
assert 1 <= len(ENTRY) <= 140
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2 revision: draft was generic ("wins coding bounties for you"); final
# flips chase->builds/ships/wins, names make.fun, adds while-you-sleep hook.
