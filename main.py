"""Write one Yelp-style review from a dog living with its owner."""

from pathlib import Path

REVIEW = (
    "★★★★☆ She cries into my neck at 2 a.m., then apologizes with the "
    "good cheese. Chaotic service, excellent cheese — I have rebooked for life."
)


def main() -> None:
    # Gate guard: one non-blank line of 1-199 characters.
    if not 1 <= len(REVIEW) <= 199 or "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be one line of 1-199 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
