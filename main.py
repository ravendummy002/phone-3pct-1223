"""Your Phone at 3%: a one-line comedy entry.

Writes one original sentence, spoken by a phone at 3% battery,
to entry.txt in the output directory named by the kit contract.
"""

import os

LINE = (
    "I'm at 3%, your bank's verification code is on its way to me, "
    "and this transfer is about to become a trust exercise."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("the line must be between 1 and 140 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
