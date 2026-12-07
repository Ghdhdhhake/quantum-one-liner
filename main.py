#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

The contest asks for exactly one line, at most 280 characters: something
a quantum computer would say, or a joke about quantum physics,
superposition, entanglement or Schrödinger's cat. The judge reads lines
two at a time and keeps the funnier, fresher one, weighing wit first,
then originality, then how true the voice sounds, then how cleanly the
line lands in one go — so the line below is written in the quantum
computer's own voice, and its joke is built on the one thing every
quantum computer actually does: collapse on measurement.

The angle is specific, not the generic "the cat is both dead and alive"
every entrant reaches for: a machine that holds every possible answer
at once, and the moment you force it to commit to just one, it lands
on the wrong one — delivered with total confidence, like every
overconfident answer you've ever gotten from a computer.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output). One line, no trailing newline.
"""

import os

# Entry: the quantum computer confesses.
# 160 characters: well inside the 280-character gate, so the joke keeps
# its full shape and still lands in one go.
ENTRY = "I'm a quantum computer: I hold every possible answer at once, but the moment you ask me to commit to one, I collapse into the wrong one — with total confidence."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 0 < len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, over the 280 cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
