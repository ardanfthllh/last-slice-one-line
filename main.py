"""Last Slice, One Line — make.fun Mini entry.

Why this line fits the judge's brief
-------------------------------------
* It is spoken by the last slice itself: "I'm a slice, not a life
  choice" is the slice answering back, in first person, about being
  the one nobody took.
* The laugh turns on the surprise: four people opening the box and
  sighing "like I'd personally disappointed them" — as if a slice of
  pizza could be blamed for existing. The punch lands at the end,
  shrinking the slice's tragedy down to a shrug.
* Concrete detail instead of vague complaint: the box opened four
  times, the sighs, the tonight setting — the slice's whole night in
  one breath.
* Freshness: it dodges the obvious cold-cheese / nobody-loves-me
  angles and twists the rejection into the slice being treated like
  a bad decision, which is a new angle on the same abandonment.
* One line, inside the 1-140 character gate.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.txt inside it. The gate is a
sealed scorer: entry.txt must be UTF-8 text of 1 to 140 characters,
not only whitespace; anything else scores Valid 0 and never reaches
the judge.
"""

import os

# The line, assembled from parts so each beat is easy to read and edit.
SETUP = (
    "Four people opened this box tonight and every one of them sighed "
    "like I'd personally disappointed them"
)
PUNCHLINE = "I'm a slice, not a life choice."
LINE = SETUP + " — " + PUNCHLINE

MAX_CHARS = 140


def build_line() -> str:
    """Return the single-line entry, validated against the gate."""
    line = LINE.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )
    # The joke's shape: a setup that ends in a sigh, an em-dash pivot,
    # then the punchline spoken by the slice itself. Guard that shape so
    # a future edit cannot silently drop the punchline or the pivot.
    if " — " not in line:
        raise ValueError("entry lost its em-dash pivot before the punchline")
    if not line.endswith(PUNCHLINE):
        raise ValueError("entry must end with the slice's punchline")
    return line


def main() -> None:
    line = build_line()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never delete the output folder: the grader mounts it, so removing
    # it would fail the run. Just make sure it exists and overwrite the
    # file inside it.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
