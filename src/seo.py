"""Machine-readable output for search engines and AI assistants: JSON-LD, llms.txt, robots.txt, sitemap.xml."""
import html

from .config import (AI_BOTS, FACEBOOK, LAT, LNG, MAPS_SHORT, NAME_EN, NAME_TH, PHONE_DISPLAY, PHONE_E164,
                     SITE_URL, UPDATED, page_url)
from .content import COPY
from .menu import DAY, NIGHT
from .menu_images import MENU_IMAGE_IDS
from .photos import ATMO_GROUPS, PROMO_IMGS, alt


def menu_jsonld(lang):
    def menu_item(section_id, it):
        item = {"@type": "MenuItem", "name": it[0] if lang == "th" else it[1]}
        tid = MENU_IMAGE_IDS.get((section_id, it[0]))
        if tid:
            item["image"] = f"{SITE_URL}/img/m/{tid}.webp"
        return item

    def section(s):
        return {
            "@type": "MenuSection",
            "name": s[1] if lang == "th" else s[2],
            "hasMenuItem": [menu_item(s[0], it) for it in s[3]],
        }
    label_day = COPY[lang]["menu_day"]
    label_night = COPY[lang]["menu_night"]
    return {
        "@type": "Menu", "name": COPY[lang]["h_menu"], "inLanguage": lang,
        "hasMenuSection": [
            {"@type": "MenuSection", "name": label_day, "hasMenuSection": [section(s) for s in DAY]},
            {"@type": "MenuSection", "name": label_night, "hasMenuSection": [section(s) for s in NIGHT]},
        ],
    }


# schema.org details for the three promotions, same order as COPY[lang]["promos"]
OFFER_EXTRA = [
    {},
    {},
    {"price": "129", "priceCurrency": "THB"},
]


def jsonld(lang):
    t = COPY[lang]
    base = page_url("th")
    imgs = [{"@type": "ImageObject", "url": f"{SITE_URL}/img/{n}.jpg", "caption": alt(n, lang)}
            for n in ("n01", "d02", "d05", "n07", "e01", "soda-pop", "drinks", "matcha", "pandan-toast", "americano", "fresh-milk", "butter-toast", "strawberry-pang-yen")]
    biz = {
        "@type": "CafeOrCoffeeShop",
        "@id": base + "#business",
        "name": t["name"],
        "slogan": "To Work To Wine To Wano",
        "alternateName": ["WANO Cafe", "วาโนะ คาเฟ่", "วาโนะ (WANO) บายพาส"],
        "description": t["desc"],
        "url": page_url(lang),
        "image": imgs,
        "telephone": PHONE_E164,
        "servesCuisine": ["Coffee", "Matcha", "Tea", "Bakery", "Thai toast and milk desserts"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "ข้าง โมโม่ ซุปเปอร์สโตร์&ยา บายพาส" if lang == "th" else "Beside Momo Superstore & Yaa Bypass",
            "addressLocality": "ต.บุ่ง อ.เมืองอำนาจเจริญ" if lang == "th" else "Tambon Bung, Mueang Amnat Charoen",
            "addressRegion": "อำนาจเจริญ" if lang == "th" else "Amnat Charoen",
            "postalCode": "37000",
            "addressCountry": "TH",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
        "hasMap": MAPS_SHORT,
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "07:00", "closes": "00:00",
        }],
        "amenityFeature": [
            {"@type": "LocationFeatureSpecification", "name": "Free parking", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Restrooms", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Dine-in", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Takeaway", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Wi-Fi", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Power outlets", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Air conditioning", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Indoor and outdoor seating", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Child-friendly", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Pets allowed (outdoor area only)", "value": True},
            {"@type": "LocationFeatureSpecification", "name": "Meeting room (recommended up to 15 people)", "value": True},
        ],
        "paymentAccepted": "Cash, QR code",
        "currenciesAccepted": "THB",
        "sameAs": [FACEBOOK, MAPS_SHORT],
        "areaServed": {"@type": "City", "name": "Amnat Charoen"},
        "makesOffer": [{"@type": "Offer", "name": name, "description": sub, **extra}
                       for name, sub, extra in zip(t["promos"], t["promo_sub"], OFFER_EXTRA)],
        "hasMenu": menu_jsonld(lang),
        "inLanguage": lang,
    }
    faq = {
        "@type": "FAQPage",
        "@id": page_url(lang) + "#faq",
        "inLanguage": lang,
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in t["faq"]
        ],
    }
    site = {"@type": "WebSite", "@id": base + "#website", "name": NAME_EN, "url": base, "inLanguage": ["th", "en"]}
    page = {
        "@type": "WebPage", "@id": page_url(lang) + "#webpage", "url": page_url(lang),
        "name": t["title"], "description": t["desc"], "inLanguage": lang,
        "isPartOf": {"@id": base + "#website"}, "about": {"@id": base + "#business"},
        "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE_URL}/img/og.jpg", "width": 1200, "height": 630},
        "dateModified": UPDATED,
    }
    return {"@context": "https://schema.org", "@graph": [biz, page, faq, site]}


def _facts(lang):
    t = COPY[lang]
    return [f"- {t['l_address']}: {t['address']}",
            f"- {t['l_hours']}: {t['hours_val']}",
            f"- {t['l_phone']}: {PHONE_DISPLAY} ({PHONE_E164})",
            f"- {t['l_parking']}: {t['parking_val']}",
            f"- {t['h_reviews']}: {t['reviews']}",
            f"- GPS: {LAT}, {LNG} ({MAPS_SHORT})",
            f"- Facebook: {FACEBOOK}"]


def llms_txt():
    """Short index for AI assistants (https://llmstxt.org): what the shop is, key facts, where the details are."""
    th, en = COPY["th"], COPY["en"]
    out = [f"# {NAME_EN} ({NAME_TH})", "",
           f"> {en['desc']}", "",
           "Slogan: To Work To Wine To Wano", "",
           "## Key facts / ข้อมูลสำคัญ", ""]
    out += _facts("en") + [f"- ที่อยู่: {th['address']}", f"- เวลาเปิด: {th['hours_val']}", ""]
    out += ["## Pages", "",
            f"- [Thai / ภาษาไทย]({page_url('th')}): full website in Thai",
            f"- [English]({page_url('en')}): full website in English",
            f"- [Complete content as plain text]({SITE_URL}/llms-full.txt): menu, promotions, amenities, directions and FAQ in both languages",
            "", "## FAQ", ""]
    for q, a in en["faq"]:
        out += [f"### {q}", a, ""]
    out += ["## คำถามที่พบบ่อย", ""]
    for q, a in th["faq"]:
        out += [f"### {q}", a, ""]
    out += ["## Optional", "",
            f"- [Facebook page]({FACEBOOK}): news and events",
            f"- [Google Maps]({MAPS_SHORT}): location and reviews", "",
            f"Last updated / อัปเดตล่าสุด: {UPDATED}"]
    return "\n".join(out) + "\n"


def llms_full_txt():
    """Everything on the site as plain Markdown, English first then Thai, so an assistant can answer from one fetch."""
    out = [f"# {NAME_EN} ({NAME_TH}) - complete content", "",
           f"Page: {page_url('en')} (English) and {page_url('th')} (Thai). Last updated {UPDATED}.", ""]
    for lang in ("en", "th"):
        t = COPY[lang]
        out += [f"# {t['name']} [{lang.upper()}]", "", f"> {t['desc']}", "",
                f"## {t['h_info']}", ""] + _facts(lang) + [""]
        out += [f"## {t['h_about']}", ""] + [f"{p}\n" for p in t["about"]]
        out += [f"## {t['h_amen']}", ""] + [f"- {a}" for a in t["amen"]] + [""]
        out += [f"## {t['h_rec']}", "", t["rec_note"], ""]
        for heading, rows in t["rec_groups"]:
            out += [f"### {heading}", ""] + [f"- **{ttl}**: {desc}" for _, ttl, desc in rows] + [""]
        out += [f"## {t['h_promo']}", ""] + [f"- **{p}**: {sub}" for p, sub in zip(t["promos"], t["promo_sub"])]
        out += ["", t["promo_note"], "", f"### {t['h_news']}", "", t["news"], ""]
        out += [f"## {t['h_menu']}", "", t["menu_note"], ""]
        for label, sections in ((t["menu_day"], DAY), (t["menu_night"], NIGHT)):
            out += [f"### {label}", ""]
            for _, th_name, en_name, items in sections:
                out.append(f"- **{th_name if lang == 'th' else en_name}**: "
                           + ", ".join(i[0] if lang == "th" else i[1] for i in items))
            out.append("")
        out += [f"## {t['h_atmo']}", ""]
        for gid, th_title, en_title, names in ATMO_GROUPS:
            out += [f"### {th_title if lang == 'th' else en_title}", ""]
            out += [f"- [{alt(n, lang)}]({SITE_URL}/img/{n}.jpg)" for n in names]
            out.append("")
        out += [f"## {t['h_faq']}", ""]
        for q, a in t["faq"]:
            out += [f"### {q}", a, ""]
        out += [f"## {t['route_h']}", ""] + [f"{i}. {step}" for i, step in enumerate(t["route_steps"], 1)] + [""]
    return "\n".join(out) + "\n"


def robots():
    lines = ["# AI and search crawlers are welcome on this site.",
             f"# Summary for AI assistants: {SITE_URL}/llms.txt  |  full content: {SITE_URL}/llms-full.txt",
             "User-agent: *", "Allow: /", ""]
    for bot in AI_BOTS:
        lines += [f"User-agent: {bot}", "Allow: /", ""]
    lines.append(f"Sitemap: {SITE_URL}/sitemap.xml")
    return "\n".join(lines) + "\n"


def sitemap():
    """Both language pages with hreflang alternates, plus the photos shown on each page (captions in that language)."""
    def entry(lang):
        photos = [n for _, _, _, names in ATMO_GROUPS for n in names] + list(PROMO_IMGS)
        images = "".join(
            f"\n    <image:image><image:loc>{SITE_URL}/img/{n}.jpg</image:loc>"
            f"<image:caption>{html.escape(alt(n, lang))}</image:caption></image:image>"
            for n in photos)
        return (f"  <url>\n    <loc>{page_url(lang)}</loc>\n    <lastmod>{UPDATED}</lastmod>\n"
                f'    <xhtml:link rel="alternate" hreflang="th" href="{page_url("th")}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="en" href="{page_url("en")}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url("th")}"/>{images}\n  </url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml"'
            ' xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
            + entry("th") + "\n" + entry("en") + "\n</urlset>\n")
