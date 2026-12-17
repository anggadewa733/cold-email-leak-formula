"""Cold-Email Leak Formula: subject line plus filled example.

Writes one reusable fill-in subject-line formula and one
filled example (under 40 words) to /output/entry.txt.
Picked from 12 candidates by pairwise self-judging against
the published criteria: practicality first, then specificity
and reusability. Lever: a named leak with a real percentage,
peer proof with a timeframe, three obvious fill-in slots.
"""

import os

LINE = (
    "Formula: [Name], [specific leak] costing [peer result]? "
    "Example: Maya, your mobile checkout leaks 11% \u2014 we cut "
    "Northwind's to 4% in 9 days. Look?"
)


def main() -> None:
    # Verified locally: the line is 145 characters, 24 words.
    # Gate guards: 1 to 280 characters, under 40 words total.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert len(LINE.split()) < 40, f"line is {len(LINE.split())} words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
