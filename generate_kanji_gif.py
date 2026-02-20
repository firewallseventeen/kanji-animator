import os
import sys
import requests
import zipfile
import io
import argparse
from xml.etree import ElementTree as ET
from PIL import Image, ImageDraw
from svg.path import parse_path

# --- Configuration ---
KANJIVG_URL = "https://github.com/KanjiVG/kanjivg/archive/master.zip"
KANJIVG_DIR = "kanjivg-master/kanji"
OUTPUT_DIR = "output_gifs"
IMAGE_SIZE = (109, 109)  # KanjiVG standard size
STROKE_COLOR = (0, 0, 0)  # Black
BACKGROUND_COLOR = (255, 255, 255)  # White
STROKE_WIDTH = 3
FRAME_DURATION_MS = 40  # Speed of animation
STROKE_ANIMATION_STEPS = 8  # Frames per stroke

def download_kanjivg_data():
    """Downloads and extracts the KanjiVG dataset if not already present."""
    if os.path.exists(KANJIVG_DIR):
        return

    print(f"Downloading KanjiVG data from {KANJIVG_URL}...")
    try:
        response = requests.get(KANJIVG_URL, stream=True)
        response.raise_for_status()
        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            z.extractall(".")
        print("KanjiVG data downloaded and extracted successfully.")
    except Exception as e:
        print(f"Error downloading KanjiVG data: {e}")
        sys.exit(1)

def get_kanji_svg_path(kanji_char):
    """Hex-encoded filename for KanjiVG."""
    unicode_hex = hex(ord(kanji_char))[2:].zfill(5)
    return os.path.join(KANJIVG_DIR, f"{unicode_hex}.svg")

def get_stroke_paths_from_svg(svg_file_path):
    """Extracts path 'd' attributes ordered by stroke number."""
    try:
        # Register namespaces to handle the 'kvg' attributes
        ET.register_namespace('kvg', 'http://kanjivg.tagaini.net')
        tree = ET.parse(svg_file_path)
        root = tree.getroot()
    except Exception as e:
        # print(f"Error parsing SVG {svg_file_path}: {e}")
        return []

    stroke_paths = []
    # Find all path elements
    for path_element in root.findall(".//{http://www.w3.org/2000/svg}path"):
        d = path_element.get('d')
        # KanjiVG paths have IDs like "kvg:065e5-s1"
        kvg_id = path_element.get('id')
        if d and kvg_id and '-s' in kvg_id:
            try:
                stroke_num = int(kvg_id.split('-s')[-1])
                stroke_paths.append((stroke_num, d))
            except ValueError:
                continue

    stroke_paths.sort()
    return [d for _, d in stroke_paths]

def draw_path_segment(draw, path, progress, color, width):
    """Draws a path up to a certain progress percentage."""
    if progress <= 0:
        return
    
    total_length = path.length()
    if total_length == 0:
        return

    points = []
    num_samples = max(2, int(total_length * progress))
    for i in range(num_samples + 1):
        t = (i / num_samples) * progress
        p = path.point(t)
        points.append((p.real, p.imag))
    
    if len(points) > 1:
        draw.line(points, fill=color, width=width, joint="curve")

def generate_gif(kanji_char):
    """Generates an animated GIF for the given kanji."""
    output_file = os.path.join(OUTPUT_DIR, f"{kanji_char}.gif")
    
    # Skip if already exists
    if os.path.exists(output_file):
        return

    svg_path = get_kanji_svg_path(kanji_char)
    if not os.path.exists(svg_path):
        # Silently skip if no SVG data
        return

    d_attrs = get_stroke_paths_from_svg(svg_path)

    if not d_attrs:
        print(f"No stroke data for '{kanji_char}'")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    frames = []
    
    # Parse all paths first
    parsed_paths = [parse_path(d) for d in d_attrs]
    
    # For each stroke
    for i in range(len(parsed_paths)):
        # Animate the current stroke
        for step in range(1, STROKE_ANIMATION_STEPS + 1):
            img = Image.new("RGB", IMAGE_SIZE, BACKGROUND_COLOR)
            draw = ImageDraw.Draw(img)
            
            # 1. Draw all previous strokes fully
            for prev_idx in range(i):
                draw_path_segment(draw, parsed_paths[prev_idx], 1.0, STROKE_COLOR, STROKE_WIDTH)
            
            # 2. Draw current stroke partially
            progress = step / STROKE_ANIMATION_STEPS
            draw_path_segment(draw, parsed_paths[i], progress, STROKE_COLOR, STROKE_WIDTH)
            
            frames.append(img)
            
        # Add a small pause at the end of each stroke
        for _ in range(2):
            frames.append(frames[-1])

    # Final pause at the end
    for _ in range(10):
        frames.append(frames[-1])

    frames[0].save(
        output_file,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0
    )
    print(f"Generated: {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Kanji stroke order GIFs.")
    parser.add_argument("kanji", nargs="?", help="The Kanji character(s) to generate. If omitted, reads from all_kanji.txt")
    parser.add_argument("--file", default="all_kanji.txt", help="File to read characters from if none provided.")
    args = parser.parse_args()

    download_kanjivg_data()
    
    chars_to_process = []
    if args.kanji:
        chars_to_process = list(args.kanji)
    elif os.path.exists(args.file):
        with open(args.file, "r", encoding="utf-8") as f:
            chars_to_process = [line.strip() for line in f if line.strip()]
    
    if not chars_to_process:
        print("No characters to process.")
        sys.exit(0)

    print(f"Processing {len(chars_to_process)} characters...")
    for char in chars_to_process:
        generate_gif(char)

