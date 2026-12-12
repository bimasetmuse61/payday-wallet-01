import os

LINE = (
    "Yesterday I held a whole salary; today I'm holding rent receipts, "
    "the $14.99 cloud renewal you swore you'd cancel in March, and "
    "crumbs from one $18 celebratory ramen."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
