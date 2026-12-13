"""One-line Yelp review, written by the healer who has seen enough."""

import os

REVIEW = (
    "★☆☆☆☆ I'm his healer. He hoards 99 potions 'for the final boss,' "
    "dies to a tutorial slime, then rage-quits and blames my cooldowns."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    assert "\n" not in REVIEW
    assert REVIEW.startswith("★☆☆☆☆ "), "Yelp review must open with its stars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
