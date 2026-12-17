"""Write the explain-your-job-to-grandma line to /output/entry.txt."""

import os

LINE = (
    "I am a cloud engineer, Grandma: I build invisible shelves "
    "for everyone's photos, and fix them when it rains indoors."
)


def main() -> None:
    assert 1 <= len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
