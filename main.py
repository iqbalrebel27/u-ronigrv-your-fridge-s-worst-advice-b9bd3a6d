import os

LINE = (
    "Eat the cake. The salad saw nothing. What happens at "
    "2 a.m. stays at 2 a.m. \u2014 I'll keep the light off "
    "and the secret cold."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
