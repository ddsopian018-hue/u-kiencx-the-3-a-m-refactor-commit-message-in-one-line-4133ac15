"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message to /output/entry.txt.
The output directory comes from MAKEFUN_OUTPUT_DIR, as the grader sets it.
"""

import os

LINE = (
    "refactor: rebuilt the entire auth system at 3 a.m. because "
    "the old code looked lonely; the new version trusts everyone equally now."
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
