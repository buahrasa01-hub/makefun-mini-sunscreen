"""Create the competition entry file using only the Python standard library."""

import os


ENTRY = "Count, this SPF 50,000 lets you watch sunrise from the porch — no smoke, no sparkle, just you, coffee, and 600 years of missed mornings."


def get_output_directory():
    """Return the output path, honoring the competition environment variables."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main():
    """Create the output directory and write the entry without a trailing newline."""
    output_dir = get_output_directory()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
