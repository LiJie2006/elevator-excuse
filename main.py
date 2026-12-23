"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your
Elevator Gave for Stopping Between Floors".

Caught between floors with a captive audience, the elevator explains
itself in a single line. Run the module to hear it; point
MAKEFUN_OUTPUT_DIR at a folder to also keep the excuse in entry.txt.
"""

import os
import sys

ENTRY = (
    "I didn't stop between floors; I was giving you a private balcony "
    "tour of the building's best-kept secret: cables."
)


def announce() -> None:
    # Ding. Doors stay closed; the excuse does the talking.
    sys.stdout.write(ENTRY + "\n")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    announce()
