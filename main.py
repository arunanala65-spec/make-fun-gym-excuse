import os

ENTRY = "Skipping the gym today — I did legs Monday and sitting on the toilet is still a trust fall."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
