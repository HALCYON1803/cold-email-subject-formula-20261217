import os

TEXT = (
    "Formula: [Name], saw [observable trigger]—[similar peer] achieved "
    "[result] in [timeframe]; worth a look? Example: Maya, saw your "
    "checkout forces account creation—Northwind achieved a 19% "
    "drop in abandoned carts in 6 weeks; "
    "worth a look?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
