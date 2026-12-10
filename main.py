"""Entry for make.fun bounty u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes one line to /output/entry.txt: the sentence my mom has repeated
ten thousand times, word for word the way she says it, at the dinner table.
Python 3.13, standard library only. Deterministic: every run writes the
same bytes.
"""

import os

LINE = "回来吃饭！菜都热两遍了，你爸筷子都拿起来三回了，再不回就剩盘子底了！"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
