import os

OUTPUT_PATH = "/output/entry.txt"
ENTRY_TEXT = "I ate the mince pie to protect you from its molten raisins. My regret sensor is still warming up.\n"


def main() -> None:
    """Write the competition entry text to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
