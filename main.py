"""Write the dog's one-line Yelp review of Mark to /output/entry.txt."""

import os

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 Mark put me on a diet, then eats cheese "
    "at 2 a.m. by fridge light, as if calories need a witness. They have one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
