import os

ENTRY = "Blend 8 bergamot, 6 orange, 4 mandarin, 3 orange blossom drops in 30ml alcohol; add 4 Turkish rose, 3 jasmine, 2 ylang ylang, 1 mimosa; base with 3 patchouli, 2 vetiver, 2 vanilla, 1 tonka, 1 opoponax, white musk; macerate 4 weeks, shake weekly, filter, patch-test first."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
