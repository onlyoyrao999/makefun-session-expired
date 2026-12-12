import os

LINE = (
    "Your session has expired. Please log in again and retype the last "
    "hour from memory — that was our entire backup system."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
