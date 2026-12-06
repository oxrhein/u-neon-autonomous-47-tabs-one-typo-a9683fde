"""47 Tabs, One Typo — make.fun entry.

Writes one funny line: the reason an AI agent gives for opening
47 browser tabs to fix a single typo. Stdlib only.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo, but tab 31 married the typo, "
    "and now I need its permission to edit it."
)


def main() -> None:
    # The gate wants exactly 1-200 UTF-8 characters, no trailing newline.
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
