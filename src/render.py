"""Renders one language of the page (Thai at /, English at /en/) from the copy, menu and photo registry."""
import html
import json
import os

from .config import (CHRISTMAS, DIRECTIONS, FACEBOOK, LAT, LNG, MAP_EMBED, MAPS_SHORT, NAME_EN, PHONE_DISPLAY, PHONE_E164,
                     SITE_URL, page_url)
from .content import COPY
from .menu import DAY, NIGHT
from .menu_images import MENU_IMAGE_IDS
from .photos import ATMO_GROUPS, FIT, PROMO_IMGS, PROMO_POS, REC_POS, STORY, alt, size
from .seo import jsonld

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def asset(name):
    with open(os.path.join(ASSETS, name), encoding="utf-8", newline="") as f:
        return f.read()


MASCOT = asset("mascot.html")  # decorative glider drawn from the WANO logo idea
SITE_JS = asset("site.js")
LIGHTBOX = asset("lightbox.js")


def esc(s):
    return html.escape(str(s), quote=True)


HERO_SIZES = "(min-width:1200px) 1160px, 100vw"
OG_IMAGE = f"{SITE_URL}/img/og.jpg"


def head_tags(t, lang, root):
    """SEO / social / AI-discovery tags for <head>, generated from one place so they stay consistent."""
    title, desc = esc(t["title"]), esc(t["desc"])
    og_alt = esc(alt("n01", lang))
    url = page_url(lang)
    meta = lambda k, n, v: f'<meta {k}="{n}" content="{v}">'  # noqa: E731
    return "\n".join([
        f'<link rel="canonical" href="{url}">',
        *(f'<link rel="alternate" hreflang="{h}" href="{page_url(l)}">' for h, l in (("th", "th"), ("en", "en"), ("x-default", "th"))),
        meta("name", "robots", "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"),
        meta("name", "author", esc(NAME_EN)),
        meta("name", "theme-color", "#0c0c0e"),
        meta("name", "color-scheme", "dark"),
        # Open Graph (Facebook, LINE, messengers, many AI link previews)
        meta("property", "og:type", "business.business"),
        meta("property", "og:site_name", esc(NAME_EN)),
        meta("property", "og:title", title),
        meta("property", "og:description", desc),
        meta("property", "og:url", url),
        meta("property", "og:locale", t["locale"]),
        meta("property", "og:image", OG_IMAGE),
        meta("property", "og:image:width", "1200"),
        meta("property", "og:image:height", "630"),
        meta("property", "og:image:alt", og_alt),
        meta("property", "place:location:latitude", LAT),
        meta("property", "place:location:longitude", LNG),
        meta("property", "business:contact_data:phone_number", PHONE_E164),
        meta("name", "twitter:card", "summary_large_image"),
        meta("name", "twitter:title", title),
        meta("name", "twitter:description", desc),
        meta("name", "twitter:image", OG_IMAGE),
        meta("name", "twitter:image:alt", og_alt),
        # local-search hints
        meta("name", "geo.region", "TH-37"),
        meta("name", "geo.placename", "Amnat Charoen"),
        meta("name", "geo.position", f"{LAT};{LNG}"),
        meta("name", "ICBM", f"{LAT}, {LNG}"),
        f'<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">',
        # machine-readable summaries for AI assistants
        f'<link rel="alternate" type="text/plain" href="{SITE_URL}/llms.txt" title="llms.txt">',
        f'<link rel="alternate" type="text/plain" href="{SITE_URL}/llms-full.txt" title="llms-full.txt (complete content)">',
        # fonts + LCP image
        f'<link rel="preload" href="{root}fonts/CormorantGaramond-var-latin.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="preload" href="{root}fonts/NotoSerifThai-normal-300_700-thai.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="preload" as="image" href="{root}img/hero.webp" imagesrcset="{root}img/hero-800.webp 800w, {root}img/hero.webp 1800w" imagesizes="{HERO_SIZES}" fetchpriority="high">',
        '<script>document.documentElement.classList.add("js")</script>',
    ])


def render(lang):
    t = COPY[lang]
    lightbox_js = LIGHTBOX.replace("__CLOSE__", t["lb_close"]).replace("__PREV__", t["lb_prev"]).replace("__NEXT__", t["lb_next"])
    root = "" if lang == "th" else "../"
    other = "en" if lang == "th" else "th"
    hero_alt = alt("hero", lang)

    def menu_block(title, sections):
        out = [f'<h3 class="menu-part">{esc(title)}</h3>', '<div class="menu-grid">']
        for sid, th, en, items in sections:
            out.append(f'<section class="menu-card" id="m-{esc(sid)}"><h4><span>{esc(th if lang == "th" else en)}</span><span class="cnt">{len(items)}</span></h4><ul>')
            for it in items:
                primary = it[0] if lang == "th" else it[1]
                secondary = it[1] if lang == "th" else it[0]
                sec = f'<small>{esc(secondary)}</small>' if sid not in ("pang-ping", "pang-nueng", "pang-yen", "milk") else ""
                tid = MENU_IMAGE_IDS.get((sid, it[0]))
                pic = (f'<img class="mi" src="{root}img/m/{tid}.webp" alt="" width="160" height="160" loading="lazy">' if tid
                       else '<span class="mi ph" aria-hidden="true"></span>')
                out.append(f'<li>{pic}<span class="t"><span class="n">{esc(primary)}</span>{sec}</span></li>')
            out.append('</ul></section>')
        out.append('</div>')
        return "\n".join(out)

    def fig(n, caption, group):
        w, h = size(f"img/t/{n}.webp")
        a = esc(alt(n, lang))
        cap = f"<figcaption>{a}</figcaption>" if caption else ""
        cls = ' class="fit"' if n in FIT else ""
        return (f'<figure><a class="lb" data-g="{group}" data-cap="{a}" href="{root}img/{n}.jpg">'
                f'<img src="{root}img/t/{n}.webp" alt="{a}" width="{w}" height="{h}"{cls} loading="lazy"></a>{cap}</figure>')

    atmo = "\n".join(
        f'<h3 id="p-{gid}">{esc(th if lang == "th" else en)}</h3>\n<p class="story">{esc(STORY[gid][0 if lang == "th" else 1])}</p>\n<div class="grid wide">\n'
        + "\n".join(fig(n, gid == "events", gid) for n in names)
        + "\n</div>"
        for gid, th, en, names in ATMO_GROUPS
    )
    faq = "\n".join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in t["faq"]
    )
    about = "\n".join(f"<p>{esc(p)}</p>" for p in t["about"])
    route_steps = "".join(f"<li>{esc(s)}</li>" for s in t["route_steps"])
    amen = "".join(f"<li>{esc(a)}</li>" for a in t["amen"])
    def rec_card(img, title, desc):
        w, h = size(f"img/t/{img}.webp")
        return (f'<article class="rec"><div class="rec-img"><img src="{root}img/t/{img}.webp" alt="{esc(alt(img, lang))}" width="{w}" height="{h}" loading="lazy" style="object-position:{REC_POS[img]}"></div>'
                f'<h4>{esc(title)}</h4><p>{esc(desc)}</p></article>')
    rec = "\n".join(
        f'<h3 class="rec-h">{esc(heading)}</h3>\n<div class="recs">\n' + "\n".join(rec_card(*row) for row in rows) + '\n</div>'
        for heading, rows in t["rec_groups"])
    def head(no, jp, key):
        return (f'<p class="eyebrow"><span class="no">{no}</span><span class="jp" lang="ja" aria-hidden="true">{jp}</span></p>'
                f'<h2>{esc(t[key])}</h2>')
    hd = {k: head(no, jp, key) for k, no, jp, key in (
        ("info", "01", "店舗情報", "h_info"), ("about", "02", "私たちについて", "h_about"), ("amen", "03", "設備", "h_amen"),
        ("rec", "04", "おすすめ", "h_rec"), ("promo", "05", "特典", "h_promo"), ("menu", "06", "メニュー", "h_menu"),
        ("atmo", "07", "雰囲気", "h_atmo"), ("faq", "08", "よくある質問", "h_faq"), ("map", "09", "アクセス", "h_map"))}
    petals = "".join(
        f'<i class="petal" style="--l:{l}%;--d:{d}s;--t:{tt}s;--s:{sz}px"></i>'
        for l, d, tt, sz in ((6, 0, 17, 11), (17, 5, 21, 8), (28, 11, 19, 12), (39, 2, 23, 9), (51, 8, 18, 13),
                             (62, 14, 22, 8), (72, 4, 20, 11), (83, 10, 24, 9), (92, 16, 18, 12), (45, 19, 26, 7)))
    snow = "".join(
        f'<i class="snow" style="--l:{l}%;--d:{d}s;--t:{tt}s;--s:{sz}px"></i>'
        for l, d, tt, sz in ((3, 0, 11, 6), (9, 5, 14, 4), (15, 2, 10, 8), (22, 8, 13, 5), (29, 1, 12, 7), (36, 6, 15, 4), (43, 3, 11, 6),
                             (50, 9, 14, 8), (57, 0, 12, 5), (64, 7, 10, 7), (71, 2, 13, 4), (78, 10, 15, 6), (85, 4, 11, 8),
                             (91, 8, 14, 5), (97, 1, 12, 6), (33, 12, 16, 5), (68, 11, 13, 4), (46, 14, 15, 6))
    ) if CHRISTMAS else ""
    lights = "<i></i>" * 20 if CHRISTMAS else ""
    lights = f'<div class="lights" aria-hidden="true">{lights}</div>' if CHRISTMAS else ""
    season = f'<p class="season">{esc(t["season"])}</p>' if CHRISTMAS else ""
    def promo_li(p, sub, img):
        w, h = size(f"img/t/{img}.webp")
        a = esc(alt(img, lang))
        return (f'<li><a class="lb promo-img" data-g="promo" data-cap="{a}" href="{root}img/{img}.jpg">'
                f'<img src="{root}img/t/{img}.webp" alt="{a}" width="{w}" height="{h}" loading="lazy" style="object-position:{PROMO_POS[img]}"></a>'
                f'<div class="promo-t"><strong>{esc(p)}</strong><span>{esc(sub)}</span></div></li>')
    promos = "".join(promo_li(p, sub, img) for p, sub, img in zip(t["promos"], t["promo_sub"], PROMO_IMGS))
    ld = json.dumps(jsonld(lang), ensure_ascii=False, separators=(",", ":"))

    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
{head_tags(t, lang, root)}
<link rel="stylesheet" href="{root}style.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#main">{esc(t['skip'])}</a>
<div class="progress" aria-hidden="true"></div>
{MASCOT}
<header class="top">
  <a class="brand" href="{page_url(lang)}">{esc(t['name'])}</a>
  <nav aria-label="{esc(t['nav_label'])}">
    <a href="#recommended">{esc(t['h_rec'])}</a>
    <a href="#promotions">{esc(t['h_promo'])}</a>
    <a href="#menu">{esc(t['menu_label'])}</a>
    <a href="#atmosphere">{esc(t['nav_atmo'])}</a>
    <a href="#faq">FAQ</a>
    <a href="#map">{esc(t['h_map'])}</a>
  </nav>
  <a class="lang" href="{t['other_href']}" hreflang="{other}" lang="{other}">{esc(t['other_lang'])}</a>
</header>
<main id="main">
<section class="hero" id="top">
  {lights}<div class="petals" aria-hidden="true">{petals}{snow}</div>
  <figure class="hero-frame">
    <img src="{root}img/hero.webp" srcset="{root}img/hero-800.webp 800w, {root}img/hero.webp 1800w" sizes="{HERO_SIZES}" width="1800" height="900" alt="{esc(hero_alt)}" fetchpriority="high">
  </figure>
  <span class="vert" lang="ja" aria-hidden="true">ここの時間</span>
  <div class="hero-text">
    {season}<p class="motto">To Work <i>·</i> To Wine <i>·</i> To Wano</p>
    <h1><span class="wm">WANO</span> <span class="wm-sub">Cafe วาโนะ คาเฟ่</span></h1>
    <p class="hero-tag">{esc(t['tagline'])}</p>
    <p class="hero-hours"><span>{esc(t['hours_val'])}</span></p>
    <p class="cta"><a class="btn" href="{DIRECTIONS}">{esc(t['btn_dir'])}</a> <a class="btn alt" href="tel:{PHONE_E164}">{esc(t['btn_call'])}</a></p>
  </div>
</section>

<section id="info">
  <div class="split"><div class="split-h">{hd['info']}</div>
  <dl class="facts">
    <dt>{esc(t['l_address'])}</dt><dd><address>{esc(t['address'])}</address></dd>
    <dt>{esc(t['l_hours'])}</dt><dd>{esc(t['hours_val'])}</dd>
    <dt>{esc(t['l_phone'])}</dt><dd><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></dd>
    <dt>{esc(t['l_parking'])}</dt><dd>{esc(t['parking_val'])}</dd>
    <dt>{esc(t['h_reviews'])}</dt><dd>{esc(t['reviews'])} · <a href="{MAPS_SHORT}" rel="noopener">{esc(t['reviews_link'])}</a></dd>
  </dl></div>
</section>

<section id="about">
  <div class="split"><div class="split-h">{hd['about']}</div>
  <div class="split-b about">{about}</div></div>
</section>

<section id="amenities">
  {hd['amen']}
  <ul class="chips">{amen}</ul>
</section>

<section id="recommended">
  {hd['rec']}
  <p class="note">{esc(t['rec_note'])}</p>
{rec}
</section>

<section id="promotions">
  {hd['promo']}
  <ul class="promos">{promos}</ul>
  <p class="note">{esc(t['promo_note'])}</p>
  <h3>{esc(t['h_news'])}</h3>
  <p>{esc(t['news'])}</p>
</section>

<section id="menu">
  {hd['menu']}
  <p class="note">{esc(t['menu_note'])}</p>
  {menu_block(t['menu_day'], DAY)}
  {menu_block(t['menu_night'], NIGHT)}
</section>

<section id="atmosphere">
  {hd['atmo']}
{atmo}
</section>

<section id="faq">
  {hd['faq']}
  {faq}
</section>

<section id="map">
  {hd['map']}
  <h3>{esc(t['route_h'])}</h3>
  <ol class="route">{route_steps}</ol>
  <iframe title="{esc(t['map_title'])}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
  <p class="cta"><a class="btn" href="{DIRECTIONS}">{esc(t['btn_dir'])}</a></p>
</section>
</main>
<footer>
  <p class="foot-wm" aria-hidden="true">WANO</p>
  <p class="foot-motto">To Work <i>·</i> To Wine <i>·</i> To Wano</p>
  <p>{esc(t['follow'])}: <a href="{FACEBOOK}" rel="noopener">Facebook</a> · <a href="{MAPS_SHORT}" rel="noopener">Google Maps</a> · <a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></p>
  <p><a href="#top">↑ {esc(t['to_top'])}</a></p>
  <p class="foot-small">{esc(t['updated'])} · {esc(t['footer'])}</p>
</footer>
<a class="totop" href="#top" aria-label="{esc(t['to_top'])}" title="{esc(t['to_top'])}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></a>
<script>
{lightbox_js}{SITE_JS}</script>
</body>
</html>
"""


def render_404():
    """Friendly not-found page for GitHub Pages (absolute URLs because it is served from any path)."""
    th, en = COPY["th"], COPY["en"]
    return f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 | {esc(th['name'])}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{SITE_URL}/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{SITE_URL}/style.css">
</head>
<body>
<main id="main"><section class="hero" style="min-height:70vh;display:grid;align-content:center">
<p class="motto">404</p>
<h1><span class="wm">WANO</span></h1>
<p>{esc(th['name'])} &middot; ไม่พบหน้าที่คุณต้องการ / Page not found</p>
<p class="cta"><a class="btn" href="{page_url('th')}">หน้าแรก</a> <a class="btn alt" href="{page_url('en')}">{esc(en['name'])} (English)</a></p>
</section></main>
</body>
</html>
"""
