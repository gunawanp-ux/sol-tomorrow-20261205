"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes a one-or-two-sentence Solana price call for tomorrow to
/output/entry.txt: one specific price, the market thesis behind it,
and the invalidation level that would prove the call wrong.

Price basis (checked 5 Dec 2026, ~03:10 UTC): SOL was trading around
$56.50, down about 18% in 24 hours after a flush to $52, with the
previous close near $68.63 and a 24-hour range of roughly $51.74 to
$69.87. The call below is a modest oversold bounce toward $60 — not
a return to the $68-69 zone — with the downside break level stated
so the call is checkable.

Entry for make.fun bounty
u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.
"""

import os

ENTRY = (
    "SOL: $60 tomorrow. After the 18% flush to $52 cleared leveraged "
    "longs, an oversold bounce toward the $60 shelf is the likeliest "
    "next move. Wrong if $52 breaks — then $48 follows fast."
)

MAX_CHARS = 300
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
