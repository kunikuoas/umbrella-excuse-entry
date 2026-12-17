"""Write the umbrella's excuse to /output/entry.txt."""

import os

LINE = (
    "I did not vanish; I saw one raindrop, remembered I am basically a "
    "kite with anxiety, and chose a new life in the next postcode."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
