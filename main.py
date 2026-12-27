#!/usr/bin/env python3
"""Write one polite rule for the shared office microwave to entry.txt.

The sign treats a soup splatter as modern art: ultra-polite in tone,
specific about the grievance everyone knows, and ending on the punch
that the next exhibition is not theirs to curate.
"""

import os

RULE = (
    "Dearest colleague, if your soup explodes across our microwave "
    "like a Jackson Pollock, please kindly wipe up your masterpiece "
    "before the next exhibition."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RULE)


if __name__ == "__main__":
    main()
