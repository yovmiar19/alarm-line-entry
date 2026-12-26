from pathlib import Path

LINE = "Relax — I already got up in my dream and it went great, so we're even. Five more minutes."


def main() -> None:
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError(f"line must be 1-160 chars, one line; got {len(LINE)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
