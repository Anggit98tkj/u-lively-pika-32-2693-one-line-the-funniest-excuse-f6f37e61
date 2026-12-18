import os

LINE = (
    "Late Again? Pick funny or sorry, tap once, send a boss-ready excuse: "
    "'My cat sat on snooze and is judging me for oversleeping.' "
    "Download and arrive forgiven."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
