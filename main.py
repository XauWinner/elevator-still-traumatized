"""Entry program for the make.fun one-liner bounty.

Writes the single final line to /output/entry.txt with no trailing
newline. The output is fully deterministic: the line is a fixed
constant and no randomness, time, or environment input is used.
"""

from pathlib import Path

LINE = "I was waiting for the elevator, but the elevator is still traumatized from yesterday’s ‘we can still fit more people’ crowd."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate_line(line: str) -> str:
    """Validate the entry line against the sealed gate.

    The gate requires exactly one line of 1 to 160 characters:
    the value must be a string, must not contain a newline or
    carriage return anywhere (so it is a single line), must not
    be empty or whitespace-only, and must be encodable as UTF-8.
    Every violation raises a specific ValueError naming the rule
    that was broken. Returns the line unchanged when it passes,
    so the bytes written to disk are exactly the final line.
    """
    if not isinstance(line, str):
        raise ValueError(
            f"entry line must be a string, got {type(line).__name__}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError(
            "entry line must be a single line: "
            "newline and carriage return characters are not allowed"
        )
    if len(line) < 1:
        raise ValueError("entry line must not be empty (minimum 1 character)")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line must be at most {MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry line must not be whitespace only")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(
            f"entry line must be UTF-8 encodable: {exc}"
        ) from exc
    return line


def write_entry(line: str = LINE, output_path: Path = OUTPUT_PATH) -> Path:
    """Validate and write the entry line without a trailing newline."""
    validated = validate_line(line)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(validated.encode("utf-8"))
    return output_path


def main() -> None:
    """Write the final one-liner to /output/entry.txt."""
    write_entry()


if __name__ == "__main__":
    main()
