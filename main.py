"""Write the alarm clock's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "You've slapped my snooze button 4,000 times before opening your eyes, "
    "so this morning I let the 7:10 bus do the shouting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
