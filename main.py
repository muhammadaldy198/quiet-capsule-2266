import os

LINE = (
    "Marcus buried you in Priya's time capsule at 6:30, she sealed"
    " the lid on camera, and you'll ring again in fifty years."
)


def main():
    # Bounty gate: UTF-8, one line, 1-160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
