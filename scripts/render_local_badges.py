"""Badges that need something Shields can't do, saved as local SVGs.

Hugging Face: brand yellow background with a white mark *and* white text.
Shields always switches text to dark grey on light backgrounds, so we fetch
its SVG, make the text white, and add a faint shadow so it stays legible.
Run once when a badge changes; the README points at the saved file.
"""
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = "https://img.shields.io/badge/Hugging%20Face-FFD21E?style=flat-square&logo=huggingface&logoColor=white"


def white_text(svg):
    text = re.search(r'<text [^>]*fill="#333">[^<]*</text>', svg).group(0)
    main = text.replace(' fill="#333"', "")
    shadow = text.replace(' fill="#333"', ' fill="#010101" fill-opacity=".35"').replace('y="140"', 'y="150"')
    return svg.replace(text, shadow + main)


if __name__ == "__main__":
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (profile badge script)"})
    svg = urllib.request.urlopen(req, timeout=30).read().decode()
    (ROOT / "assets/badges/hugging-face.svg").write_text(white_text(svg))
