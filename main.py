"""The cat's excuse for knocking it over: one line to /output/entry.txt."""

import os

LINE = (
    "I didn't knock it over. I conducted a gravity audit, it failed "
    "inspection, and frankly the table had been enabling it for weeks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
