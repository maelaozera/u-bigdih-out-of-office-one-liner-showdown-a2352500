"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
The line is a single warm, dry-humoured message a real person would
actually set as their auto-reply while away.
"""

import os

ENTRY_TEXT = (
    "Out of office until Monday. If it's urgent, it can wait; "
    "if not, it can also wait \u2014 back soon, sunburned and smiling."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
