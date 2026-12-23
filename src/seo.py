"""Machine-readable output for search engines and AI assistants: JSON-LD, llms.txt, robots.txt, sitemap.xml."""
from .config import (AI_BOTS, FACEBOOK, LAT, LNG, MAPS_SHORT, NAME_EN, NAME_TH, PHONE_DISPLAY, PHONE_E164,
                     SITE_URL, UPDATED, page_url)
from .content import COPY
from .menu import DAY, NIGHT


def menu_jsonld(lang):
    def section(s):
        return {
            "@type": "MenuSection",
            "name": s[1] if lang == "th" else s[2],
            "hasMenuItem": [
                {"@type": "MenuItem", "name": it[0] if lang == "th" else it[1]}
                for it in s[3]
            ],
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


def jsonld(lang):
    t = COPY[lang]
    base = page_url("th")
    imgs = [f"{SITE_URL}/img/{n}.jpg" for n in ("n01", "d02", "d05", "n07", "e01", "latte", "drinks", "bingsu", "desserts", "matcha")]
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


def llms_txt():
    th, en = COPY["th"], COPY["en"]
    out = [f"# {NAME_EN} ({NAME_TH})", "",
           f"> {en['tagline']}. {en['desc']}", "",
           "Slogan: To Work To Wine To Wano", "",
           "## Key facts / ข้อมูลสำคัญ", "",
           f"- Address: {en['address']}",
           f"- ที่อยู่: {th['address']}",
           f"- Opening hours: {en['hours_val']} / {th['hours_val']}",
           f"- Phone: {PHONE_DISPLAY} ({PHONE_E164})",
           f"- Location: {LAT}, {LNG} - {MAPS_SHORT}",
           f"- Facebook: {FACEBOOK}", "",
           "## Pages", "",
           f"- [Thai / ภาษาไทย]({page_url('th')})",
           f"- [English]({page_url('en')})", "",
           "## FAQ", ""]
    for q, a in en["faq"]:
        out += [f"### {q}", a, ""]
    out += ["## คำถามที่พบบ่อย", ""]
    for q, a in th["faq"]:
        out += [f"### {q}", a, ""]
    out.append(f"Last updated / อัปเดตล่าสุด: {UPDATED}")
    return "\n".join(out) + "\n"


def robots():
    lines = ["# AI and search crawlers are welcome on this site.", "User-agent: *", "Allow: /", ""]
    for bot in AI_BOTS:
        lines += [f"User-agent: {bot}", "Allow: /", ""]
    lines.append(f"Sitemap: {SITE_URL}/sitemap.xml")
    return "\n".join(lines) + "\n"


def sitemap():
    def entry(lang):
        return (f"  <url>\n    <loc>{page_url(lang)}</loc>\n    <lastmod>{UPDATED}</lastmod>\n"
                f'    <xhtml:link rel="alternate" hreflang="th" href="{page_url("th")}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="en" href="{page_url("en")}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{page_url("th")}"/>\n  </url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + entry("th") + "\n" + entry("en") + "\n</urlset>\n")
