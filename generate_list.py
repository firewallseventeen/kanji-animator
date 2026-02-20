import os

KANJI_DIR = "kanjivg-master/kanji"
OUTPUT_FILE = "all_kanji.txt"

def main():
    if not os.path.exists(KANJI_DIR):
        print(f"Directory {KANJI_DIR} not found.")
        return

    kanji_list = []
    files = os.listdir(KANJI_DIR)
    
    for filename in files:
        if filename.endswith(".svg"):
            # filenames are like 052a9.svg or 052a9-Kaisho.svg
            # We want the base hex part.
            # Usually the first 5 chars are the hex code.
            # But let's be safer.
            base = filename.split(".")[0]
            parts = base.split("-")
            hex_code = parts[0]
            
            try:
                code_point = int(hex_code, 16)
                char = chr(code_point)
                if is_japanese_char(code_point):
                    kanji_list.append(char)
            except ValueError:
                print(f"Skipping {filename}: invalid hex code")
                continue

    # Remove duplicates if any
    unique_kanji = sorted(list(set(kanji_list)))
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for char in unique_kanji:
            f.write(char + "\n")
            
    print(f"Generated {len(unique_kanji)} unique Japanese characters to {OUTPUT_FILE}")

def is_japanese_char(cp):
    return (
        (0x4E00 <= cp <= 0x9FFF) or      # CJK Unified Ideographs
        (0x3400 <= cp <= 0x4DBF) or      # CJK Unified Ideographs Extension A
        (0x20000 <= cp <= 0x2A6DF) or    # CJK Unified Ideographs Extension B
        (0x2A700 <= cp <= 0x2B73F) or    # CJK Unified Ideographs Extension C
        (0x2B740 <= cp <= 0x2B81F) or    # CJK Unified Ideographs Extension D
        (0x2B820 <= cp <= 0x2CEAF) or    # CJK Unified Ideographs Extension E
        (0x2CEB0 <= cp <= 0x2EBEF) or    # CJK Unified Ideographs Extension F
        (0xF900 <= cp <= 0xFAFF) or      # CJK Compatibility Ideographs
        (0x2F800 <= cp <= 0x2FA1F) or    # CJK Compatibility Ideographs Supplement
        (0x3040 <= cp <= 0x309F) or      # Hiragana
        (0x30A0 <= cp <= 0x30FF) or      # Katakana
        (0x3000 <= cp <= 0x303F) or      # Japanese Punctuation
        (0xFF00 <= cp <= 0xFFEF)         # Full-width forms
    )

if __name__ == "__main__":
    main()
