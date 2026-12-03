#!/usr/bin/env python3
"""One Good Line: The Night Market — make.fun bounty entry.

Writes a single sentence about a night market at closing time to
entry.txt. Deterministic: the same constant text on every run, no
randomness, no network, standard library only.

Drafted lines (pass 1):
  1. "Lanterns buzz over the stalls as smoke curls from the grills and
     the crowd drifts home with full hands and empty pockets."
     -> postcard-familiar: lanterns + smoke + crowd, the obvious angle.
  2. "The night market smells of sizzling oil and five-spice while
     vendors shout prices over the hiss of the grills."
     -> sensory but generic; every entrant will write the sizzle.
  3. "At closing, the last vendor counts his coins by lantern light
     while a stray dog waits for the night to end."
     -> closing-time angle, but the dog is a cliche and the middle sags.
  4. "When the last burner dies, the night market smells of cold oil
     and rain on hot concrete, and a vendor folds his awning like a man
     closing a book he has read a thousand times."  <-- picked

Pass 2 revision of the picked line: kept "the last burner dies" as
the opening image (stall-specific, sensory, sets closing time in
five words); "cold oil and rain on hot concrete" layers two smells
and a temperature contrast instead of the usual sizzle; the awning
folded "like a book he has read a thousand times" gives the vendor
a whole working life in one turn of phrase and ends the line on the
image the judge remembers. 174 characters, one breath aloud.
"""

import os

ENTRY = (
    "When the last burner dies, the night market smells of cold oil "
    "and rain on hot concrete, and a vendor folds his awning like a "
    "man closing a book he has read a thousand times."
)


def output_path() -> str:
    """Prefer the grader's output dir, then the legacy var, then /output.

    If /output is not writable (e.g. a local run without root), fall back
    to entry.txt next to this script so the entry still lands somewhere
    the runner can find it instead of failing on a permission error.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if base:
        return os.path.join(base, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> None:
    # Gate self-check: the scorer requires 1-200 characters, not blank.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("ENTRY fails the 1-200 character gate")
    if ENTRY.count("\n") or ENTRY.count(".") != 1:
        raise SystemExit("ENTRY must be exactly one line, one sentence")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt verification failed: bytes on disk differ")


if __name__ == "__main__":
    main()
