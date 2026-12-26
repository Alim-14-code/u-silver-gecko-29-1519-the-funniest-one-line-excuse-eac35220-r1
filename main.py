#!/usr/bin/env python3
"""Write the one-line excuse entry to the output file."""

import os

TEXT = "Sorry, I wasn't asleep, I was fast-forwarding us from Q3 to Q4 and somehow still missed my own promotion."
OUTPUT_PATH_PRIMARY = "/output/entry.txt"
OUTPUT_PATH_FALLBACK = "./output/entry.txt"


def main():
    # Validate the text: single line, 1-160 characters
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("The entry text must be a single line of 1-160 characters.")
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(
            f"The entry text must be 1-160 characters; got {len(TEXT)}."
        )

    # Determine output path
    output_path = OUTPUT_PATH_PRIMARY
    if not os.access(os.path.dirname(output_path) or "/", os.W_OK):
        output_path = OUTPUT_PATH_FALLBACK

    # Create output directory if needed
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Write the entry
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)

    # Print confirmation with character count and output path
    print(f"Wrote {len(TEXT)} characters to {output_path}")


if __name__ == "__main__":
    main()
