"""Two Drops Left: write the passive-aggressive note to /output/entry.txt."""

NOTE = (
    "Dear colleague, thank you for leaving two drops: just enough to prove "
    "coffee once lived here. Please brew a fresh pot instead of curating "
    "the exhibit."
)


assert 1 <= len(NOTE) <= 180 and NOTE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
