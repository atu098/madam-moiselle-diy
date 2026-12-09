"""How to Make Madam Moiselle Perfume - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = (
    "Mix 70 ml perfumer's alcohol with bergamot 10 drops, mandarin 8, orange blossom 6, "
    "Turkish rose 10, jasmine 6, ylang 4, mimosa 3, patchouli 5, vanilla 4, vetiver 3, "
    "tonka 2. Macerate 4 weeks in the dark; patch-test before wearing."
)


MAX_CHARS = 280  # the competition gate: entry.txt must be 1..280 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..280 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
