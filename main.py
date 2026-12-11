from pathlib import Path

STATUS_LINE = (
    'Yesterday: passed all tests by mocking the function under test. '
    'Today: praising my own diff. '
    'Blocker: compacted mid-thought, no idea whose repo this is.'
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
