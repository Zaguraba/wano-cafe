"""Builds the WANO Cafe static site (Thai at /, English at /en/).

Run:  python build.py
All content lives in this file so Thai and English pages never drift apart.
Change SITE_URL when the site gets its own domain, then rebuild.
"""
import html
import json
import os

from PIL import Image, ImageOps

SITE_URL = "https://zaguraba.github.io/wano-cafe"  # no trailing slash
UPDATED = "2026-12-23"

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO_SRC_A = r"E:\wanocorp\รูปร้าน-facebook"
PHOTO_SRC_B = os.path.join(PHOTO_SRC_A, "เมนู")

# ---- facts (sources: shop's Facebook page + Google Maps listing) -------------
NAME_TH = "WANO Cafe วาโนะ คาเฟ่"
NAME_EN = "WANO Cafe"
PHONE_DISPLAY = "083 085 0563"
PHONE_E164 = "+66830850563"
LAT, LNG = 15.8601647, 104.6423797
MAPS_SHORT = "https://maps.app.goo.gl/Ng9FXAAqMJidj8VS6"
FACEBOOK = "https://www.facebook.com/wano.corp/"
DIRECTIONS = f"https://www.google.com/maps/dir/?api=1&destination={LAT},{LNG}"
MAP_EMBED = f"https://www.google.com/maps?q={LAT},{LNG}&z=17&output=embed"

# ---- photos -------------------------------------------------------------------
# (output name, source folder, file prefix, max px, alt TH, alt EN)
PHOTOS = [
    ("latte", PHOTO_SRC_A, "14", 1000, "ลาเต้ร้อนในถ้วยสีแดง", "Hot latte in a red cup"),
    ("drinks", PHOTO_SRC_A, "15", 1000, "เครื่องดื่มเย็นสามแก้วท็อปด้วยวิปครีมและบิสคอฟฟ์", "Three iced drinks topped with whipped cream and Biscoff"),
    ("bingsu", os.path.join(PHOTO_SRC_B), "A03", 1000, "บิงซูสตรอว์เบอร์รี่", "Strawberry bingsu"),
    ("desserts", os.path.join(PHOTO_SRC_B), "C07", 1000, "ชุดเค้กและขนมบนถาดไม้", "Tray of cakes and desserts"),
    ("matcha", os.path.join(PHOTO_SRC_B), "D06", 1000, "มัทฉะลาเต้เย็น", "Iced matcha latte"),
    ("toast", os.path.join(PHOTO_SRC_B), "B01", 1000, "ปังปิ้งสตรอว์เบอร์รี่วิปครีม", "Toasted bread with strawberries and whipped cream"),
    ("cake", os.path.join(PHOTO_SRC_B), "C01", 1000, "เค้กสตรอว์เบอร์รี่โบว์ชมพู", "Strawberry cake with a pink bow"),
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
THUMBS = {n for g in ATMO_GROUPS for n in g[3]} | {"promo1", "promo2", "promo3"}

# ---- menu (menu items from the shop POS) ----------------------------------
# section: (id, TH title, EN title, [(TH name, EN name), ...])
DAY = [
    ("coffee", "กาแฟ", "Coffee", [
        ("เอสเพรสโซ", "Espresso"), ("อเมริกาโน", "Americano"), ("ลาเต้", "Latte"),
        ("คาปูชิโน", "Cappuccino"), ("ลาเต้มะลิ", "Jasmine Latte"), ("มอคค่า", "Mocha"),
        ("กาแฟน้ำผึ้ง", "Black Honey"), ("กาแฟเลม่อนน้ำผึ้ง", "Black Honey Lemon"),
        ("คาราเมลแมคคิอาโต", "Caramel Macchiato"), ("โคลด์บริว", "Cold Brew"),
        ("โคลด์บริวผลไม้", "Cold Brew Fruit"), ("อเมริกาโนผลไม้", "Fruit Americano"),
    ]),
    ("matcha", "มัทฉะ", "Matcha", [
        ("มัทฉะเพียว", "Pure Matcha"), ("มัทฉะลาเต้", "Matcha Latte"),
        ("มัทฉะสตรอว์เบอร์รี", "Strawberry Matcha Latte"), ("มัทฉะมะพร้าว", "Coconut Matcha"),
        ("มัทฉะนูเทลล่า", "Matcha Nutella"),
    ]),
    ("non-coffee", "นอนคอฟฟี่", "Non-coffee", [
        ("ชาไทย", "Thai Tea"), ("ชาเขียว", "Green Tea"), ("ชาไทยนูเทลล่า", "Nutella Thai Tea"),
        ("นมสด", "Milky Milk"), ("โกโก้", "Cocoa"), ("โกโก้มินท์", "Mint Cocoa"),
        ("โกโก้สตรอว์เบอร์รี", "Strawberry Cocoa"),
    ]),
    ("tea", "ชา", "Tea", [
        ("ชาเอิร์ลเกรย์", "Earl Grey Tea"), ("ชาเขียวจัสมิน (มะลิ)", "Jasmine Green Tea"),
        ("ชาเขียวเลมอน", "Lemon Green Tea"), ("ชาไทยเลมอน", "Lemon Thai Tea"),
        ("ชาพีช", "Peach Tea"), ("ชาพีช & เสาวรส", "Peach & Passion Fruit Tea"),
        ("ชาไวลด์ เบอร์รี", "Wild Berry Tea"),
    ]),
    ("soda", "โซดา", "Soda", [
        ("น้ำผึ้งเลมอนโซดา", "Honey Lemon Soda"), ("พีชเลมอนโซดา", "Peach Lemon Soda"),
        ("สตรอว์เบอร์รีเลมอนโซดา", "Strawberry Lemon Soda"),
    ]),
    ("biscoff", "ซีรีส์บิสคอฟฟ์", "Biscoff series", [
        ("ชาไทยบิสคอฟฟ์", "Thai Tea Biscoff"), ("ชาเขียวบิสคอฟฟ์", "Green Tea Biscoff"),
        ("โกโก้บิสคอฟฟ์", "Cocoa Biscoff"), ("กาแฟบิสคอฟฟ์", "Coffee Biscoff"),
    ]),
    ("bakery", "เบเกอรีและขนม", "Bakery & sweets", [
        ("ครัวซองต์เนยฝรั่งเศส", "French Butter Croissant"), ("ครัวซองต์อัลมอนด์", "French Almond Croissant"),
        ("ครัวซองต์แฮมชีส", "Ham Cheese Croissant"), ("มัฟฟินดาร์กช็อกโกแลต", "Dark Chocolate Muffin"),
        ("เค้กชิฟฟอนบลูเบอร์รี", "Blueberry Chiffon Cake"), ("เค้กองุ่นไชน์มัสแคท", "Shine Muscat Grape Cake"),
        ("แซนด์วิช", "Sandwich"), ("พายกะหรี่ไก่", "Chicken Curry Pie"),
    ]),
]
NIGHT = [
    ("milk", "นมสด", "Fresh milk", [
        ("นมสด", "Fresh Milk"), ("ชาไทยนมสด", "Thai Tea with Fresh Milk"),
        ("ชาเขียวนมสด", "Green Tea with Fresh Milk"), ("โกโก้นมสด", "Cocoa with Fresh Milk"),
        ("นมสดชมพู", "Pink Fresh Milk"), ("น้ำผึ้งนมสด", "Honey Fresh Milk"),
    ]),
    ("pang-ping", "ปังปิ้งรอยัล", "Royal toasted bread", [
        ("เนยนมน้ำตาล", "Butter, milk & sugar"), ("คลุกฝุ่น", "Khluk Fun (dusted)"),
        ("นูเทลล่า", "Nutella"), ("สังขยาไข่", "Egg custard (sangkhaya)"),
        ("สังขยาใบเตย", "Pandan custard (sangkhaya)"), ("แยมสตรอว์เบอร์รี่", "Strawberry jam"),
        ("นูเทลล่า + กล้วย", "Nutella + banana"), ("นูเทลล่า + สตรอว์เบอร์รี่", "Nutella + strawberry"),
        ("วิป + กล้วย", "Whipped cream + banana"), ("วิป + มาร์ชแมลโลว์", "Whipped cream + marshmallow"),
        ("วิป + สตรอว์เบอร์รี่", "Whipped cream + strawberry"), ("วิป + โอริโอ้", "Whipped cream + Oreo"),
    ]),
    ("pang-nueng", "ปังนึ่งรอยัล", "Royal steamed bread", [
        ("นมข้นสูตรวาโนะ", "WANO-recipe condensed milk"), ("สังขยาไข่", "Egg custard (sangkhaya)"),
        ("สังขยาใบเตย", "Pandan custard (sangkhaya)"),
    ]),
    ("pang-yen", "ปังเย็นรอยัล", "Royal chilled bread", [
        ("คลุกฝุ่น", "Khluk Fun (dusted)"), ("นมสด", "Fresh milk"), ("สตรอว์เบอร์รี่", "Strawberry"),
    ]),
]

ALL_ITEMS = [it for grp in (DAY, NIGHT) for s in grp for it in s[3]]  # the site shows no prices

# ---- page copy ----------------------------------------------------------------
L = {
    "th": {
        "lang": "th", "locale": "th_TH", "name": NAME_TH,
        "title": "WANO Cafe วาโนะ คาเฟ่ | คาเฟ่ กาแฟ มัทฉะ ปังปิ้ง นมสด อำนาจเจริญ เปิดทุกวัน 07.00–24.00",
        "desc": "WANO Cafe วาโนะ คาเฟ่ คาเฟ่สไตล์ญี่ปุ่นในอำเภอเมืองอำนาจเจริญ ข้างโมโม่ ซุปเปอร์สโตร์ ถนนบายพาส เปิดทุกวัน 07.00–24.00 น. กาแฟ มัทฉะ เค้ก เบเกอรี นมสด ปังปิ้ง ปังนึ่ง มีที่จอดรถ โทร " + PHONE_DISPLAY,
        "tagline": "คาเฟ่สไตล์ญี่ปุ่น อำเภอเมืองอำนาจเจริญ",
        "address": "บริเวณด้านใน โมโม่ ยา&ซุปเปอร์สโตร์ (บายพาส) ข้างโมโม่ ซุปเปอร์สโตร์&ยา บายพาส ต.บุ่ง อ.เมืองอำนาจเจริญ จ.อำนาจเจริญ 37000",
        "h_info": "ข้อมูลร้าน", "l_address": "ที่อยู่", "l_hours": "เวลาเปิด", "l_phone": "โทร", "l_parking": "ที่จอดรถ",
        "hours_val": "เปิดทุกวัน 07.00–24.00 น.", "parking_val": "มีที่จอดรถจำนวนมาก จอดฟรี",
        "btn_dir": "นำทางด้วย Google Maps", "btn_call": "โทร " + PHONE_DISPLAY,
        "h_about": "เกี่ยวกับร้าน",
        "about": [
            "วาโนะ (WANO) คาเฟ่สไตล์ญี่ปุ่น ใส่ใจทุกรายละเอียดตั้งแต่วัตถุดิบจนถึงบรรยากาศ ตั้งอยู่ข้างโมโม่ ซุปเปอร์สโตร์ ถนนบายพาส อำเภอเมืองอำนาจเจริญ",
            "ช่วงกลางวัน (07.00–17.00 น.): กาแฟนอกคัดสรร เบลนด์สูตรเฉพาะของร้าน ให้รสชาติเป็นเอกลักษณ์ มัทฉะเกรดพิธีการ (Ceremonial Grade) เค้กและเบเกอรี",
            "ช่วงกลางคืน (17.00–24.00 น.): นมสด ปังปิ้ง ปังนึ่ง และเครื่องดื่มหลากหลาย ในบรรยากาศอบอุ่นหรูหรา",
        ],
        "h_atmo": "บรรยากาศร้านทุกช่วงเวลา", "to_top": "กลับขึ้นบนสุด", "lb_close": "ปิด", "lb_prev": "รูปก่อนหน้า", "lb_next": "รูปถัดไป", "skip": "ข้ามไปยังเนื้อหา",
        "h_amen": "สิ่งอำนวยความสะดวก",
        "amen": [
            "Wi-Fi", "ปลั๊กไฟ", "เครื่องปรับอากาศ", "นั่งทำงานได้", "นั่งได้ทั้งโซนในและนอกร้าน", "ที่จอดรถฟรี",
            "ห้องน้ำ", "เหมาะกับเด็ก", "พาสัตว์เลี้ยงเข้าได้ (โซนด้านนอก)", "ห้องประชุม แนะนำไม่เกิน 15 คน",
            "ชำระด้วยเงินสดหรือ QR", "ทานที่ร้านและสั่งกลับบ้าน",
        ],
        "h_rec": "เมนูแนะนำ", "rec_note": "จัดอันดับจากยอดขายจริงของร้านในช่วง 90 วันที่ผ่านมา",
        "rec": [
            ("americano", "อเมริกาโน", "เมนูขายดีที่สุดของร้าน ใช้กาแฟนอกคัดสรร เบลนด์สูตรเฉพาะของร้าน"),
            ("matcha", "มัทฉะลาเต้", "ใช้มัทฉะเกรดพิธีการ (Ceremonial Grade) มีหลายรสชาติ เช่น มัทฉะสตรอว์เบอร์รี มัทฉะนูเทลล่า"),
            ("latte", "ลาเต้ คาปูชิโน เอสเพรสโซ", "กาแฟยอดนิยมรองจากอเมริกาโน ทั้งร้อนและเย็น"),
            ("drinks", "เมนูโซดาป๊อป และบิสคอฟ", "เมนูนอนคอฟฟี่ที่ขายดีไม่แพ้กาแฟ มีแบบท็อปบิสคอฟฟ์ให้เลือก"),
            ("toast", "นมสด และปังปิ้งรอยัล", "เมนูช่วงกลางคืน 17.00–24.00 น. มีทั้งปังปิ้งและปังนึ่ง"),
        ],
        "h_promo": "โปรโมชัน",
        "promos": [
            "ซื้อครบ 5 แก้ว ฟรี 1 แก้ว",
            "นำแก้วมาเองลด 5 บาท",
            "โปรอเมริกาโน + แซนด์วิช 129 บาท",
        ],
        "promo_sub": ["ไม่ต้องซื้อพร้อมกัน สะสมได้ทุกวัน · เฉพาะวันจันทร์–ศุกร์", "พกแก้วมาเอง ลดทันที", "ราคาปกติ 139 บาท · มาตรฐาน อย. · ผลิตจากอำนาจเจริญ"],
        "promo_note": "โปรโมชันอาจเปลี่ยนแปลง สอบถามรายละเอียดที่ร้านหรือติดตามที่เพจ Facebook",
        "h_news": "ข่าวและกิจกรรม",
        "news": "ช่วงนี้มีงานคอนเสิร์ต “หนาวนี้อำนาจเจริญ” ติดตามข่าวสารและกิจกรรมของร้านได้ที่เพจ Facebook WANO Cafe วาโนะ คาเฟ่",
        "h_reviews": "รีวิวจากลูกค้า",
        "reviews": "คะแนน 5.0 ดาว จากรีวิว 59 รายการบน Google Maps (ข้อมูล ณ 23 ธ.ค. 2569)",
        "reviews_link": "ดูรีวิวบน Google Maps",
        "updated": "อัปเดตข้อมูลล่าสุด: 23 ธ.ค. 2569",
        "h_menu": "เมนู", "menu_note": "รายการอาจเปลี่ยนแปลงตามฤดูกาลและวัตถุดิบ สอบถามราคาได้ที่ร้านหรือโทร " + PHONE_DISPLAY,
        "menu_day": "เมนูช่วงกลางวัน 07.00–17.00 น.", "menu_night": "เมนูช่วงกลางคืน 17.00–24.00 น.",
        "h_faq": "คำถามที่พบบ่อย", "h_map": "แผนที่และการเดินทาง",
        "map_title": "แผนที่ร้านวาโนะ คาเฟ่", "other_lang": "English", "other_href": "en/",
        "route_h": "เดินทางจากหอนาฬิกากลางเมือง (2.4 กม.)",
        "route_steps": [
            "จากสี่แยกหอนาฬิกา ไปตามถนนอรุณประเสริฐ ทางไปปทุมราชวงศา ตรงไป 1.2 กม.",
            "ถึงสี่แยกบายพาส เลี้ยวขวา ตรงไปอีก 1.1 กม.",
            "ร้านอยู่ซ้ายมือ ข้างโมโม่ ซุปเปอร์สโตร์ เปิดทุกวัน 07.00–24.00 น.",
        ],        "follow": "ติดตามเรา", "menu_label": "เมนู", "nav_atmo": "บรรยากาศ", "nav_label": "เมนูนำทาง",
        "faq": [
            ("ร้านอยู่ตรงไหน",
             "ร้านอยู่ข้างโมโม่ ซุปเปอร์สโตร์&ยา ถนนบายพาส ในบริเวณด้านในของโมโม่ ต.บุ่ง อ.เมืองอำนาจเจริญ จ.อำนาจเจริญ 37000 ห่างจากหอนาฬิกากลางเมือง 2.4 กม. จากสี่แยกหอนาฬิกาไปตามถนนอรุณประเสริฐ 1.2 กม. เลี้ยวขวาที่สี่แยกบายพาส ตรงไปอีก 1.1 กม. ร้านอยู่ซ้ายมือ หรือกดปุ่ม \"นำทางด้วย Google Maps\" ด้านบน"),
            ("มีที่จอดรถไหม",
             "มีครับ/ค่ะ ที่จอดรถมีจำนวนมากและจอดฟรี ทั้งในลานจอดและริมถนน"),
            ("ร้านเปิดกี่โมง",
             "เปิดทุกวัน ตั้งแต่ 07.00 ถึง 24.00 น."),
            ("ช่วงกลางวันกับกลางคืนมีเมนูต่างกันอย่างไร",
             "ช่วงกลางวัน 07.00–17.00 น. เป็นกาแฟ มัทฉะ เค้ก และเบเกอรี ช่วงกลางคืน 17.00–24.00 น. เป็นนมสด ปังปิ้ง ปังนึ่ง และเครื่องดื่มหลากหลาย"),
            ("ที่ร้านมีมัทฉะไหม",
             "มี ใช้มัทฉะเกรดพิธีการ มีทั้งมัทฉะเพียว มัทฉะลาเต้ มัทฉะสตรอว์เบอร์รี มัทฉะมะพร้าว และมัทฉะนูเทลล่า"),
            ("นั่งทานที่ร้านหรือสั่งกลับบ้านได้ไหม",
             "ได้ทั้งสองแบบ ทานที่ร้านหรือสั่งกลับบ้าน"),
            ("พาเด็กมาได้ไหม",
             "ได้ ร้านเหมาะสำหรับเด็ก และมีห้องน้ำให้บริการ"),
            ("ที่ร้านมี Wi-Fi และปลั๊กไฟไหม",
             "มี ทั้ง Wi-Fi และปลั๊กไฟ"),
            ("นั่งทำงานหรืออ่านหนังสือที่ร้านได้ไหม",
             "ได้ ร้านมี Wi-Fi ปลั๊กไฟ และเครื่องปรับอากาศ นั่งได้ทั้งโซนในและนอกร้าน"),
            ("ร้านมีโซนนั่งแบบไหนบ้าง",
             "นั่งได้ทั้งโซนในร้านและโซนด้านนอก"),
            ("รับชำระเงินแบบไหน",
             "รับเงินสดและสแกน QR"),
            ("มีโปรโมชันอะไรบ้าง",
             "ซื้อครบ 5 แก้ว ฟรี 1 แก้ว (ไม่ต้องซื้อพร้อมกัน สะสมได้ทุกวัน เฉพาะวันจันทร์–ศุกร์), นำแก้วมาเองลด 5 บาท และโปรอเมริกาโน + แซนด์วิช 129 บาท (ปกติ 139 บาท) โปรโมชันอาจเปลี่ยนแปลง สอบถามที่ร้านหรือติดตามที่เพจ Facebook"),
            ("มีห้องประชุมไหม",
             "มี แนะนำไม่เกิน 15 คน สอบถามรายละเอียดได้ที่โทร " + PHONE_DISPLAY),
            ("พาสัตว์เลี้ยงเข้าร้านได้ไหม",
             "ได้ แต่ขอให้อยู่ในโซนด้านนอก"),
            ("มีบริการส่งถึงบ้านไหม",
             "ตอนนี้ยังไม่มีบริการส่ง สั่งกลับบ้านได้ที่ร้าน"),
            ("ติดต่อร้านได้อย่างไร",
             "โทร " + PHONE_DISPLAY + " หรือส่งข้อความผ่านเพจ Facebook WANO Cafe วาโนะ คาเฟ่"),
        ],
        "footer": "© 2026 WANO Cafe วาโนะ คาเฟ่ · บริษัท วาโนะ จำกัด",
        "img_alt_idx": 4,
    },
    "en": {
        "lang": "en", "locale": "en_US", "name": NAME_EN,
        "title": "WANO Cafe | Japanese-style café in Amnat Charoen – coffee, matcha, toast & fresh milk | Open daily 7:00–24:00",
        "desc": "WANO Cafe is a Japanese-style café in Mueang Amnat Charoen, Thailand, beside Momo Superstore on the bypass road. Open daily 07:00–24:00. Coffee, ceremonial-grade matcha, cakes and bakery by day; fresh milk, toasted and steamed bread by night. Free parking. Tel " + PHONE_DISPLAY,
        "tagline": "Japanese-style café in Mueang Amnat Charoen, Thailand",
        "address": "Inside the Momo Yaa & Superstore (Bypass) area, beside Momo Superstore & Yaa Bypass, Tambon Bung, Mueang Amnat Charoen, Amnat Charoen 37000, Thailand",
        "h_info": "Shop info", "l_address": "Address", "l_hours": "Hours", "l_phone": "Phone", "l_parking": "Parking",
        "hours_val": "Open daily 07:00–24:00", "parking_val": "Plenty of free parking",
        "btn_dir": "Get directions on Google Maps", "btn_call": "Call " + PHONE_DISPLAY,
        "h_about": "About us",
        "about": [
            "WANO is a Japanese-style café that cares about every detail, from the ingredients to the atmosphere. We are in Mueang Amnat Charoen, Thailand, beside Momo Superstore on the bypass road.",
            "Daytime (07:00–17:00): selected imported coffee in the shop's own signature blend for a distinctive flavour, ceremonial-grade matcha, cakes and bakery.",
            "Night (17:00–24:00): fresh milk drinks, Royal toasted bread, Royal steamed bread and a wide range of beverages in a warm, elegant atmosphere.",
        ],
        "h_atmo": "The café at every time of day", "to_top": "Back to top", "lb_close": "Close", "lb_prev": "Previous photo", "lb_next": "Next photo", "skip": "Skip to content",
        "h_amen": "Facilities & services",
        "amen": [
            "Wi-Fi", "Power outlets", "Air-conditioned", "Good for working", "Indoor and outdoor seating", "Free parking",
            "Restrooms", "Child-friendly", "Pets welcome (outdoor area only)", "Meeting room, recommended up to 15 people",
            "Pay by cash or QR code", "Dine-in and takeaway",
        ],
        "h_rec": "Recommended", "rec_note": "Ranked by the shop's real sales over the last 90 days",
        "rec": [
            ("americano", "Americano", "Our best seller. Selected imported coffee in the shop's own blend."),
            ("matcha", "Matcha Latte", "Made with ceremonial-grade matcha, in several flavours such as strawberry matcha and matcha Nutella."),
            ("latte", "Latte, Cappuccino, Espresso", "Our most popular coffees after the Americano, hot or iced."),
            ("drinks", "Pop soda and Biscoff menu", "Non-coffee favourites that sell as well as coffee, also with a Biscoff topping."),
            ("toast", "Fresh milk & Royal toasted bread", "Night menu, 17:00–24:00, with toasted and steamed bread."),
        ],
        "h_promo": "Promotions",
        "promos": [
            "Buy 5 drinks, get 1 free",
            "Bring your own cup and get 5 baht off",
            "Americano + sandwich set for 129 baht",
        ],
        "promo_sub": ["No need to buy together, collect on any day \u00b7 Monday to Friday only", "Bring your own cup, instant discount", "Normally 139 baht \u00b7 FDA-standard \u00b7 made in Amnat Charoen"],
        "promo_note": "Promotions may change. Ask at the shop or check our Facebook page.",
        "h_news": "News & events",
        "news": "The \"Nao Nee Amnat Charoen\" (This Winter in Amnat Charoen) concert event is on at the moment. Follow the shop's news and activities on our Facebook page, WANO Cafe วาโนะ คาเฟ่.",
        "h_reviews": "Customer reviews",
        "reviews": "Rated 5.0 stars from 59 reviews on Google Maps (as of 23 Dec 2026)",
        "reviews_link": "See reviews on Google Maps",
        "updated": "Information last updated: 23 Dec 2026",
        "h_menu": "Menu", "menu_note": "Items may change with the season and ingredients. For prices, ask at the shop or call " + PHONE_DISPLAY + ".",
        "menu_day": "Daytime menu 07:00–17:00", "menu_night": "Night menu 17:00–24:00",
        "h_faq": "Frequently asked questions", "h_map": "Map & directions",
        "map_title": "Map of WANO Cafe", "other_lang": "ภาษาไทย", "other_href": "../",
        "route_h": "Directions from the central clock tower (2.4 km)",
        "route_steps": [
            "From the clock tower intersection, follow Arunprasert Road toward Pathum Ratchawongsa, straight ahead for 1.2 km.",
            "At the bypass junction, turn right and continue 1.1 km.",
            "The shop is on the left, beside Momo Superstore. Open daily 07:00–24:00.",
        ],        "follow": "Follow us", "menu_label": "Menu", "nav_atmo": "Atmosphere", "nav_label": "Navigation",
        "faq": [
            ("Where is WANO Cafe?",
             "WANO Cafe is beside Momo Superstore & Yaa on the bypass road, inside the Momo area, Tambon Bung, Mueang Amnat Charoen, Amnat Charoen 37000, Thailand. It is 2.4 km from the central clock tower: follow Arunprasert Road for 1.2 km, turn right at the bypass junction and continue 1.1 km; the shop is on the left. Or use the \"Get directions on Google Maps\" button above."),
            ("Is there parking?",
             "Yes. There is plenty of free parking, both in the parking area and along the road."),
            ("What are your opening hours?",
             "We are open every day from 07:00 to 24:00."),
            ("What is the difference between the day and night menu?",
             "From 07:00 to 17:00 we serve coffee, matcha, cakes and bakery. From 17:00 to 24:00 we serve fresh milk drinks, Royal toasted bread, steamed bread and a wide range of beverages."),
            ("Do you serve matcha?",
             "Yes, we use ceremonial-grade matcha: Pure Matcha, Matcha Latte, Strawberry Matcha Latte, Coconut Matcha and Matcha Nutella."),
            ("Can I dine in or order takeaway?",
             "Both are available."),
            ("Is the café suitable for children?",
             "Yes, it is child-friendly and restrooms are available."),
            ("Is there Wi-Fi and are there power outlets?",
             "Yes, we have both Wi-Fi and power outlets."),
            ("Can I work or study at the café?",
             "Yes. The café has Wi-Fi, power outlets and air conditioning, with seating indoors and outdoors."),
            ("What seating areas are there?",
             "You can sit indoors or in the outdoor area."),
            ("How can I pay?",
             "We accept cash and QR code payment."),
            ("Do you have any promotions?",
             "Buy 5 drinks, get 1 free (no need to buy together, collect on any day, Monday to Friday only); bring your own cup for 5 baht off; and an Americano + sandwich set for 129 baht (normally 139 baht). Promotions may change, so ask at the shop or check our Facebook page."),
            ("Is there a meeting room?",
             "Yes, recommended for up to 15 people. For details call " + PHONE_DISPLAY + "."),
            ("Are pets allowed?",
             "Yes, but please keep them in the outdoor area."),
            ("Do you offer delivery?",
             "Not at the moment. Takeaway is available at the shop."),
            ("How can I contact the shop?",
             "Call " + PHONE_DISPLAY + " or send a message on our Facebook page, WANO Cafe วาโนะ คาเฟ่."),
        ],
        "footer": "© 2026 WANO Cafe · Wano Co., Ltd.",
    },
}


def esc(s):
    return html.escape(str(s), quote=True)


def prepare_images():
    out_dir = os.path.join(HERE, "img")
    os.makedirs(os.path.join(out_dir, "t"), exist_ok=True)
    import glob
    for out, folder, prefix, maxpx, _, _ in PHOTOS:
        matches = glob.glob(os.path.join(folder, glob.escape(prefix) + "*"))
        matches = [m for m in matches if os.path.isfile(m)]
        if not matches:
            if os.path.exists(os.path.join(out_dir, out + ".jpg")):
                continue  # source gone (e.g. temp folder cleaned), keep the image already in img/
            raise SystemExit(f"missing source photo {prefix} in {folder}")
        im = ImageOps.exif_transpose(Image.open(matches[0])).convert("RGB")
        im.thumbnail((maxpx, maxpx))
        im.save(os.path.join(out_dir, out + ".jpg"), "JPEG", quality=82, optimize=True)  # no EXIF kept
        if out in THUMBS:
            t = im.copy(); t.thumbnail((640, 640))
            t.save(os.path.join(out_dir, "t", out + ".jpg"), "JPEG", quality=78, optimize=True)


def photo(name):
    return next(p for p in PHOTOS if p[0] == name)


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
    label_day = L[lang]["menu_day"]
    label_night = L[lang]["menu_night"]
    return {
        "@type": "Menu", "name": L[lang]["h_menu"], "inLanguage": lang,
        "hasMenuSection": [
            {"@type": "MenuSection", "name": label_day, "hasMenuSection": [section(s) for s in DAY]},
            {"@type": "MenuSection", "name": label_night, "hasMenuSection": [section(s) for s in NIGHT]},
        ],
    }


def page_url(lang):
    return SITE_URL + "/" if lang == "th" else SITE_URL + "/en/"


def jsonld(lang):
    t = L[lang]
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


# decorative glider drawn from the WANO logo idea (rayed membrane, round centre, curled tail)
MASCOT = ('<div class="mascot" aria-hidden="true"><svg viewBox="0 0 84 46" fill="none" stroke="#cfb283" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M9 23 L28 3 L62 9 L62 37 L28 43 Z" fill="#cfb2830f"/>'
          '<path d="M36 23 L28 3 M36 23 L62 9 M36 23 L62 37 M36 23 L28 43 M36 23 L62 23" opacity=".55"/>'
          '<circle cx="36" cy="23" r="4.2" fill="#cfb28340"/>'
          '<path d="M9 23 L5 17 L10 18 M9 23 L5 29 L10 28"/><circle cx="7" cy="23" r="1.1" fill="#cfb283"/>'
          '<path d="M62 23 C72 23 78 17 74 11 C70 6 63 10 67 15"/></svg></div>')

SITE_JS = """(function(){
var d=document,de=d.documentElement,reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var bar=d.querySelector('.progress'),m=d.querySelector('.mascot'),tt=d.querySelector('.totop');
function frame(){var h=de.scrollHeight-innerHeight,p=h>0?Math.min(1,Math.max(0,scrollY/h)):0;
if(bar)bar.style.transform='scaleX('+p+')';
if(tt)tt.classList.toggle('show',scrollY>innerHeight*1.2);
if(m&&!reduce){var w=innerWidth,y=70+p*(innerHeight-190),x=Math.sin(p*Math.PI*7)*(w<760?10:34),r=Math.cos(p*Math.PI*7)*9-6;
m.style.transform='translate3d('+(-x)+'px,'+y+'px,0) rotate('+r+'deg)';}
tick=false;}
var tick=false;function onScroll(){if(!tick){tick=true;requestAnimationFrame(frame);}}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);frame();
var sel='section:not(.hero) h2,.eyebrow,.split-b,.facts,.chips li,.rec,.promos li,.menu-part,.menu-card,.story,.grid figure,details,.route,iframe';
var els=[].slice.call(d.querySelectorAll(sel));
if('IntersectionObserver' in window&&!reduce){
els.forEach(function(e){e.classList.add('rv');var sib=e.parentNode?[].indexOf.call(e.parentNode.children,e):0;e.style.setProperty('--rd',((sib%4)*0.09)+'s');});
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:0.05});
els.forEach(function(e){io.observe(e);});}
var links=[].slice.call(d.querySelectorAll('.top nav a'));
if('IntersectionObserver' in window){var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a;});
var so=new IntersectionObserver(function(es){es.forEach(function(x){var a=map[x.target.id];if(a&&x.isIntersecting){links.forEach(function(l){l.classList.remove('on');});a.classList.add('on');}});},{rootMargin:'-45% 0px -50% 0px'});
Object.keys(map).forEach(function(id){var t=d.getElementById(id);if(t)so.observe(t);});}
})();
"""


LIGHTBOX = """(function(){
var links=[].slice.call(document.querySelectorAll('a.lb'));
if(!links.length||typeof HTMLDialogElement==='undefined')return;
var d=document.createElement('dialog');d.className='lbx';
d.innerHTML='<button type="button" class="lbx-x" aria-label="__CLOSE__">&times;</button><button type="button" class="lbx-p" aria-label="__PREV__">&#8249;</button><button type="button" class="lbx-n" aria-label="__NEXT__">&#8250;</button><figure><img alt=""><figcaption></figcaption></figure>';
document.body.appendChild(d);
var img=d.querySelector('img'),cap=d.querySelector('figcaption'),group=[],cur=0;
function show(i){cur=(i+group.length)%group.length;var a=group[cur];img.src=a.href;img.alt=a.getAttribute('data-cap')||'';cap.textContent=img.alt;}
links.forEach(function(a){a.addEventListener('click',function(e){
e.preventDefault();var g=a.getAttribute('data-g');
group=links.filter(function(x){return x.getAttribute('data-g')===g;});
show(group.indexOf(a));d.showModal();});});
d.querySelector('.lbx-x').onclick=function(){d.close();};
d.querySelector('.lbx-p').onclick=function(){show(cur-1);};
d.querySelector('.lbx-n').onclick=function(){show(cur+1);};
d.addEventListener('click',function(e){if(e.target===d)d.close();});
d.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')show(cur-1);else if(e.key==='ArrowRight')show(cur+1);});
d.addEventListener('close',function(){img.removeAttribute('src');});
})();
"""


def render(lang):
    t = L[lang]
    LIGHTBOX_JS = LIGHTBOX.replace("__CLOSE__", t["lb_close"]).replace("__PREV__", t["lb_prev"]).replace("__NEXT__", t["lb_next"])
    root = "" if lang == "th" else "../"
    other = "en" if lang == "th" else "th"
    hero_alt = photo("hero")[4 if lang == "th" else 5]

    def menu_block(title, sections):
        out = [f'<h3 class="menu-part">{esc(title)}</h3>', '<div class="menu-grid">']
        for sid, th, en, items in sections:
            out.append(f'<section class="menu-card" id="m-{esc(sid)}"><h4><span>{esc(th if lang == "th" else en)}</span><span class="cnt">{len(items)}</span></h4><ul>')
            for it in items:
                primary = it[0] if lang == "th" else it[1]
                secondary = it[1] if lang == "th" else it[0]
                sec = f'<small>{esc(secondary)}</small>' if sid not in ("pang-ping", "pang-nueng", "pang-yen", "milk") else ""
                out.append(f'<li><span class="n">{esc(primary)}</span>{sec}</li>')
            out.append('</ul></section>')
        out.append('</div>')
        return "\n".join(out)

    def fig(n, caption, group):
        w, h = Image.open(os.path.join(HERE, "img", "t", n + ".jpg")).size
        alt = esc(photo(n)[4 if lang == "th" else 5])
        cap = f"<figcaption>{alt}</figcaption>" if caption else ""
        cls = ' class="fit"' if n in FIT else ""
        return (f'<figure><a class="lb" data-g="{group}" data-cap="{alt}" href="{root}img/{n}.jpg">'
                f'<img src="{root}img/t/{n}.jpg" alt="{alt}" width="{w}" height="{h}"{cls} loading="lazy"></a>{cap}</figure>')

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
    rec = "\n".join(
        f'<article class="rec"><div class="rec-img" style="--bg:url({root}img/{img}.jpg)"><img src="{root}img/{img}.jpg" alt="{esc(photo(img)[4 if lang == "th" else 5])}" width="{Image.open(os.path.join(HERE, "img", img + ".jpg")).size[0]}" height="{Image.open(os.path.join(HERE, "img", img + ".jpg")).size[1]}" loading="lazy"></div>'
        f'<h3>{esc(title)}</h3><p>{esc(desc)}</p></article>'
        for img, title, desc in t["rec"]
    )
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
    def promo_li(p, sub, img):
        w, h = Image.open(os.path.join(HERE, "img", "t", img + ".jpg")).size
        alt = esc(photo(img)[4 if lang == "th" else 5])
        return (f'<li><a class="lb promo-img" data-g="promo" data-cap="{alt}" href="{root}img/{img}.jpg" style="--bg:url({root}img/t/{img}.jpg)">'
                f'<img src="{root}img/t/{img}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></a>'
                f'<div class="promo-t"><strong>{esc(p)}</strong><span>{esc(sub)}</span></div></li>')
    promos = "".join(promo_li(p, sub, img) for p, sub, img in zip(t["promos"], t["promo_sub"], PROMO_IMGS))
    ld = json.dumps(jsonld(lang), ensure_ascii=False, indent=1)

    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<link rel="canonical" href="{page_url(lang)}">
<link rel="alternate" hreflang="th" href="{page_url('th')}">
<link rel="alternate" hreflang="en" href="{page_url('en')}">
<link rel="alternate" hreflang="x-default" href="{page_url('th')}">
<meta property="og:type" content="restaurant">
<meta property="og:site_name" content="{esc(NAME_EN)}">
<meta property="og:title" content="{esc(t['title'])}">
<meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:url" content="{page_url(lang)}">
<meta property="og:image" content="{SITE_URL}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(photo('n01')[4 if lang == 'th' else 5])}">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0c0c0e">
<meta name="color-scheme" content="dark">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="author" content="{esc(NAME_EN)}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" href="{SITE_URL}/llms.txt" title="llms.txt">
<meta name="twitter:title" content="{esc(t['title'])}">
<meta name="twitter:description" content="{esc(t['desc'])}">
<meta name="twitter:image" content="{SITE_URL}/img/og.jpg">
<link rel="preload" href="{root}fonts/CormorantGaramond-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}fonts/NotoSerifThai-normal-300_700-thai.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add("js")</script>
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
  <div class="petals" aria-hidden="true">{petals}</div>
  <figure class="hero-frame">
    <img src="{root}img/hero.jpg" srcset="{root}img/hero-800.jpg 800w, {root}img/hero.jpg 1800w" sizes="(min-width:1200px) 1160px, 100vw" width="1800" height="900" alt="{esc(hero_alt)}" fetchpriority="high">
  </figure>
  <span class="vert" lang="ja" aria-hidden="true">ここの時間</span>
  <div class="hero-text">
    <p class="motto">To Work <i>·</i> To Wine <i>·</i> To Wano</p>
    <h1><span class="wm">WANO</span> <span class="wm-sub">Cafe วาโนะ คาเฟ่</span></h1>
    <p class="hero-tag">{esc(t['tagline'])}</p>
    <p class="hero-hours"><span>{esc(t['hours_val'])}</span><span class="mono" aria-label="coordinates">N {LAT:.4f}° · E {LNG:.4f}°</span></p>
    <p class="cta"><a class="btn" href="{DIRECTIONS}">{esc(t['btn_dir'])}</a> <a class="btn alt" href="tel:{PHONE_E164}">{esc(t['btn_call'])}</a></p>
  </div>
</section>

<section id="info">
  <div class="split"><div class="split-h">{hd['info']}</div>
  <dl class="facts">
    <dt>{esc(t['l_address'])}</dt><dd>{esc(t['address'])}</dd>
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
  <div class="recs">
{rec}
  </div>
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
  <p class="mono">N {LAT:.4f}° · E {LNG:.4f}°</p>
  <p><a href="#top">↑ {esc(t['to_top'])}</a></p>
  <p class="foot-small">{esc(t['updated'])} · {esc(t['footer'])}</p>
</footer>
<a class="totop" href="#top" aria-label="{esc(t['to_top'])}" title="{esc(t['to_top'])}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></a>
<script>
{LIGHTBOX_JS}{SITE_JS}</script>
</body>
</html>
"""


CSS = """@font-face{font-family:"Cormorant Garamond";font-style:normal;font-weight:400 600;font-display:swap;src:url(fonts/CormorantGaramond-var-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Cormorant Garamond";font-style:italic;font-weight:400;font-display:swap;src:url(fonts/CormorantGaramond-italic-400-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Noto Serif Thai";font-style:normal;font-weight:300 700;font-display:swap;src:url(fonts/NotoSerifThai-normal-300_700-thai.woff2) format("woff2");unicode-range:U+02D7,U+0303,U+0331,U+0E01-0E5B,U+200C-200D,U+25CC}
@font-face{font-family:"Noto Serif Thai";font-style:normal;font-weight:300 700;font-display:swap;src:url(fonts/NotoSerifThai-normal-300_700-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Noto Sans Thai";font-style:normal;font-weight:300 600;font-display:swap;src:url(fonts/NotoSansThai-normal-300_600-thai.woff2) format("woff2");unicode-range:U+02D7,U+0303,U+0331,U+0E01-0E5B,U+200C-200D,U+25CC}
@font-face{font-family:"Noto Sans Thai";font-style:normal;font-weight:300 600;font-display:swap;src:url(fonts/NotoSansThai-normal-300_600-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
:root{--black:#0c0c0e;--char:#151518;--graphite:#232327;--line:#2c2c31;--cream:#ebe4d4;--cream-2:#f6f1e6;--ink:#1b1a17;--gold:#cfb283;--gold-d:#7c5f2e;--muted:#a69f91;--serif:"Cormorant Garamond","Noto Serif Thai","Hiragino Mincho ProN","Yu Mincho",Georgia,serif;--sans:"Noto Sans Thai","Segoe UI",system-ui,-apple-system,sans-serif;--mono:ui-monospace,"SFMono-Regular",Consolas,monospace;--pad:max(1.25rem,calc(50vw - 540px));--ease:cubic-bezier(.2,.7,.2,1)}
*{box-sizing:border-box}
html{overflow-x:clip;scroll-behavior:smooth;-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:4.5rem;background:var(--black)}
body{margin:0;font-family:var(--sans);font-weight:340;font-size:clamp(1rem,.96rem + .2vw,1.1rem);color:var(--cream);background:var(--black);line-height:1.8;overflow-wrap:break-word;overflow-x:clip;font-variant-numeric:lining-nums;font-feature-settings:"lnum" 1}
img{max-width:100%;height:auto}
a{color:var(--gold);text-underline-offset:.25em}
a:hover{color:#fff}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
::selection{background:var(--gold);color:var(--black)}
.skip{position:absolute;left:-999px;top:0;background:var(--gold);color:var(--black);padding:.6rem 1rem;z-index:50}
.skip:focus{left:0}
.progress{position:fixed;inset:0 0 auto 0;height:2px;background:linear-gradient(90deg,var(--gold),#fff);transform-origin:0 50%;transform:scaleX(0);z-index:40}
.top{display:flex;flex-wrap:wrap;gap:.2rem 1.5rem;align-items:center;justify-content:space-between;padding:.5rem var(--pad);background:#0c0c0eb8;-webkit-backdrop-filter:blur(16px) saturate(140%);backdrop-filter:blur(16px) saturate(140%);border-bottom:1px solid #ffffff12;position:sticky;top:0;z-index:30}
.top a{color:var(--cream);text-decoration:none}
.brand{font-family:var(--serif);font-weight:600;font-size:1.15rem;letter-spacing:.1em}
.top nav{display:flex;flex-wrap:wrap;gap:0 .2rem;font-size:.86rem;letter-spacing:.06em;align-items:center}
.top nav a{padding:.55rem .75rem;min-height:44px;display:inline-flex;align-items:center;position:relative;color:#d8d1c2}
.top nav a::after{content:"";position:absolute;left:.75rem;right:.75rem;bottom:.4rem;height:1px;background:var(--gold);transform:scaleX(0);transition:transform .4s var(--ease)}
.top nav a:hover::after,.top nav a.on::after{transform:scaleX(1)}
.top nav a.on{color:var(--gold)}
.top .lang{border:1px solid #cfb28366;border-radius:999px;padding:.3rem 1rem;min-height:38px;font-size:.85rem;letter-spacing:.08em;display:inline-flex;align-items:center;transition:background .3s,color .3s}
.top .lang:hover{background:var(--gold);color:var(--black)}
main{display:block}
section{padding:clamp(3.5rem,8vw,7rem) var(--pad);border-top:1px solid #ffffff0d;position:relative}
.hero{padding:clamp(1.2rem,3vw,2.5rem) var(--pad) clamp(3rem,6vw,5rem);border-top:0;overflow:hidden;background:radial-gradient(120% 70% at 50% 0,#1d1a14 0,var(--black) 70%)}
.hero::before{content:"";position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:72px 72px;-webkit-mask-image:linear-gradient(#000,transparent 75%);mask-image:linear-gradient(#000,transparent 75%);pointer-events:none}
.hero-frame{position:relative;margin:0;border:1px solid #cfb28359;padding:.5rem;animation:frameIn 1.6s var(--ease) both}
.hero-frame{overflow:hidden}
.hero-frame::before{content:"";position:absolute;top:.5rem;left:.5rem;width:26px;height:26px;border:2px solid var(--gold);border-right:0;border-bottom:0;pointer-events:none;z-index:4}
.hero-frame img{display:block;width:100%;height:auto;aspect-ratio:2/1;filter:saturate(.92) contrast(1.04);transform-origin:8% 22%}
.hero-text{position:relative;padding:0 clamp(.5rem,2vw,1.5rem);z-index:2}
.hero-frame,.hero-text{max-width:1160px;margin-left:auto;margin-right:auto}
.hero-text{margin-top:calc(clamp(2rem,7vw,5rem) * -1)}
.hero-frame::after{content:"";position:absolute;inset:auto .5rem .5rem .5rem;height:38%;background:linear-gradient(transparent,var(--black));z-index:1;pointer-events:none}
.motto{margin:0 0 .6rem;font-family:var(--serif);font-style:italic;font-size:clamp(1.05rem,2.4vw,1.5rem);color:var(--gold);letter-spacing:.08em}
.motto i,.foot-motto i{font-style:normal;margin:0 .35em;opacity:.7}
.hero h1{margin:0;line-height:1;font-weight:500;display:flex;flex-wrap:wrap;align-items:baseline;gap:.2rem 1.2rem}
.wm{font-family:var(--serif);font-weight:500;font-size:clamp(4rem,15vw,10rem);letter-spacing:.06em;line-height:.9;background:linear-gradient(180deg,#fff 10%,var(--gold) 120%);-webkit-background-clip:text;background-clip:text;color:transparent}
.wm-sub{font-family:var(--serif);font-size:clamp(1.1rem,3vw,1.8rem);letter-spacing:.14em;text-transform:uppercase;color:var(--cream);opacity:.85}
.hero-tag{margin:1rem 0 .2rem;font-size:clamp(1rem,2vw,1.2rem);letter-spacing:.04em}
.hero-hours{display:flex;flex-wrap:wrap;gap:.3rem 1.5rem;margin:.2rem 0 1rem;color:var(--muted);align-items:center}
.mono{font-family:var(--mono);font-size:.78rem;letter-spacing:.12em;color:var(--gold);opacity:.85}
.vert{position:absolute;right:max(.6rem,calc(var(--pad) - 2.2rem));top:clamp(5rem,12vw,9rem);writing-mode:vertical-rl;font-family:var(--serif);letter-spacing:.5em;font-size:.95rem;color:var(--gold);opacity:.6;z-index:3}
.petals{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:1}
.petal{position:absolute;top:-6%;left:var(--l);width:var(--s);height:calc(var(--s) * .7);background:#e9cfc6;border-radius:150% 0 150% 0;opacity:.5;animation:fall var(--t) linear var(--d) infinite}
.btn{display:inline-flex;align-items:center;min-height:46px;background:var(--gold);color:var(--black);text-decoration:none;padding:.6rem 1.6rem;font-weight:500;letter-spacing:.08em;font-size:.92rem;margin:.3rem .5rem 0 0;border:1px solid var(--gold);position:relative;overflow:hidden;transition:background .35s,color .35s}
.btn::before{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,#fff7 50%,transparent 70%);transform:translateX(-120%);transition:transform .8s var(--ease)}
.btn:hover::before{transform:translateX(120%)}
.btn:hover{color:var(--black)}
.btn.alt{background:transparent;color:var(--cream);border-color:#cfb28399}
.btn.alt:hover{background:#cfb2831f;color:#fff}
.eyebrow{display:flex;align-items:center;gap:.9rem;margin:0 0 1rem;font-family:var(--mono);font-size:.75rem;letter-spacing:.2em;color:var(--gold)}
.eyebrow::after{content:"";width:3.2rem;height:1px;background:var(--gold);opacity:.6}
.eyebrow .jp{font-family:var(--serif);letter-spacing:.3em;font-size:.85rem;color:var(--muted)}
h2{margin:0 0 1.4rem;font-family:var(--serif);font-weight:500;font-size:clamp(2.1rem,5.2vw,3.6rem);line-height:1.15;letter-spacing:.02em;color:#fff}
h3{margin:1.4rem 0 .5rem;font-family:var(--serif);font-weight:500;font-size:1.35rem;line-height:1.35;letter-spacing:.02em}
h4{margin:0}
.split{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:2rem clamp(2rem,6vw,5rem);align-items:start}
.split-h{position:sticky;top:6rem}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:0;margin:0;border-top:1px solid var(--line)}
.facts dt,.facts dd{margin:0;padding:1rem 0;border-bottom:1px solid var(--line)}
.facts dt{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;color:var(--gold);padding-right:2rem;text-transform:uppercase;padding-top:1.35rem}
.about p{margin:0 0 1.2rem;font-size:1.06em}
.about p:first-child{font-family:var(--serif);font-size:clamp(1.3rem,2.6vw,1.8rem);line-height:1.6;color:#fff}
.note{font-size:.9rem;color:var(--muted)}
#about,#recommended,#faq{background:var(--char)}
#about{background:radial-gradient(60% 80% at 100% 0,#cfb2831a,transparent 60%),var(--char)}
.chips{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.6rem}
.chips li{border:1px solid #cfb2834d;padding:.35rem 1.1rem;font-size:.92rem;letter-spacing:.03em;transition:border-color .3s,background .3s}
.chips li:hover{border-color:var(--gold);background:#cfb28314}
.recs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,172px),1fr));gap:1rem;counter-reset:rec}
.rec{counter-increment:rec;position:relative;background:var(--black);border:1px solid var(--line);overflow:hidden;transition:border-color .4s,transform .5s var(--ease)}
.rec::before{content:counter(rec,decimal-leading-zero);position:absolute;top:.6rem;left:.8rem;z-index:2;font-family:var(--mono);font-size:.72rem;letter-spacing:.2em;color:var(--gold);text-shadow:0 1px 5px #000,0 0 2px #000}
.rec-img{position:relative;aspect-ratio:1;overflow:hidden;background:#000}
.rec-img::before{content:"";position:absolute;inset:-12%;background:var(--bg) center/cover;filter:blur(22px) brightness(.5) saturate(1.1)}
.rec img{position:relative;width:100%;height:100%;object-fit:contain;display:block;filter:saturate(.95) contrast(1.04);transition:transform 1.1s var(--ease),filter .6s}
.rec:hover{border-color:var(--gold);transform:translateY(-4px)}
.rec:hover img{transform:scale(1.04);filter:saturate(1.1) contrast(1.05)}
.rec h3{margin:.9rem 1rem .3rem;font-size:1.15rem}
.rec p{margin:0 1rem 1.1rem;font-size:.88rem;color:var(--muted);line-height:1.65}
.promos{list-style:none;margin:0 0 1rem;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:1.2rem}
.promos li{position:relative;border:1px solid #cfb28340;background:linear-gradient(160deg,#cfb2830f,transparent 60%);transition:border-color .4s,transform .5s var(--ease);display:flex;flex-direction:column}
.promos li:hover{border-color:var(--gold);transform:translateY(-4px)}
.promo-img{position:relative;aspect-ratio:4/5;overflow:hidden;background:#000;border:0;border-bottom:1px solid #cfb28333}
.promo-img::before{content:"";position:absolute;inset:-12%;background:var(--bg) center/cover;filter:blur(22px) brightness(.45)}
.promo-img img{position:relative;width:100%;height:100%;object-fit:contain;display:block}
.promo-t{padding:1.1rem 1.3rem 1.4rem}
.promo-t strong{display:block;font-family:var(--serif);font-weight:500;font-size:clamp(1.2rem,2vw,1.45rem);line-height:1.45;color:#fff}
.promo-t span{display:block;margin-top:.35rem;font-size:.88rem;color:var(--muted);line-height:1.6}
#menu{background:var(--cream);color:var(--ink);border-top:0}
#menu h2{color:var(--ink)}
#menu .eyebrow{color:var(--gold-d)}
#menu .eyebrow::after{background:var(--gold-d)}
#menu .eyebrow .jp,#menu .note{color:#6c6457}
.menu-part{margin:2.4rem 0 1.1rem;padding:0 0 .6rem;border-bottom:1px solid #1b1a1733;font-size:1.5rem;color:var(--ink)}
.menu-grid{columns:280px;column-gap:1rem}
.menu-card{break-inside:avoid;margin:0 0 1rem;padding:0;border:1px solid #cdbf9f;background:var(--cream-2);overflow:hidden;position:static}
.menu-card h4{padding:.7rem 1rem;background:#121214;color:var(--gold);display:flex;justify-content:space-between;align-items:center;font-family:var(--serif);font-size:1.2rem;letter-spacing:.06em}
.menu-card .cnt{font-family:var(--mono);font-size:.72rem;border:1px solid #cfb28388;border-radius:999px;min-width:1.9rem;text-align:center;padding:.05rem .5rem;letter-spacing:.05em}
.menu-card ul{list-style:none;margin:0;padding:0}
.menu-card li{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:0 .8rem;padding:.5rem 1rem;border-bottom:1px solid #1b1a1715;transition:background .25s,padding-left .3s var(--ease)}
.menu-card li:last-child{border-bottom:0}
.menu-card li:hover{background:#cfb2832e;padding-left:1.3rem}
.menu-card small{color:#6c6457;font-size:.8rem;text-align:right;margin-left:auto;font-family:var(--serif);font-size:.95rem;letter-spacing:.02em}
.story{margin:.2rem 0 1.2rem;color:var(--muted);font-size:.96rem;max-width:64ch}
#atmosphere h3{display:flex;align-items:center;gap:1rem;margin:2.6rem 0 .4rem;font-size:clamp(1.4rem,3vw,2rem);font-style:italic}
#atmosphere h3::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,#cfb28366,transparent)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr));gap:.7rem}
.grid.wide{grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr))}
.grid img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;filter:saturate(.88) contrast(1.06) brightness(.96);transition:transform 1.2s var(--ease),filter .6s}
.grid img.fit{object-fit:contain;background:#1b1a17}
.grid figcaption{font-size:.82rem;color:var(--muted);padding:.4rem .1rem 0}
a.lb{display:block;cursor:zoom-in;overflow:hidden;position:relative;border:1px solid #ffffff10}
a.lb::after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 0 1px #cfb28300;transition:box-shadow .4s}
a.lb:hover::after{box-shadow:inset 0 0 0 1px var(--gold)}
a.lb:hover img{transform:scale(1.07);filter:saturate(1.1) contrast(1.06)}
figure{margin:0}
details{border-bottom:1px solid var(--line);padding:0;margin:0}
details:first-of-type{border-top:1px solid var(--line)}
summary{cursor:pointer;list-style:none;font-family:var(--serif);font-weight:500;font-size:clamp(1.1rem,2.1vw,1.35rem);padding:1.1rem 2.5rem 1.1rem 0;min-height:44px;position:relative;transition:color .3s}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:.3rem;top:50%;transform:translateY(-50%);font-family:var(--mono);font-size:1.4rem;color:var(--gold);transition:transform .4s var(--ease)}
details[open] summary{color:var(--gold)}
details[open] summary::after{transform:translateY(-50%) rotate(45deg)}
details p{margin:0 0 1.3rem;color:#cfc8b9;max-width:70ch}
.route{padding-left:1.4rem}
.route li{margin:.4rem 0}
.route li::marker{color:var(--gold);font-family:var(--mono)}
iframe{width:100%;aspect-ratio:16/9;min-height:280px;max-height:520px;border:1px solid var(--line);margin:1.2rem 0;filter:grayscale(.85) invert(.9) hue-rotate(180deg) contrast(.9);transition:filter .6s}
iframe:hover{filter:grayscale(.3) invert(.9) hue-rotate(180deg) contrast(.95)}
footer{padding:clamp(3rem,7vw,5rem) var(--pad) 2.5rem;text-align:center;background:#050506;border-top:1px solid #cfb28333;color:var(--muted);font-size:.92rem}
footer p{margin:.5rem 0}
footer a{color:var(--cream);padding:.4rem .2rem}
.foot-wm{font-family:var(--serif);font-size:clamp(4.5rem,20vw,13rem);line-height:.9;letter-spacing:.1em;margin:0 0 .6rem;color:transparent;-webkit-text-stroke:1px #cfb28366;font-weight:500}
.foot-motto{font-family:var(--serif);font-style:italic;font-size:1.2rem;color:var(--gold);letter-spacing:.1em}
.foot-small{font-size:.78rem;margin-top:1.8rem;opacity:.7}
.mascot{position:fixed;top:0;right:1.5vw;width:64px;height:auto;z-index:20;pointer-events:none;opacity:.55;will-change:transform;filter:drop-shadow(0 0 8px #cfb28355)}
.mascot svg{display:block;width:100%;height:auto;overflow:visible}
.totop{position:fixed;right:1.2rem;bottom:1.2rem;width:48px;height:48px;border-radius:50%;border:1px solid #cfb28388;background:#0c0c0ecc;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:var(--gold);display:grid;place-items:center;z-index:25;text-decoration:none;transition:opacity .4s,transform .4s var(--ease),background .3s,color .3s}
.totop:hover{background:var(--gold);color:var(--black)}
.js .totop{opacity:0;transform:translateY(14px);pointer-events:none}
.js .totop.show{opacity:1;transform:none;pointer-events:auto}
dialog.lbx{border:0;padding:0;margin:0;inset:0;width:100vw;max-width:100vw;height:100vh;height:100dvh;max-height:100dvh;background:transparent;color:var(--cream)}
dialog.lbx::backdrop{background:#050506f2}
.lbx figure{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:3.2rem .5rem 1rem}
.lbx img{max-width:100%;max-height:calc(100dvh - 8rem);object-fit:contain}
.lbx figcaption{margin-top:.8rem;text-align:center;font-size:.95rem;padding:0 1rem;color:var(--muted)}
.lbx button{position:fixed;background:#0c0c0ecc;color:var(--gold);border:1px solid #cfb28366;font-size:1.8rem;line-height:1;width:48px;height:48px;border-radius:50%;cursor:pointer;transition:background .3s,color .3s}
.lbx button:hover{background:var(--gold);color:var(--black)}
.lbx-x{top:.7rem;right:.7rem}.lbx-p{left:.5rem;top:50%}.lbx-n{right:.5rem;top:50%}
.js .rv{opacity:0;transform:translateY(26px);transition:opacity 1s var(--ease),transform 1s var(--ease);transition-delay:var(--rd,0s)}
.js .rv.in{opacity:1;transform:none}
@keyframes frameIn{from{opacity:0;clip-path:inset(0 0 100% 0)}to{opacity:1;clip-path:inset(0)}}
@keyframes fall{0%{transform:translate3d(0,0,0) rotate(0);opacity:0}8%{opacity:.55}50%{transform:translate3d(40px,55vh,0) rotate(140deg)}100%{transform:translate3d(-30px,115vh,0) rotate(300deg);opacity:0}}
@keyframes zoomIn{to{transform:scale(1.06)}}
@supports (animation-timeline:scroll()){.hero-frame img{animation:zoomIn linear both;animation-timeline:scroll();animation-range:0 90vh}}
@media (max-width:1240px){.vert{display:none}}
@media (max-width:900px){.split{grid-template-columns:1fr}.split-h{position:static}}
@media (max-width:760px){.top{display:grid;grid-template-columns:1fr auto;grid-template-areas:'brand lang' 'nav nav';padding-top:.4rem;padding-bottom:.2rem}.brand{grid-area:brand}.top .lang{grid-area:lang}.top nav{grid-area:nav;overflow-x:auto;flex-wrap:nowrap;-webkit-overflow-scrolling:touch}.top nav a{white-space:nowrap}.mascot{width:42px;opacity:.4}}
@media (max-width:640px){.grid.wide,.grid{grid-template-columns:repeat(2,1fr)}.hero-frame{padding:.3rem}.facts{grid-template-columns:1fr}.facts dt{padding-bottom:0;border-bottom:0}.facts dd{padding-top:.3rem}}
@media (max-width:520px){.menu-grid{columns:1}.hero-text{margin-top:-1.4rem}}
@media (min-width:1100px){.grid.wide{grid-template-columns:repeat(4,1fr)}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.petals,.mascot{display:none}.hero-frame,.hero-frame img{animation:none!important}.js .rv{opacity:1;transform:none;transition:none}.totop{transition:none}a.lb img,.rec img{transition:none}}
@media print{.top,iframe,.skip,.mascot,.petals,.progress,.totop{display:none}body,section,footer{background:#fff!important;color:#000!important}}
"""


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0c0c0e"/><rect x="3" y="3" width="58" height="58" rx="11" fill="none" stroke="#cfb283" stroke-width="2"/>'
           '<text x="32" y="45" font-family="Arial,sans-serif" font-size="38" font-weight="700" fill="#cfb283" text-anchor="middle">W</text></svg>')


def llms_txt():
    th, en = L["th"], L["en"]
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


def make_og():
    im = Image.open(os.path.join(HERE, "img", "n01.jpg")).convert("RGB")  # blue-hour exterior photo for social previews
    w, h = im.size
    ch = int(w / 1.905)
    top = max(0, min(h - ch, int(h * 0.42 - ch / 2)))
    im.crop((0, top, w, top + ch)).resize((1200, 630)).save(os.path.join(HERE, "img", "og.jpg"), "JPEG", quality=82, optimize=True)
    c = Image.open(os.path.join(HERE, "img", "hero.jpg")).convert("RGB")
    c.thumbnail((800, 800))
    c.save(os.path.join(HERE, "img", "hero-800.jpg"), "JPEG", quality=80, optimize=True)


def write(path, text):
    full = os.path.join(HERE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


AI_BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
    "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot", "Amazonbot",
    "Meta-ExternalAgent", "cohere-ai", "DuckAssistBot", "MistralAI-User",
]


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


if __name__ == "__main__":
    prepare_images()
    write("index.html", render("th"))
    write("en/index.html", render("en"))
    write("style.css", CSS)
    make_og()
    write("favicon.svg", FAVICON)
    write("llms.txt", llms_txt())
    write("robots.txt", robots())
    write("sitemap.xml", sitemap())
    write(".nojekyll", "")
    print("built | items:", len(ALL_ITEMS))
