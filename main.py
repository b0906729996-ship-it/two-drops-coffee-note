import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = "No need to apologize for leaving two drops \u2014 I've labelled it a minimalist installation called 'Someone Else Will Deal With It.'"


def main():
    if os.path.isdir("/output"):
        out = "/output/entry.txt"
    else:
        os.makedirs("./output", exist_ok=True)
        out = "./output/entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
