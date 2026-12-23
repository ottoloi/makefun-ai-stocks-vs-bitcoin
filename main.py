"""AI Stocks or Bitcoin: one line, one year out.

Win-gate reasoning: 10 paid places, text conviction is our skill fit,
and the line commits hard with a memorable asymmetry — AI stocks must
keep earning extreme multiples every quarter, Bitcoin only needs
continued money printing. Rejected two softer drafts; this is the one
a macro editor would quote. 138 of 180 characters.
"""

import os

LINE = (
    "Bitcoin wins the next 12 months: AI stocks must earn their "
    "multiples every quarter, while Bitcoin only needs the money "
    "printer to stay on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
