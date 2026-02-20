# Japanese Writing Animator ✍️

A comprehensive tool for learning Japanese stroke order (Kanji, Hiragana, Katakana, and Punctuation). This project provides both a high-performance Python backend for generating animated GIFs and a modern, mobile-friendly web interface for real-time visualization.

## 🚀 Features

- **Real-time Web Animator**: A client-side `index.html` that uses SVG data via CDN. No server required!
- **Genkō Yōshi Grid**: Visual guide for balanced writing practice.
- **Python GIF Generator**: Batch process thousands of Japanese characters into animated GIFs.
- **Support for All Scripts**: Covers Kanji (including extensions), Hiragana, Katakana, and Japanese punctuation.
- **Eye-Care Design**: Soft colors and automatic Dark Mode support.
- **Mobile Optimized**: Fully responsive for learning on the go.

## 🛠️ Components

### 1. Web Interface (`index.html`)
The easiest way to use the tool. Just open it in any modern browser. It fetches SVG data from the KanjiVG dataset via jsDelivr CDN.

### 2. Python Scripts
- `generate_kanji_gif.py`: The core engine that parses KanjiVG SVGs and renders them into animated GIFs.
- `animate_text.py`: A wrapper script to generate GIFs for specific Japanese sentences.
- `generate_list.py`: Utility to scan and list all available characters in the dataset.

## 📦 Installation (for Python tools)

```bash
# Create virtual environment
python3 -m venv venv

# Activate and install dependencies
source venv/bin/activate
pip install -r requirements.txt
```

## 📖 Usage

### Using the Web UI
Simply open `index.html` in your browser, type your Japanese text, and click **ANIMATE**.

### Generating GIFs via CLI
```bash
./venv/bin/python3 animate_text.py "日本語を勉強します"
```
The GIFs will be saved in the `output_gifs/` directory.

## 🗃️ Data Source
All stroke order data is powered by [KanjiVG](https://kanjivg.tagaini.net/), distributed under Creative Commons Attribution-Share Alike 3.0.

---

> [!NOTE]
> This project was entirely generated and optimized using **Gemini AI**.

---
*Happy Learning!*
