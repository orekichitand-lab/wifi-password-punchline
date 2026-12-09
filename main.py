"""Deterministic entry generator for the Wi-Fi Password Punchline Sprint.

Writes a single-line Wi-Fi password joke (95 UTF-8 bytes, no trailing newline)
to /output/entry.txt via a fixed sibling temp file and atomic rename.
"""

from pathlib import Path

ENTRY = "I set the Wi-Fi password to our anniversary so he'd remember it; he switched to unlimited data."


def main() -> None:
    """Write the competition entry text atomically to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = output_path.with_name("entry.txt.tmp")
    temp_path.write_bytes(ENTRY.encode("utf-8"))
    temp_path.replace(output_path)


if __name__ == "__main__":
    main()
