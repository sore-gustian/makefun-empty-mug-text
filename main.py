import os

# Air Is Not Coffee: an empty desk mug texts its owner at 3 PM and
# makes the refill sound like the only honest option left.
LINE = (
    "It's 3:00, Priya, and I've held air for 47 minutes: refill me with "
    "$4.50 coffee or admit this meeting could have been a nap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
