# SPDX-License-Identifier: MIT
"""One-line recipe for the perfect bowl of ramen.

Writes the single-line entry text to entry.txt in the output
directory when run. The recipe chars its aromatics, simmers a
chicken-back broth, and finishes with yuzu zest grated at the
table so the citrus aroma lands before the first sip.
"""

import os

RECIPE = (
    "Char 1 onion+60g ginger, simmer with 600g chicken backs in 1.2L water 2h, "
    "salt to 1%; cook 120g straight noodles 75s, top shoyu egg and yuzu zest "
    "grated tableside so the citrus hits first."
)


def output_dir():
    """Return the directory the entry file should be written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(f"wrote {len(RECIPE)} chars to {path}")
    return path


if __name__ == "__main__":
    main()
