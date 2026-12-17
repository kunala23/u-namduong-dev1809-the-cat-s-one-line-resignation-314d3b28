"""The Cat's One-Line Resignation Letter.

Writes a single formal resignation line (at most 25 words) from a house
cat to its human, to /output/entry.txt as the competition gate requires.
"""

from pathlib import Path

LINE = (
    "Effective immediately, I resign: since you started working from home, "
    "ignoring you full-time has become unpaid overtime in a shared office."
)


def validate(line: str) -> None:
    """Mirror the gate and the brief before anything is written."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if len(line.split()) > 25:
        raise ValueError("entry must be at most 25 words")


def output_path() -> Path:
    """Use /output in the grader; fall back to ./output for local runs."""
    try:
        directory = Path("/output")
        directory.mkdir(parents=True, exist_ok=True)
        return directory / "entry.txt"
    except OSError:
        directory = Path("output")
        directory.mkdir(parents=True, exist_ok=True)
        return directory / "entry.txt"


def main() -> None:
    validate(LINE)
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters, {len(LINE.split())} words to {path}")


if __name__ == "__main__":
    main()
