"""Badges that need something Shields can't do, saved as local SVGs.

Hugging Face: the official full-colour logo (Shields only draws one-colour
marks) on a dark background taken from that logo (#3A3B45). We fetch Shields'
SVG for the layout and swap in the official logo. Run once when it changes;
the README points at the saved file.
"""
import base64
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = "https://img.shields.io/badge/Hugging%20Face-3A3B45?style=flat-square&logo=huggingface&logoColor=white"
LOGO = ROOT / "assets/logos/hugging-face.svg"  # https://huggingface.co/front/assets/huggingface_logo-noborder.svg


def with_official_logo(svg):
    uri = "data:image/svg+xml;base64," + base64.b64encode(LOGO.read_bytes()).decode()
    return re.sub(r'(<image [^>]*href=")data:[^"]*(")', lambda m: m.group(1) + uri + m.group(2), svg, count=1)


if __name__ == "__main__":
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (profile badge script)"})
    svg = urllib.request.urlopen(req, timeout=30).read().decode()
    (ROOT / "assets/badges/hugging-face.svg").write_text(with_official_logo(svg))
