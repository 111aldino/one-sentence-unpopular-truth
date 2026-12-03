from pathlib import Path

SENTENCE = "Most people don't want honest feedback, they want praise dressed up as feedback."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
