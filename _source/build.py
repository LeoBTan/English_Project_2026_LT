#!/usr/bin/env python3
"""
Inline the artwork into a single self-contained index.html.

Run:  python3 _source/build.py
"""
import base64
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "site.html"
OUT = HERE.parent / "index.html"

IMAGES = {
    "__IMG_LEAF__":  "assets/opt/leaf.jpg",
    "__IMG_OLD__":   "assets/opt/oldworld.jpg",
    "__IMG_WASTE__": "assets/opt/wasteland.jpg",
    "__IMG_PLAZA__": "assets/opt/day-plaza.jpg",
    "__IMG_AFTER__": "assets/opt/valley-after.jpg",
}

html = SRC.read_text(encoding="utf-8")

for token, rel in IMAGES.items():
    data = (HERE / rel).read_bytes()
    uri = "data:image/jpeg;base64," + base64.b64encode(data).decode("ascii")
    if token not in html:
        raise SystemExit(f"missing token {token}")
    html = html.replace(token, uri)

OUT.write_text(html, encoding="utf-8")
print(f"wrote {OUT}  ({len(html) / 1024:.0f} KB)")