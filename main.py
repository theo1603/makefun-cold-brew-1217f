import os

RECIPE = (
    "Stir 100g coarse (breadcrumb) coffee into 500g filtered water (1:5). "
    "Cover, steep 14h at room temp, strain. Dilute 1:1 over ice. "
    "Secret: never squeeze grounds; it adds bitterness."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
