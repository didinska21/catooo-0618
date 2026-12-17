"""Cat's Out-of-Office: writes the cat's one-line auto-reply to /output/entry.txt."""

import os

LINE = (
    "This is an automated reply. I am a cat. I am sitting on it. "
    "My human is on vacation and your email is warm now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
