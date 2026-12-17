"""Self-incriminating bug-report subject line entry.

Writes one line to /output/entry.txt (the judged artifact).
Candidates were drafted and sparred against the published judge brief:
general-audience laugh, unmistakable reporter blunder, one-breath read,
turn on the last words, concrete fresh detail. The printer line won over
dentist-snooze, thumb-screenshots, and password-backwards variants for
its visual escalation: birthday card, napkin, optimism.
"""
import os

LINE = "Bug: printer jammed again after I fed it a birthday card, a napkin, and optimism"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
