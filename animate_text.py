import sys
import os
import subprocess

def is_japanese_char(cp):
    """Checks if a character is within the Japanese Unicode ranges we support."""
    return (
        (0x4E00 <= cp <= 0x9FFF) or      # CJK Unified Ideographs
        (0x3400 <= cp <= 0x4DBF) or      # CJK Unified Ideographs Extension A
        (0x20000 <= cp <= 0x2A6DF) or    # Extension B
        (0xF900 <= cp <= 0xFAFF) or      # Compatibility Ideographs
        (0x3040 <= cp <= 0x309F) or      # Hiragana
        (0x30A0 <= cp <= 0x30FF) or      # Katakana
        (0x3000 <= cp <= 0x303F) or      # Japanese Punctuation
        (0xFF00 <= cp <= 0xFFEF)         # Full-width forms
    )

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 animate_text.py '<japanese_text>'")
        sys.exit(1)

    input_text = sys.argv[1]
    
    # Extract unique Japanese characters from the input
    unique_chars = []
    seen = set()
    for char in input_text:
        cp = ord(char)
        if is_japanese_char(cp) and char not in seen:
            unique_chars.append(char)
            seen.add(char)

    if not unique_chars:
        print("No supported Japanese characters found in the input.")
        return

    print(f"Found {len(unique_chars)} unique characters to animate: {' '.join(unique_chars)}")
    
    # Use the existing script to generate the GIFs
    # We pass all characters as a single string argument
    chars_string = "".join(unique_chars)
    
    try:
        # Calling the script using the venv python
        python_executable = os.path.join("venv", "bin", "python3")
        if not os.path.exists(python_executable):
            python_executable = "python3" # Fallback
            
        subprocess.run([python_executable, "generate_kanji_gif.py", chars_string], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error during generation: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
