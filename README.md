# WANO Cafe website

Static bilingual site (Thai `/`, English `/en/`) for WANO Cafe, Amnat Charoen. Hosted on GitHub Pages.

```
python build.py              # regenerate index.html, en/index.html, style.css, llms*.txt, sitemap.xml, img/ ...
python tests/check_site.py   # static checks (HTML, links, JSON-LD, FAQ parity, robots, sitemap, llms files)
```

Do not edit the generated files in the repo root; edit the sources and rebuild:

| What | Where |
|---|---|
| Shop facts, site URL, AI bot list | `src/config.py` |
| Page copy (Thai + English, same keys) | `src/content.py` |
| Menu items | `src/menu.py` |
| Photos (source file, alt text, groups, captions) | `src/photos.py` |
| HTML templates, `<head>` tags | `src/render.py` |
| JSON-LD, `llms.txt`, `llms-full.txt`, `robots.txt`, `sitemap.xml` | `src/seo.py` |
| CSS, JS, mascot, favicon | `src/assets/` |

Requires Python 3 with Pillow. Source photos live outside the repo (paths in `src/photos.py`);
if a source folder is missing the build keeps the image already in `img/`.
