"""Badges that need something Shields can't do, saved as local SVGs.

Shields only draws one-colour marks, so for multi-colour logos we fetch Shields'
SVG for the layout and swap in the project's official full-colour logo:
Hugging Face, SGLang, vLLM and Python, each on a light tint of its brand
colour with dark text.
Run once when a badge changes; the README points at the saved files.
"""
import base64
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BADGES = {
    # file name: (label, background, official logo file, mime type)
    "hugging-face.svg": ("Hugging%20Face", "FFF4C7", "assets/logos/hugging-face.svg", "image/svg+xml"),
    "sglang.svg": ("SGLang", "FBE5D9", "assets/logos/sglang.png", "image/png"),
    "vllm.svg": ("vLLM", "E2F2FF", "assets/logos/vllm.svg", "image/svg+xml"),
    "python.svg": ("Python", "E3ECF3", "assets/logos/python.svg", "image/svg+xml"),
}


def with_logo(svg, logo_path, mime):
    uri = f"data:{mime};base64," + base64.b64encode((ROOT / logo_path).read_bytes()).decode()
    return re.sub(r'(<image [^>]*href=")data:[^"]*(")', lambda m: m.group(1) + uri + m.group(2), svg, count=1)


def fetch(label, bg):
    # Any simple-icons slug works here; it only reserves the logo slot.
    url = f"https://img.shields.io/badge/{label}-{bg}?style=flat-square&logo=python&logoColor=white"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (profile badge script)"})
    return urllib.request.urlopen(req, timeout=30).read().decode()


if __name__ == "__main__":
    for name, (label, bg, logo, mime) in BADGES.items():
        (ROOT / "assets/badges" / name).write_text(with_logo(fetch(label, bg), logo, mime))
