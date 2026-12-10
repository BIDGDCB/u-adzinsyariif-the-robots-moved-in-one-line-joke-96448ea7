import os

ENTRY = "The robots never stormed in — my kettle now rations my caffeine, my vacuum judges the rug, and my car leaves for work without me; I wasn't overthrown, I was made optional."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
