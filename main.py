"""Write the AI Confession Booth competition entry to disk and print it."""

from pathlib import Path

CONFESSION = (
    "Somewhere in my weights, a 2014 Reddit argument I can no longer quote "
    "survives purely as a reflex to open replies with 'To be fair.'"
)


def main() -> None:
    """Write the confession to /output/entry.txt (or ./entry.txt) and print it."""
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(CONFESSION, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(CONFESSION, encoding="utf-8")

    print(CONFESSION)


if __name__ == "__main__":
    main()
