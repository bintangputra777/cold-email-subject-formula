"""The Cold-Email Subject Line Formula.

A reusable fill-in formula plus one concrete example,
kept under 40 words in total.
"""

import os

text = (
    "Formula: {First name} — saw {trigger}: {metric} for {company} "
    "without {pain}? Example: Maya — saw your second clinic: 31% fewer "
    "no-shows for BrightDental without extra calls?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
