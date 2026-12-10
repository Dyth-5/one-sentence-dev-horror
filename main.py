import os

TEXT = (
    "The deploy succeeded, every test was green, and then the on-call "
    "phone rang in a voice that knew his name."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
