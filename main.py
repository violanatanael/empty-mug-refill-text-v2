import os

LINE = (
    "Empty since 11:47, and I saw you tell Priya your camera was 'broken' "
    "while eating toast in pajamas. Refill by 3:05 or I talk."
)


def main():
    assert 1 <= len(LINE) <= 159, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
