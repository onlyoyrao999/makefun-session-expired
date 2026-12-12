import os

LINE = (
    "Your session has expired. Please log in again and rewrite the last "
    "hour from memory — apparently, that was our backup."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
