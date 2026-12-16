"""Write one funny, realistic prediction about the world in 2030."""

import os

LINE = (
    "By 2030, our family robot will remember every birthday, allergy "
    "and secret, yet still call Dad by the dog's name at dinner."
)


def main() -> None:
    # Gate: one line, 1-160 characters, not only white space.
    assert LINE.strip() == LINE and "\n" not in LINE
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
