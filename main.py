"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single one-star review of Planet Earth to entry.txt.

The review is exactly one line, no trailing newline, so the file holds
only the review text itself.
"""

import os

ENTRY = "One star. Beautiful planet, terrible management. The locals invented Mondays and put the carts in the parking spots."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
