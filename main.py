"""Write the one-line bounty entry for "The Future Me Defense"."""

import os

DEFAULT_OUT_DIR = "/output"
OUT_DIR = os.environ.get("ENTRY_OUT_DIR", DEFAULT_OUT_DIR)
ENTRY_TEXT = (
    "Sorry I didn't reply \u2014 I opened your text, panicked about saying the right thing, "
    "and handed the job to Future Me, who is also panicking."
)


def validate_entry(text: str) -> None:
    """Ensure text is a single line between 1 and 200 characters."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Entry must be 1 to 200 characters, got {len(text)}.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line without line breaks.")


def build_output_path(out_dir: str) -> str:
    """Return the destination file path for the bounty entry."""
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    """Write the single-line entry text to entry.txt as UTF-8 without a trailing newline."""
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUT_DIR, exist_ok=True)
    # Write UTF-8 directly without a trailing newline to satisfy the exact one-line rule.
    with open(build_output_path(OUT_DIR), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
