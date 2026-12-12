"""Your Wallet the Day After Payday: One Honest Line.

Writes a single honest line, in the wallet's own voice, to
/output/entry.txt. Python 3.13, standard library only, deterministic.
"""

from pathlib import Path

# Revised for punch: the colon lands the drop from salary to receipts,
# and the specific charges keep it honest rather than generic.
LINE = (
    "Yesterday I held a whole salary; today: rent receipts, "
    "the $14.99 cloud renewal you swore you'd cancel in March, and "
    "crumbs from one $18 celebratory ramen."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
