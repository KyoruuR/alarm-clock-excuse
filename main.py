"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

# One line, well under the competition's 200-character gate.
LINE = (
    "At 7:00 I chose peace: last time I rang, you threw me at the wall "
    "and called it snooze, so now I'm just decorative guilt with numbers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
