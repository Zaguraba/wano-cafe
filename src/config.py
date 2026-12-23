"""Shop facts and site-wide constants. Change SITE_URL when the site gets its own domain."""
import os

SITE_URL = "https://zaguraba.github.io/wano-cafe"  # no trailing slash
UPDATED = "2026-12-23"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root (output goes here)

# ---- facts (sources: shop's Facebook page + Google Maps listing) -------------
NAME_TH = "WANO Cafe วาโนะ คาเฟ่"
NAME_EN = "WANO Cafe"
PHONE_DISPLAY = "083 085 0563"
PHONE_E164 = "+66830850563"
LAT, LNG = 15.8601647, 104.6423797
CHRISTMAS = True  # seasonal touch: a greeting above the hero motto and light snow. Set False after the holidays.
MAPS_SHORT = "https://maps.app.goo.gl/Ng9FXAAqMJidj8VS6"
FACEBOOK = "https://www.facebook.com/wano.corp/"
DIRECTIONS = f"https://www.google.com/maps/dir/?api=1&destination={LAT},{LNG}"
MAP_EMBED = f"https://www.google.com/maps?q={LAT},{LNG}&z=17&output=embed"


def page_url(lang):
    return SITE_URL + "/" if lang == "th" else SITE_URL + "/en/"


AI_BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
    "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot", "Amazonbot",
    "Meta-ExternalAgent", "FacebookBot", "cohere-ai", "DuckAssistBot", "MistralAI-User", "Applebot", "GoogleOther",
]
