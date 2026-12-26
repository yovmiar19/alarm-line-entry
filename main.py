from pathlib import Path

LINE = "Relax — I already got up in my dream and it went great, so we're even. Five more minutes."


def validate(line: str) -> str:
    if not 1 <= len(line) <= 160 or "\n" in line:
        raise ValueError(f"line must be 1-160 chars, one line; got {len(line)}")
    return line


def main() -> None:
    line = validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
