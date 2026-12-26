import os

ENTRY = (
    "At 8:04 the pot was still warm, so I dusted the handle for prints: "
    "congratulations, the two drops have found their dad."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
