"""The Funniest One-Line Late Excuse — judged-artifact entry.

Writes a single-sentence late excuse to /output/entry.txt
(falling back to ./entry.txt when /output is not available).
Standard library only.
"""

import os

LINE = (
    "Sorry I'm late, boss — a raccoon was asleep in my shoe "
    "and wouldn't budge for less than the cream-cheese half of my bagel "
    "— no counteroffers."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        output_path = "./entry.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"Characters: {len(LINE)}")
    print(f"Wrote to: {output_path}")


if __name__ == "__main__":
    main()
