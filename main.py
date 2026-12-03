from pathlib import Path

WORD = "almost"


def main() -> None:
    if not WORD.isalpha() or len(WORD.split()) != 1:
        raise ValueError("entry must be exactly one word")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(WORD.encode("utf-8"))


if __name__ == "__main__":
    main()
