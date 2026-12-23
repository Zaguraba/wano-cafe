"""Static checks for the built site. Run after `python build.py`:  python tests/check_site.py

Exit code 0 = every check passed. Uses only the standard library.
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from src.config import LAT, LNG, PHONE_E164, SITE_URL  # noqa: E402
from src.content import COPY  # noqa: E402
from src.menu import ALL_ITEMS  # noqa: E402
from src.menu_images import MENU_IMAGE_IDS  # noqa: E402

PAGES = {"th": "index.html", "en": "en/index.html"}
VOID = {"meta", "link", "img", "br", "hr", "input", "source", "path"}
FAILS = []


def check(ok, msg):
    if not ok:
        FAILS.append(msg)
        print("FAIL", msg)
    return ok


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


class Page(HTMLParser):
    """Collects what the checks need: tags, ids, links, images, headings, json-ld, balance of open tags."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors = [], []
        self.ids, self.hrefs, self.srcs, self.imgs, self.headings = [], [], [], [], []
        self.ld, self.meta, self.links, self.title = [], {}, [], ""
        self._cur = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag == "img":
            self.imgs.append(a)
        if tag in ("img", "script", "source") and "src" in a:
            self.srcs.append(a["src"])
        if tag == "img" and "srcset" in a:
            self.srcs += [p.split()[0] for p in a["srcset"].split(",")]
        if tag == "link":
            self.links.append(a)
        if tag == "meta":
            self.meta[a.get("name") or a.get("property") or "?"] = a.get("content")
        if tag in ("h1", "h2", "h3", "h4"):
            self._cur = [tag, ""]
        if tag == "script" and a.get("type") == "application/ld+json":
            self._cur = ["ld", ""]
        if tag == "title":
            self._cur = ["title", ""]
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unexpected </{tag}> (open: {self.stack[-3:]})")
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag:
                    pass
            return
        self.stack.pop()
        if self._cur and self._cur[0] == tag or (self._cur and self._cur[0] == "ld" and tag == "script"):
            kind, text = self._cur
            if kind == "ld":
                self.ld.append(text)
            elif kind == "title":
                self.title = text
            else:
                self.headings.append((kind, text.strip()))
            self._cur = None

    def handle_data(self, data):
        if self._cur:
            self._cur[1] += data


def parse(rel):
    p = Page()
    p.feed(read(rel))
    return p


def local_path(url, page_rel):
    """Map a link found in page_rel to a file under ROOT (None for external / non-file links)."""
    if url.startswith(SITE_URL):
        url = url[len(SITE_URL):] or "/"
    elif re.match(r"^[a-z][a-z0-9+.-]*:", url) or url.startswith("//"):
        return None
    path = unquote(urlparse(url).path)
    if not path:
        return None
    rel = path.lstrip("/") if path.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(page_rel), path))
    rel = rel.replace("\\", "/")
    if rel.endswith("/") or rel == "":
        rel += "index.html"
    elif os.path.isdir(os.path.join(ROOT, rel)):
        rel += "/index.html"
    return rel


def text_of(html_text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html_text))


def main():
    pages = {lang: parse(rel) for lang, rel in PAGES.items()}
    for lang, p in pages.items():
        rel, t = PAGES[lang], COPY[lang]
        raw = read(rel)

        # --- structure ---
        check(not p.errors and not p.stack, f"[{lang}] unbalanced tags: {p.errors[:3]} left={p.stack}")
        check(len(p.ids) == len(set(p.ids)), f"[{lang}] duplicate ids: {sorted({i for i in p.ids if p.ids.count(i) > 1})}")
        check(sum(1 for h in p.headings if h[0] == "h1") == 1, f"[{lang}] exactly one h1")
        order = [int(h[0][1]) for h in p.headings]
        check(all(b - a <= 1 for a, b in zip(order, order[1:])), f"[{lang}] heading levels skip a level")
        check(f'<html lang="{lang}">' in raw, f"[{lang}] html lang attribute")
        check(60 <= len(p.title) <= 160, f"[{lang}] title length {len(p.title)}")
        desc = p.meta.get("description") or ""
        check(70 <= len(desc) <= 320, f"[{lang}] meta description length {len(desc)}")
        check("฿" not in raw, f"[{lang}] no baht sign (site shows no prices)")

        # --- links and assets exist ---
        for ref in p.srcs + [h for h in p.hrefs if not h.startswith("#")] + [l["href"] for l in p.links if "href" in l]:
            lp = local_path(ref, rel)
            if lp:
                check(os.path.exists(os.path.join(ROOT, lp)), f"[{lang}] missing file for {ref}")
        for h in p.hrefs:
            if h.startswith("#") and len(h) > 1:
                check(h[1:] in p.ids, f"[{lang}] anchor {h} has no target")
        for css_url in re.findall(r"url\(([^)]+\.(?:webp|jpg))\)", raw):
            lp = local_path(css_url, rel)
            check(lp and os.path.exists(os.path.join(ROOT, lp)), f"[{lang}] missing css background {css_url}")

        # --- images: alt + intrinsic size + lazy below the fold ---
        check(all(i.get("alt") for i in p.imgs if i.get("class") != "mi"), f"[{lang}] every content <img> has non-empty alt")
        mi = [i for i in p.imgs if i.get("class") == "mi"]
        check(len(mi) == len(MENU_IMAGE_IDS) and all(i.get("alt") == "" for i in mi), f"[{lang}] one decorative (alt=\"\") thumbnail per mapped menu item ({len(mi)})")
        check(raw.count('class="mi ph"') == len(ALL_ITEMS) - len(MENU_IMAGE_IDS), f"[{lang}] unmapped items get a placeholder")
        check(all(i.get("width") and i.get("height") for i in p.imgs), f"[{lang}] every <img> has width/height")
        eager = [i for i in p.imgs if i.get("loading") != "lazy"]
        check(len(eager) == 1 and eager[0].get("fetchpriority") == "high", f"[{lang}] only the hero image loads eagerly")

        # --- head: canonical, hreflang, social, AI discovery ---
        canon = [l for l in p.links if l.get("rel") == "canonical"]
        want = SITE_URL + ("/" if lang == "th" else "/en/")
        check(len(canon) == 1 and canon[0]["href"] == want, f"[{lang}] canonical is {want}")
        hl = {l["hreflang"]: l["href"] for l in p.links if l.get("hreflang")}
        check(hl == {"th": SITE_URL + "/", "en": SITE_URL + "/en/", "x-default": SITE_URL + "/"}, f"[{lang}] hreflang set {hl}")
        for k in ("og:title", "og:description", "og:image", "og:url", "twitter:card", "twitter:image", "geo.region", "robots"):
            check(p.meta.get(k), f"[{lang}] meta {k}")
        check(p.meta.get("og:url") == want, f"[{lang}] og:url")
        check(any("llms.txt" in l.get("href", "") for l in p.links), f"[{lang}] links llms.txt")
        check(any("llms-full.txt" in l.get("href", "") for l in p.links), f"[{lang}] links llms-full.txt")
        pre = [l for l in p.links if l.get("rel") == "preload" and l.get("as") == "image"]
        check(len(pre) == 1 and "hero" in pre[0].get("imagesrcset", ""), f"[{lang}] hero image preload")

        # --- JSON-LD ---
        check(len(p.ld) == 1, f"[{lang}] one JSON-LD block")
        graph = json.loads(p.ld[0])["@graph"]
        types = {g["@type"]: g for g in graph}
        check(set(types) == {"CafeOrCoffeeShop", "WebPage", "FAQPage", "WebSite"}, f"[{lang}] JSON-LD types {set(types)}")
        biz, faq = types["CafeOrCoffeeShop"], types["FAQPage"]
        check(biz["telephone"] == PHONE_E164, f"[{lang}] JSON-LD phone")
        check((biz["geo"]["latitude"], biz["geo"]["longitude"]) == (LAT, LNG), f"[{lang}] JSON-LD coordinates")
        check(len(biz["makesOffer"]) == len(t["promos"]), f"[{lang}] one Offer per promotion")
        check(all(i["caption"] for i in biz["image"]), f"[{lang}] JSON-LD images have captions")
        for img in biz["image"]:
            lp = local_path(img["url"], rel)
            check(os.path.exists(os.path.join(ROOT, lp)), f"[{lang}] JSON-LD image missing {img['url']}")
        menu_items = [m for sec in biz["hasMenu"]["hasMenuSection"] for s in sec["hasMenuSection"] for m in s["hasMenuItem"]]
        items = [m["name"] for m in menu_items]
        for m in menu_items:
            if "image" in m:
                check(os.path.exists(os.path.join(ROOT, local_path(m["image"], rel))), f"[{lang}] menu image missing {m['image']}")
        check(sum("image" in m for m in menu_items) == len(MENU_IMAGE_IDS), f"[{lang}] every mapped item has an image in JSON-LD")
        check(len(items) == len(ALL_ITEMS) == len(set(map(str, items))) or len(items) == len(ALL_ITEMS), f"[{lang}] JSON-LD lists every menu item ({len(items)})")
        # FAQ in JSON-LD must match the visible FAQ word for word
        visible = re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", raw, re.S)
        import html as _h
        vis = [(_h.unescape(q), _h.unescape(a)) for q, a in visible]
        ld_faq = [(q["name"], q["acceptedAnswer"]["text"]) for q in faq["mainEntity"]]
        check(vis == ld_faq == t["faq"], f"[{lang}] FAQ identical in page, JSON-LD and copy ({len(vis)}/{len(ld_faq)})")

        # --- visible facts agree with the structured data ---
        body = text_of(raw)
        check("083 085 0563" in body, f"[{lang}] visible phone")
        check(f"tel:{PHONE_E164}" in raw, f"[{lang}] tel: link")
        check(t["hours_val"] in body, f"[{lang}] visible opening hours")
        check(f"N {LAT:.4f}" in body, f"[{lang}] visible coordinates")

        # --- performance budget ---
        check(len(raw.encode()) < 90_000, f"[{lang}] HTML size {len(raw.encode())} bytes")

    # --- cross-language ---
    th, en = pages["th"], pages["en"]
    check(len(th.ids) == len(en.ids) and sorted(th.ids) == sorted(en.ids), "Thai and English pages have the same ids")
    check([h[0] for h in th.headings] == [h[0] for h in en.headings], "Thai and English pages have the same heading structure")
    check(len(th.imgs) == len(en.imgs), "same number of images in both languages")

    # --- robots / sitemap / llms ---
    robots = read("robots.txt")
    check(f"Sitemap: {SITE_URL}/sitemap.xml" in robots, "robots.txt names the sitemap")
    for bot in ("GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "OAI-SearchBot"):
        check(re.search(rf"User-agent: {bot}\nAllow: /", robots), f"robots.txt allows {bot}")
    check("Disallow" not in robots, "robots.txt blocks nothing")

    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "i": "http://www.google.com/schemas/sitemap-image/1.1",
          "x": "http://www.w3.org/1999/xhtml"}
    tree = ET.fromstring(read("sitemap.xml"))
    locs = [u.find("s:loc", ns).text for u in tree.findall("s:url", ns)]
    check(locs == [SITE_URL + "/", SITE_URL + "/en/"], f"sitemap locs {locs}")
    for u in tree.findall("s:url", ns):
        check(len(u.findall("x:link", ns)) == 3, "sitemap hreflang alternates")
        for im in u.findall("i:image", ns):
            check(os.path.exists(os.path.join(ROOT, local_path(im.find("i:loc", ns).text, "index.html"))), "sitemap image exists")
            check((im.find("i:caption", ns).text or "").strip() != "", "sitemap image caption")

    llms, full = read("llms.txt"), read("llms-full.txt")
    check(llms.startswith("# "), "llms.txt starts with an H1")
    check(re.search(r"^> .+", llms, re.M) is not None, "llms.txt has a summary blockquote")
    check(f"{SITE_URL}/llms-full.txt" in llms, "llms.txt points to llms-full.txt")
    for u in re.findall(r"\]\((https?://[^)]+)\)", llms + full):
        lp = local_path(u, "llms.txt")
        if lp:
            check(os.path.exists(os.path.join(ROOT, lp)), f"llms link target missing {u}")
    for name_th, name_en in [(i[0], i[1]) for i in ALL_ITEMS]:
        check(name_th in full and name_en in full, f"llms-full.txt lists menu item {name_en}")
    for lang in ("th", "en"):
        for q, a in COPY[lang]["faq"]:
            check(q in full and a in full, f"llms-full.txt has FAQ: {q}")
    check(PHONE_E164 in llms and PHONE_E164 in full, "llms files contain the phone number")

    # --- misc files ---
    for rel in ("favicon.svg", "404.html", ".nojekyll", "style.css", "img/og.jpg", "img/hero.webp", "img/hero-800.webp"):
        check(os.path.exists(os.path.join(ROOT, rel)), f"{rel} exists")
    check("noindex" in read("404.html"), "404.html is noindex")
    css = read("style.css")
    for u in re.findall(r"url\(([^)]+)\)", css):
        check(os.path.exists(os.path.join(ROOT, u)), f"css font missing {u}")
    check(len(css.encode()) < 25_000, f"CSS size {len(css.encode())} bytes")

    # --- no orphan or stale images ---
    used = set()
    for rel in ("index.html", "en/index.html", "llms.txt", "llms-full.txt", "sitemap.xml", "style.css"):
        used |= {m.replace("img/", "") for m in re.findall(r"img/[A-Za-z0-9/\-]+\.(?:jpg|webp)", read(rel))}
    for d, _, fs in os.walk(os.path.join(ROOT, "img")):
        for f in fs:
            r = os.path.relpath(os.path.join(d, f), os.path.join(ROOT, "img")).replace(os.sep, "/")
            check(r in used or r in ("og.jpg", "hero-800.webp"), f"orphan image img/{r}")

    print(f"\n{'ALL CHECKS PASSED' if not FAILS else str(len(FAILS)) + ' CHECK(S) FAILED'}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
