"""Birthday Card, Napkin, Optimism — a self-incriminating bug line.

The judged artifact is a single subject line in /output/entry.txt.
Revision pass: I re-tested the finalist against the brief — instant
general-audience laugh, the reporter plainly at fault, readable in
one breath, and a turn saved for the final word. Dentist, screenshot
and password variants explained their joke; the printer line shows
it instead, escalating from birthday card to napkin to optimism.
No trailing full stop: a subject line should end on the punch word,
not on punctuation, so the file content stays exactly as entered.
"""
from pathlib import Path

# Assembled from its three escalating feeds so the exact entered
# wording is obvious — and impossible to drift — at a glance.
_FEEDS = ("a birthday card", "a napkin", "optimism")
LINE = (
    "Bug: printer jammed again after I fed it "
    + ", ".join(_FEEDS[:2])
    + f", and {_FEEDS[2]}"
)

_OUTPUT = Path("/output/entry.txt")


def main() -> None:
    _OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    _OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
