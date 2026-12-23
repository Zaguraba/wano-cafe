"""Builds the WANO Cafe static site (Thai at /, English at /en/).

Run:  python build.py
Content lives in src/ (content.py, menu.py, photos.py, config.py), markup in src/render.py,
machine-readable files in src/seo.py and CSS/JS in src/assets/. Thai and English pages are
rendered from the same code so they cannot drift apart.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.config import ROOT  # noqa: E402
from src.menu import ALL_ITEMS  # noqa: E402
from src.photos import make_og, prepare_images  # noqa: E402
from src.render import asset, render, render_404  # noqa: E402
from src.seo import llms_full_txt, llms_txt, robots, sitemap  # noqa: E402


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    prepare_images()
    make_og()
    write("index.html", render("th"))
    write("en/index.html", render("en"))
    write("style.css", asset("style.css"))
    write("favicon.svg", asset("favicon.svg"))
    write("llms.txt", llms_txt())
    write("llms-full.txt", llms_full_txt())
    write("404.html", render_404())
    write("robots.txt", robots())
    write("sitemap.xml", sitemap())
    write(".nojekyll", "")
    print("built | items:", len(ALL_ITEMS))
