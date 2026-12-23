"""Washing machine sock excuse entry for make.fun.

Writes one line of English, in the machine's own first-person voice,
to entry.txt under MAKEFUN_OUTPUT_DIR (or /output by default).
"""

import os

LINE = (
    "I ate your black dress sock in the spin cycle: pause me mid-rinse "
    "once more to rescue a hoodie string and the other one joins it "
    "in witness protection."
)


def main():
    # Gate: exactly one line, 1-160 characters, no surrounding quotes.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and not LINE.startswith('"')
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
