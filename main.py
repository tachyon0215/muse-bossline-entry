import os

LINE = "You sent 'quick question?' at 11:47pm, watched the typing dots for 20 minutes, then wrote 'nvm, sorted it' — next time, just schedule my insomnia in advance."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
