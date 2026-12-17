import os

TEXT = "Official ruling: everyone is right, nobody is heard, and whoever types next pays for pizza — court adjourned, bring toppings."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
