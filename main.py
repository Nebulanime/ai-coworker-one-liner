"""Deterministic generator for the AI Coworker One-Liner Sprint entry."""

import os
import sys

MAX_CHARS = 120
OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"

# Final calibrated 108-character one-liner (UTF-8, single line, no trailing newline).
ENTRY_TEXT = (
    "My AI coworker doesn't gossip — "
    "it just summarises the group chat with the names left in, receipts attached."
)


def validate_entry(text: str, max_chars: int = MAX_CHARS) -> str:
    """Validate that the entry is non-empty, single-line, and within max_chars."""
    if max_chars <= 0:
        raise ValueError("max_chars must be positive.")
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line without line breaks.")
    if len(text) > max_chars:
        raise ValueError(
            f"Entry text exceeds {max_chars} characters (got {len(text)})."
        )
    return text


def write_entry(
    text: str,
    output_dir: str = OUTPUT_DIR,
    filename: str = OUTPUT_FILE,
    max_chars: int = MAX_CHARS,
) -> str:
    """Validate and deterministically write the entry to the target output file."""
    if not output_dir:
        raise ValueError("Output directory must not be empty.")
    if (
        not filename
        or filename in {".", ".."}
        or os.path.basename(filename) != filename
    ):
        raise ValueError("Output filename must be a plain filename.")
    validated = validate_entry(text, max_chars=max_chars)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, filename)
    # Write with explicit UTF-8 and no newline translation to keep output byte-identical.
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated)
    return output_path


def main() -> int:
    """Entry point: write the validated one-liner to /output/entry.txt."""
    write_entry(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
