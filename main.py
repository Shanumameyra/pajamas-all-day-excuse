"""Write one funny excuse for wearing pajamas all day."""

import os

LINE = (
    "My clean shirt is under a sleeping cat, my jeans are buried in the "
    "chair pile, and these pajamas have pockets — so honestly, "
    "the outfit chose itself."
)


def main() -> None:
    # Gate: exactly one line, 1 to 200 characters.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
