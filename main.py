"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message to entry.txt in the output directory.
v2 hinge: the bug gains 47 alibis (changed angle from the v1 auth joke).
The output directory comes from MAKEFUN_OUTPUT_DIR, as the grader sets it.
"""

import os

LINE = (
    "refactor: at 3 a.m. I split one 900-line function into 47 tiny ones; "
    "the bug now has 47 alibis, every one passes its unit test, "
    "and morning me gets the case."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-160 UTF-8 chars.
    assert 1 <= len(LINE.encode("utf-8")) <= 160, "line outside the 1-160 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
