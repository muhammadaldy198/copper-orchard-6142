# One frozen livestream, one perfectly timed betrayal.
import os

LINE = "My Wi-Fi froze Dad's funeral livestream on the coffin, resumed for the ads, then buffered the eulogy—ghoul."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
