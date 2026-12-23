"""Photo registry (which source file becomes which web image, with alt text) and the image pipeline."""
import functools
import glob
import os

from PIL import Image, ImageOps

from .config import ROOT
from .content import COPY
from .menu_images import CUSTOM_SOURCES, MENU_IMAGE_IDS, SOURCE_DIR as MENU_SRC

PHOTO_SRC_A = r"E:\wanocorp\รูปร้าน-facebook"
PHOTO_SRC_B = os.path.join(PHOTO_SRC_A, "เมนู")

# ---- photos -------------------------------------------------------------------
# (output name, source folder, file prefix, max px, alt TH, alt EN)
PHOTOS = [
    ("drinks", PHOTO_SRC_A, "15", 1000, "เครื่องดื่มเย็นสามแก้วท็อปด้วยวิปครีมและบิสคอฟฟ์", "Three iced drinks topped with whipped cream and Biscoff"),
    ("matcha", r"E:\รูปร้าน-เพิ่ม", "rec-matcha-latte", 1000, "มัทฉะลาเต้เย็นสองชั้น วางบนถาดไม้ไผ่", "Iced layered matcha latte on a bamboo tray"),
    ("soda-pop", r"E:\รูปร้าน-เพิ่ม", "rec-soda-pop", 1000, "โซดาป๊อปสีส้มอ่อนพร้อมเม็ดไข่มุกหลากสี ในแก้วโลโก้ WANO", "Light-orange Soda Pop with coloured pearls in a WANO-logo cup"),
    ("fresh-milk", r"E:\รูปร้าน-เพิ่ม", "rec-fresh-milk", 1000, "นมสดในแก้วเซรามิกสีขาวบนโต๊ะไม้", "Fresh milk in a white ceramic cup on a wooden table"),
    ("butter-toast", MENU_SRC, "663.", 1000, "ปังปิ้งเนยนมน้ำตาลบนจานสีขาว", "Butter, milk and sugar toast on a white plate"),
    ("pandan-toast", PHOTO_SRC_B, "B02", 1000, "ปังปิ้งสังขยาใบเตยสีเขียวบนจานสีดำ", "Toast covered in green pandan custard on a dark plate"),
    ("strawberry-pang-yen", MENU_SRC, "718.", 1000, "ปังเย็นสตรอว์เบอร์รีราดวิปครีมในถ้วยสีเขียวเข้ม", "Chilled bread with strawberries and whipped cream in a dark green bowl"),
    ("americano", os.path.join(PHOTO_SRC_B), "D04", 1000, "อเมริกาโนเย็นสามแก้ว", "Three iced Americanos"),
]
PHOTO_SRC_E = r"E:\รูปร้าน"
_D4 = r"E:\รูปร้าน-เพิ่ม"
_D1, _D2, _D3 = (os.path.join(PHOTO_SRC_E, s) for s in ("07.00-17.00", "17.00-24.00", "งานและกิจกรรม"))
# photos the owner picked, one folder per group: (out, folder, exact file name, alt TH, alt EN)
_ATMO = [
    ("d01", _D1, "G482.jpg", "สนามหญ้าและพื้นที่สีเขียวรอบร้านวาโนะ คาเฟ่", "Lawn and greenery around WANO Cafe"),
    ("d02", _D1, "20261120_130748.jpg", "ตัวร้านและโต๊ะริมสนามหญ้าใต้ท้องฟ้าสีคราม", "The café and garden tables under a blue sky"),
    ("d03", _D1, "ดีไซน์ที่ยังไม่ได้ตั้งชื่อ(79).png", "ตัวร้านมองจากสนามหญ้าด้านนอก", "The café seen from the lawn outside"),
    ("d04", _D1, "LINE_20261214_175906.jpg", "ต้นไม้ใหญ่ประดับโคมกระดาษและตัวร้านด้านหลัง", "Large tree hung with paper lanterns, the café behind it"),
    ("d05", _D1, "F03_ภายในร้าน_กลางวัน.jpg", "ภายในร้านตอนกลางวัน โต๊ะเก้าอี้ไม้และต้นไม้ประดับ", "Daytime interior with wooden tables, chairs and plants"),
    ("d06", _D1, "G533.jpg", "มุมต้นไม้ประดับภายในร้านข้างหน้าต่างกระจก", "Indoor plants beside the glass windows"),
    ("d07", _D1, "ดีไซน์ที่ยังไม่ได้ตั้งชื่อ(78).png", "เคาน์เตอร์บาร์และโซนนั่งภายในร้าน", "Bar counter and seating area inside the café"),
    ("d08", _D1, "20261213_113315.jpg", "มุมถ่ายรูปป้ายโลโก้ WANO ประดับคริสต์มาส", "Christmas-decorated corner with the WANO logo sign"),
    ("d10", _D1, "841603100_1108969308735077_227422937292302805_n.jpg", "มุมนั่งภายในร้านประดับฮาโลวีน", "Seating corner decorated for Halloween"),
    ("d11", _D1, "843411083_1596218295589464_4579692342923182524_n.jpeg", "ภายในร้านช่วงเทศกาลฮาโลวีน", "Inside the café during Halloween"),
    ("d12", _D1, "856881923_3161492024039497_3104130695924354400_n.jpeg", "โต๊ะนั่งและบาร์ภายในร้านประดับฮาโลวีน", "Tables and bar inside the café, Halloween decorations"),
    ("d13", _D1, "933353184_1696679898710102_3573590968380571469_n.jpeg", "มุมต้นไม้และน้ำพุในร้านประดับฮาโลวีน", "Plant and fountain corner decorated for Halloween"),
    ("n01", _D2, "20261114_174639.jpg", "ตัวร้านยามฟ้าสีน้ำเงิน ไฟในร้านสว่าง", "The café at blue hour with the lights on"),
    ("n02", _D2, "20261129_180314.jpg", "หน้าร้านยามค่ำคืน โต๊ะด้านนอกประดับไฟ", "Shopfront at night with lit outdoor tables"),
    ("n03", _D2, "20261212_184809.jpg", "ภายในร้านตอนกลางคืน ประดับต้นคริสต์มาส", "Interior at night with a Christmas tree"),
    ("n04", _D2, "907755462_2311238896324991_2897841964636207501_n.jpeg", "ป้ายประชาสัมพันธ์วาโนะนมสด เปิดทุกวัน 17.00–24.00 น.", "Announcement graphic: WANO fresh milk, open daily 17:00–24:00"),
    ("n05", _D2, "912722569_1147908891507785_4310540917400064894_n.jpg", "โต๊ะนั่งกลุ่มภายในร้านช่วงกลางคืน", "Group table inside the café in the evening"),
    ("n07", _D2, "G104.jpg", "ทางเดินในสวนและตัวร้านยามพลบค่ำ", "Garden path and café at twilight"),
    ("n08", _D2, "ดีไซน์ที่ยังไม่ได้ตั้งชื่อ(82).png", "ภายในร้านยามค่ำคืนประดับฮาโลวีน", "Interior at night with Halloween decorations"),
    ("n09", _D2, "ดีไซน์ที่ยังไม่ได้ตั้งชื่อ(87).png", "ทีมงานวาโนะให้บริการที่เคาน์เตอร์หน้าร้านยามเย็น", "WANO team serving at the front counter in the evening"),
    ("n10", _D4, "night-20.jpg", "โต๊ะริมทางเดินหน้าร้านยามค่ำ พร้อมนมร้อนและขนมปังกล้วยหอมราดซอส", "Outdoor table at night with hot milk and banana toast"),
    ("n11", _D4, "night-21.jpg", "ป้าย WANO ขนาดใหญ่และโคมไฟกระดาษยามพลบค่ำ", "The large WANO sign and paper lanterns at dusk"),
    ("n12", _D4, "night-22.jpg", "สวนญี่ปุ่นยามค่ำคืน โคมไฟกระดาษ โคมหินและโต๊ะนั่งริมสวน", "Japanese-style garden at night with paper lanterns, a stone lantern and garden seating"),
    ("n13", _D4, "night-23.jpg", "โคมไฟกระดาษลายซากุระและหน้าต่างวงกลมยามค่ำคืน", "Cherry-blossom paper lanterns and the round window at night"),
    ("e01", _D3, "งานคอนแว่นใหญ่ที่วาโนะ.png", "คอนเสิร์ตแว่นใหญ่ที่วาโนะ บนเวทีงานหนาวนี้อำนาจเจริญ", "Waen Yai concert at WANO on the \"Nao Nee Amnat Charoen\" stage"),
    ("e02", _D3, "แว่นใหญ่มาวาโนะ.jpg", "แว่นใหญ่มาวาโนะ ถ่ายรูปกับทีมงานที่ป้าย WANO", "Waen Yai visits WANO and poses with the team at the WANO sign"),
    ("e03", _D3, "ข่าวแว่นใหญ่มาวาโนะ.png", "ข่าวประชาสัมพันธ์: แว่นใหญ่มาวาโนะ", "News clipping: Waen Yai comes to WANO"),
    ("e04", _D3, "งานคอนเสิด.jpg", "ผู้ชมเต็มลานงานคอนเสิร์ตยามค่ำคืน", "Crowd filling the concert ground at night"),
    ("e05", _D3, "15919.jpg", "วงดนตรีบนเวทีงานดนตรีหนาวนี้ที่อำนาจ", "Band on the winter music event stage"),
    ("e06", _D3, "ธามธนา สายรักษ์ มาวาโนะ.jpeg", "ธามธนา สายรักษ์ มาวาโนะ ถ่ายรูปกับทีมงาน", "Thamthana Sairak visits WANO and poses with the team"),
    ("e07", _D3, "พี่ดุ่ย เชียงรัมย์มาวาโนะ.jpeg", "พี่ดุ่ย เชียงรัมย์ มาวาโนะ ถ่ายรูปกับทีมงาน", "Phi Duy Chiang Rum visits WANO and poses with the team"),
    ("e08", _D3, "วงสวัสดีมาวาโนะ.jpeg", "วงสวัสดีมาวาโนะ ถ่ายรูปกับทีมงาน", "The band Sawasdee visits WANO and poses with the team"),
    ("e09", _D3, "สนับสนุนกีฬาสีอำนาจเจริญ.jpeg", "วาโนะสนับสนุนกีฬาสีอำนาจเจริญ", "WANO supports the Amnat Charoen sports day"),
    ("e10", _D3, "ตามรูป.png", "งาน BMW & MINI Meet & Test Drive ที่ WANO Cafe 16–17 ตุลาคม 2569", "BMW & MINI Meet & Test Drive at WANO Cafe, 16–17 October 2026"),
    ("e11", _D3, "793352239_1108844532087286_3692192002216450215_n.jpeg", "เหล่าไบเกอร์แวะพักที่ WANO", "Bikers stopping for a break at WANO"),
]
PHOTOS += [(o, f, name, 1600, th, en) for o, f, name, th, en in _ATMO]
PHOTOS.append(("hero", _D4, "cover-wide.jpg", 1800,
               "ป้าย KOKO NO JIKAN (ここの時間) A Moment of Your Own บนภาพภายในร้านวาโนะ คาเฟ่ ห้องกระจกโปร่ง โต๊ะไม้ และมุมประดับคริสต์มาส",
               "KOKO NO JIKAN (ここの時間) \u2013 A Moment of Your Own: inside WANO Cafe, a bright glass-walled room with wooden tables and Christmas decorations"))
PHOTOS += [
    ("promo1", _D4, "promo-1", 1200, "โปสเตอร์โปรโมชัน ซื้อครบ 5 แก้ว ฟรี 1 แก้ว ไม่ต้องซื้อพร้อมกัน สะสมได้ทุกวัน เฉพาะวันจันทร์–ศุกร์",
     "Promotion poster: buy 5 drinks, get 1 free \u2013 no need to buy together, collect on any day, Monday to Friday only"),
    ("promo2", _D4, "promo-2", 1200, "โปสเตอร์โปรโมชันจับคู่ อเมริกาโน่ + แซนวิช 129 บาท จากราคาปกติ 139 บาท มาตรฐาน อย. ผลิตจากอำนาจเจริญ",
     "Promotion poster: Americano + sandwich set for 129 baht (normally 139 baht), FDA-standard, made in Amnat Charoen"),
    ("promo3", _D4, "promo-3", 1200, "โปสเตอร์โปรโมชัน พกแก้วมาเอง ลดทันที 5 บาท ที่หน้าร้านวาโนะ",
     "Promotion poster: bring your own cup and get 5 baht off instantly, at the WANO shopfront"),
]
PROMO_IMGS = ["promo1", "promo3", "promo2"]  # same order as the promos list
# promo cards are equal squares cropped to fill; this is the focal point (x y) so key text stays inside the crop
PROMO_POS = {"promo1": "50% 50%", "promo2": "50% 10%", "promo3": "50% 12%"}
# recommended cards are equal squares cropped to fill; focal point (x y) keeps the drink or dish inside the crop
REC_POS = {"americano": "50% 50%", "matcha": "50% 50%", "soda-pop": "50% 50%", "drinks": "50% 50%",
           "fresh-milk": "50% 50%", "butter-toast": "50% 60%", "pandan-toast": "50% 50%", "strawberry-pang-yen": "50% 72%"}
FIT = {"n04", "e03", "e10"}  # posters / banners: show whole image in the equal-size tile
# (id, TH title, EN title, [photo names])
ATMO_GROUPS = [
    # first photo of each group is shown large as its opening image; off-theme or seasonal photos go last
    ("day", "ช่วงกลางวัน 07.00–17.00 น.", "Daytime 07:00–17:00",
     ["d03", "d02", "d04", "d01", "d06", "d05", "d07", "d08", "d11", "d12", "d13", "d10"]),
    ("night", "ช่วงกลางคืน 17.00–24.00 น.", "Night 17:00–24:00",
     ["n04", "n01", "n11", "n07", "n12", "n13", "n02", "n10", "n09", "n05", "n03", "n08"]),
    ("events", "งานและกิจกรรม", "Events & activities",
     ["e01", "e04", "e05", "e03", "e02", "e06", "e07", "e08", "e09", "e10", "e11"]),
]
STORY = {
    "day": ("เริ่มจากสนามหญ้าและสวนหน้าร้าน ก่อนเดินเข้าไปนั่งในห้องกระจกที่ล้อมด้วยต้นไม้ แสงธรรมชาติ และเคาน์เตอร์บาร์ ภาพท้ายกลุ่มคือมุมประดับตามเทศกาล",
            "Start on the lawn and garden out front, then step into the glass-walled room framed by plants, daylight and the bar counter. The last photos show seasonal decorations."),
    "night": ("พอฟ้าเปลี่ยนสี ร้านก็เปลี่ยนเป็นช่วงนมสดและปังปิ้ง โคมกระดาษญี่ปุ่นสว่างขึ้นทั่วสวน ไล่จากป้ายและตัวร้านยามพลบค่ำ เข้าไปในสวนที่เปิดไฟ มาถึงโต๊ะริมทาง ทีมงานที่เคาน์เตอร์ และบรรยากาศในร้าน",
              "When the sky changes colour the café turns to fresh milk and toast time, with paper lanterns lighting the garden. From the sign and the shopfront at dusk, through the lantern garden and an outdoor table, to the team at the counter and the mood inside."),
    "events": ("วาโนะเป็นส่วนหนึ่งของงานหนาวนี้อำนาจเจริญ ตั้งแต่เวทีคอนเสิร์ตและผู้ชมเต็มลาน ศิลปินที่แวะมาถ่ายรูปกับทีมงานที่ป้าย WANO ไปจนถึงกิจกรรมอื่นๆ ที่จัดที่ร้าน",
               "WANO took part in the Nao Nee Amnat Charoen winter event, from the concert stage and packed crowd to artists posing with the team at the WANO sign, plus other events held at the café."),
}
REC_IMGS = [row[0] for _, rows in COPY["th"]["rec_groups"] for row in rows]  # photos on the "recommended" cards
THUMBS = {n for g in ATMO_GROUPS for n in g[3]} | set(PROMO_IMGS) | set(REC_IMGS)
MENU_THUMB = 160  # px; menu photos are square thumbnails shown at ~56px (2.5x for sharp screens)
HERO_ONLY = {"hero"}  # only used as the WebP cover, no full-size JPEG needed

_BY_ID = {p[0]: p for p in PHOTOS}


def photo(name):
    """Registry row for a photo id: (id, folder, file prefix, max px, alt TH, alt EN)."""
    return _BY_ID[name]


def alt(name, lang):
    return _BY_ID[name][4 if lang == "th" else 5]


def _webp(im, path, quality):
    im.save(path, "WEBP", quality=quality, method=6)


def prepare_images():
    """Resize every source photo into img/ and drop files the registry no longer lists. No EXIF is kept.

    Full-size JPEGs (img/<id>.jpg) are what the lightbox, JSON-LD and image search use; page thumbnails
    (img/t/<id>.webp), the hero and its 800px variant are WebP (about a third smaller).
    """
    out_dir = os.path.join(ROOT, "img")
    os.makedirs(os.path.join(out_dir, "t"), exist_ok=True)
    keep = {"og.jpg", "hero-800.webp"}
    for out, folder, prefix, maxpx, _, _ in PHOTOS:
        full = os.path.join(out_dir, out + ".jpg")
        matches = [m for m in glob.glob(os.path.join(folder, glob.escape(prefix) + "*")) if os.path.isfile(m)]
        if matches:
            im = ImageOps.exif_transpose(Image.open(matches[0])).convert("RGB")
            im.thumbnail((maxpx, maxpx))
        elif out in HERO_ONLY and os.path.exists(os.path.join(out_dir, out + ".webp")):
            im = None  # source gone (e.g. temp folder cleaned): keep the image already in img/
        elif not os.path.exists(full):
            raise SystemExit(f"missing source photo {prefix} in {folder}")
        else:
            im = Image.open(full).convert("RGB")  # source gone: rebuild derivatives from the kept JPEG
        if out in HERO_ONLY:
            if im is not None:
                _webp(im, os.path.join(out_dir, out + ".webp"), 80)
            keep.add(out + ".webp")
            continue
        if matches:
            im.save(full, "JPEG", quality=82, optimize=True)
        keep.add(out + ".jpg")
        if out in THUMBS:
            t = im.copy()
            t.thumbnail((900, 900) if out in PROMO_IMGS else (640, 640))
            _webp(t, os.path.join(out_dir, "t", out + ".webp"), 74)
            keep.add("t/" + out + ".webp")
    os.makedirs(os.path.join(out_dir, "m"), exist_ok=True)
    for tid in sorted(set(MENU_IMAGE_IDS.values()), key=str):
        dest = os.path.join(out_dir, "m", f"{tid}.webp")
        if tid in CUSTOM_SOURCES:
            path, box, *pad = CUSTOM_SOURCES[tid]
            src = [path] if os.path.isfile(path) else []
        else:
            box, pad, src = None, [], glob.glob(os.path.join(glob.escape(MENU_SRC), f"{tid}.*"))
        if src:
            im = ImageOps.exif_transpose(Image.open(src[0])).convert("RGB")
            if box:
                im = im.crop(box)
            if pad:  # centre on a square of the pad colour instead of cropping further
                side = max(im.size)
                square = Image.new("RGB", (side, side), pad[0])
                square.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
                im = square
            im = ImageOps.fit(im, (MENU_THUMB, MENU_THUMB))
            _webp(im, dest, 72)
        elif not os.path.exists(dest):
            raise SystemExit(f"missing menu photo for Odoo template {tid} in {MENU_SRC}")
        keep.add(f"m/{tid}.webp")
    for dirpath, _, files in os.walk(out_dir):
        for f in files:
            rel = os.path.relpath(os.path.join(dirpath, f), out_dir).replace(os.sep, "/")
            if rel not in keep:
                os.remove(os.path.join(dirpath, f))


def make_og():
    """Social-preview image (1200x630, JPEG because social crawlers need it) and a small WebP hero for phones."""
    im = Image.open(os.path.join(ROOT, "img", "n01.jpg")).convert("RGB")  # blue-hour exterior
    w, h = im.size
    ch = int(w / 1.905)
    top = max(0, min(h - ch, int(h * 0.42 - ch / 2)))
    im.crop((0, top, w, top + ch)).resize((1200, 630)).save(os.path.join(ROOT, "img", "og.jpg"), "JPEG", quality=82, optimize=True)
    c = Image.open(os.path.join(ROOT, "img", "hero.webp")).convert("RGB")
    c.thumbnail((800, 800))
    _webp(c, os.path.join(ROOT, "img", "hero-800.webp"), 78)


@functools.lru_cache(maxsize=None)
def size(path):
    """(width, height) of an image under the repo root, e.g. size("img/t/n01.jpg")."""
    with Image.open(os.path.join(ROOT, path)) as im:
        return im.size
