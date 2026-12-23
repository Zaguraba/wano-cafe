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
THUMBS = {n for g in ATMO_GROUPS for n in g[3]}
GALLERY = ["latte", "drinks", "bingsu", "desserts", "matcha", "toast", "cake"]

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
            "นั่งได้ทั้งโซนในและนอกร้าน ที่จอดรถฟรี เปิดทุกวัน",
        ],
        "h_atmo": "บรรยากาศร้านทุกช่วงเวลา", "lb_close": "ปิด", "lb_prev": "รูปก่อนหน้า", "lb_next": "รูปถัดไป", "skip": "ข้ามไปยังเนื้อหา",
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
            ("drinks", "ชาไทย ชาเขียว โกโก้", "เมนูนอนคอฟฟี่ที่ขายดีไม่แพ้กาแฟ มีแบบท็อปบิสคอฟฟ์ให้เลือก"),
            ("toast", "นมสด และปังปิ้งรอยัล", "เมนูช่วงกลางคืน 17.00–24.00 น. มีทั้งปังปิ้งและปังนึ่ง"),
        ],
        "h_promo": "โปรโมชัน",
        "promos": [
            "ซื้อครบ 5 แก้ว ฟรี 1 แก้ว",
            "นำแก้วมาเองลด 5 บาท",
            "โปรอเมริกาโน + แซนด์วิช 129 บาท",
        ],
        "promo_note": "โปรโมชันอาจเปลี่ยนแปลง สอบถามรายละเอียดที่ร้านหรือติดตามที่เพจ Facebook",
        "h_news": "ข่าวและกิจกรรม",
        "news": "ช่วงนี้มีงานคอนเสิร์ต “หนาวนี้อำนาจเจริญ” ติดตามข่าวสารและกิจกรรมของร้านได้ที่เพจ Facebook WANO Cafe วาโนะ คาเฟ่",
        "h_reviews": "รีวิวจากลูกค้า",
        "reviews": "คะแนน 5.0 ดาว จากรีวิว 59 รายการบน Google Maps (ข้อมูล ณ 23 ธ.ค. 2569)",
        "reviews_link": "ดูรีวิวบน Google Maps",
        "updated": "อัปเดตข้อมูลล่าสุด: 23 ธ.ค. 2569",
        "h_hours": "เวลาเปิด-ปิด",
        "day_t": "☀️ กลางวัน 07.00–17.00 น.", "day_d": "กาแฟ มัทฉะ เค้ก และเบเกอรี",
        "night_t": "🌙 กลางคืน 17.00–24.00 น.", "night_d": "นมสด ปังปิ้ง ปังนึ่ง และเครื่องดื่มหลากหลาย",
        "h_menu": "เมนู", "menu_note": "รายการอาจเปลี่ยนแปลงตามฤดูกาลและวัตถุดิบ สอบถามราคาได้ที่ร้านหรือโทร " + PHONE_DISPLAY,
        "menu_day": "เมนูช่วงกลางวัน 07.00–17.00 น.", "menu_night": "เมนูช่วงกลางคืน 17.00–24.00 น.",
        "h_gallery": "ภาพจากร้าน", "h_faq": "คำถามที่พบบ่อย", "h_map": "แผนที่และการเดินทาง",
        "map_title": "แผนที่ร้านวาโนะ คาเฟ่", "other_lang": "English", "other_href": "en/",
        "route_h": "เดินทางจากหอนาฬิกากลางเมือง (2.4 กม.)",
        "route_steps": [
            "จากสี่แยกหอนาฬิกา ไปตามถนนอรุณประเสริฐ ทางไปปทุมราชวงศา ตรงไป 1.2 กม.",
            "ถึงสี่แยกบายพาส เลี้ยวขวา ตรงไปอีก 1.1 กม.",
            "ร้านอยู่ซ้ายมือ ข้างโมโม่ ซุปเปอร์สโตร์ เปิดทุกวัน 07.00–24.00 น.",
        ],        "follow": "ติดตามเรา", "menu_label": "เมนู", "nav_label": "เมนูนำทาง",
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
             "ซื้อครบ 5 แก้ว ฟรี 1 แก้ว, นำแก้วมาเองลด 5 บาท และโปรอเมริกาโน + แซนด์วิช 129 บาท โปรโมชันอาจเปลี่ยนแปลง สอบถามที่ร้านหรือติดตามที่เพจ Facebook"),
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
            "Seating indoors and outdoors, free parking, open every day.",
        ],
        "h_atmo": "The café at every time of day", "lb_close": "Close", "lb_prev": "Previous photo", "lb_next": "Next photo", "skip": "Skip to content",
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
            ("drinks", "Thai tea, green tea, cocoa", "Non-coffee favourites that sell as well as coffee, also with a Biscoff topping."),
            ("toast", "Fresh milk & Royal toasted bread", "Night menu, 17:00–24:00, with toasted and steamed bread."),
        ],
        "h_promo": "Promotions",
        "promos": [
            "Buy 5 drinks, get 1 free",
            "Bring your own cup and get 5 baht off",
            "Americano + sandwich set for 129 baht",
        ],
        "promo_note": "Promotions may change. Ask at the shop or check our Facebook page.",
        "h_news": "News & events",
        "news": "The \"Nao Nee Amnat Charoen\" (This Winter in Amnat Charoen) concert event is on at the moment. Follow the shop's news and activities on our Facebook page, WANO Cafe วาโนะ คาเฟ่.",
        "h_reviews": "Customer reviews",
        "reviews": "Rated 5.0 stars from 59 reviews on Google Maps (as of 23 Dec 2026)",
        "reviews_link": "See reviews on Google Maps",
        "updated": "Information last updated: 23 Dec 2026",
        "h_hours": "Opening hours",
        "day_t": "☀️ Daytime 07:00–17:00", "day_d": "Coffee, matcha, cakes and bakery",
        "night_t": "🌙 Night 17:00–24:00", "night_d": "Fresh milk, toasted and steamed bread, and a wide range of drinks",
        "h_menu": "Menu", "menu_note": "Items may change with the season and ingredients. For prices, ask at the shop or call " + PHONE_DISPLAY + ".",
        "menu_day": "Daytime menu 07:00–17:00", "menu_night": "Night menu 17:00–24:00",
        "h_gallery": "Photos", "h_faq": "Frequently asked questions", "h_map": "Map & directions",
        "map_title": "Map of WANO Cafe", "other_lang": "ภาษาไทย", "other_href": "../",
        "route_h": "Directions from the central clock tower (2.4 km)",
        "route_steps": [
            "From the clock tower intersection, follow Arunprasert Road toward Pathum Ratchawongsa, straight ahead for 1.2 km.",
            "At the bypass junction, turn right and continue 1.1 km.",
            "The shop is on the left, beside Momo Superstore. Open daily 07:00–24:00.",
        ],        "follow": "Follow us", "menu_label": "Menu", "nav_label": "Navigation",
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
             "Buy 5 drinks, get 1 free; bring your own cup for 5 baht off; and an Americano + sandwich set for 129 baht. Promotions may change, so ask at the shop or check our Facebook page."),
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

    gallery = "\n".join(
        f'<figure><a class="lb" data-g="food" data-cap="{esc(photo(n)[4 if lang == "th" else 5])}" href="{root}img/{n}.jpg">'
        f'<img src="{root}img/{n}.jpg" alt="{esc(photo(n)[4 if lang == "th" else 5])}" loading="lazy"></a></figure>'
        for n in GALLERY
    )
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
        f'<article class="rec"><img src="{root}img/{img}.jpg" alt="{esc(photo(img)[4 if lang == "th" else 5])}" loading="lazy">'
        f'<h3>{esc(title)}</h3><p>{esc(desc)}</p></article>'
        for img, title, desc in t["rec"]
    )
    promos = "".join(f"<li>{esc(p)}</li>" for p in t["promos"])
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
<meta name="theme-color" content="#2b2522">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="author" content="{esc(NAME_EN)}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" href="{SITE_URL}/llms.txt" title="llms.txt">
<meta name="twitter:title" content="{esc(t['title'])}">
<meta name="twitter:description" content="{esc(t['desc'])}">
<meta name="twitter:image" content="{SITE_URL}/img/og.jpg">
<link rel="stylesheet" href="{root}style.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#main">{esc(t['skip'])}</a>
<header class="top">
  <a class="brand" href="{page_url(lang)}">{esc(t['name'])}</a>
  <nav aria-label="{esc(t['nav_label'])}">
    <a href="#recommended">{esc(t['h_rec'])}</a>
    <a href="#menu">{esc(t['menu_label'])}</a>
    <a href="#promotions">{esc(t['h_promo'])}</a>
    <a href="#faq">FAQ</a>
    <a href="#map">{esc(t['h_map'])}</a>
  </nav>
  <a class="lang" href="{t['other_href']}" hreflang="{other}" lang="{other}">{esc(t['other_lang'])}</a>
</header>
<main id="main">
<section class="hero">
  <img src="{root}img/hero.jpg" srcset="{root}img/hero-800.jpg 800w, {root}img/hero.jpg 1800w" sizes="(min-width:1100px) 1040px, 100vw" width="1800" height="900" alt="{esc(hero_alt)}" fetchpriority="high">
  <div class="hero-text">
    <h1>{esc(t['name'])}</h1>
    <p>{esc(t['tagline'])}</p>
    <p class="hero-hours">{esc(t['hours_val'])}</p>
    <p class="cta"><a class="btn" href="{DIRECTIONS}">{esc(t['btn_dir'])}</a> <a class="btn alt" href="tel:{PHONE_E164}">{esc(t['btn_call'])}</a></p>
  </div>
</section>

<section id="info">
  <h2>{esc(t['h_info'])}</h2>
  <dl class="facts">
    <dt>{esc(t['l_address'])}</dt><dd>{esc(t['address'])}</dd>
    <dt>{esc(t['l_hours'])}</dt><dd>{esc(t['hours_val'])}</dd>
    <dt>{esc(t['l_phone'])}</dt><dd><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></dd>
    <dt>{esc(t['l_parking'])}</dt><dd>{esc(t['parking_val'])}</dd>
  </dl>
</section>

<section id="about">
  <h2>{esc(t['h_about'])}</h2>
  {about}
</section>

<section id="atmosphere">
  <h2>{esc(t['h_atmo'])}</h2>
{atmo}
</section>

<section id="amenities">
  <h2>{esc(t['h_amen'])}</h2>
  <ul class="chips">{amen}</ul>
</section>

<section id="recommended">
  <h2>{esc(t['h_rec'])}</h2>
  <p class="note">{esc(t['rec_note'])}</p>
  <div class="recs">
{rec}
  </div>
</section>

<section id="promotions">
  <h2>{esc(t['h_promo'])}</h2>
  <ul class="promos">{promos}</ul>
  <p class="note">{esc(t['promo_note'])}</p>
  <h3>{esc(t['h_news'])}</h3>
  <p>{esc(t['news'])}</p>
</section>

<section id="hours">
  <h2>{esc(t['h_hours'])}</h2>
  <div class="cards">
    <div class="card"><h3>{esc(t['day_t'])}</h3><p>{esc(t['day_d'])}</p></div>
    <div class="card"><h3>{esc(t['night_t'])}</h3><p>{esc(t['night_d'])}</p></div>
  </div>
</section>

<section id="menu">
  <h2>{esc(t['h_menu'])}</h2>
  <p class="note">{esc(t['menu_note'])}</p>
  {menu_block(t['menu_day'], DAY)}
  {menu_block(t['menu_night'], NIGHT)}
</section>

<section id="gallery">
  <h2>{esc(t['h_gallery'])}</h2>
  <div class="grid">
{gallery}
  </div>
</section>

<section id="reviews">
  <h2>{esc(t['h_reviews'])}</h2>
  <p>{esc(t['reviews'])} · <a href="{MAPS_SHORT}" rel="noopener">{esc(t['reviews_link'])}</a></p>
</section>

<section id="faq">
  <h2>{esc(t['h_faq'])}</h2>
  {faq}
</section>

<section id="map">
  <h2>{esc(t['h_map'])}</h2>
  <p>{esc(t['address'])}</p>
  <h3>{esc(t['route_h'])}</h3>
  <ol class="route">{route_steps}</ol>
  <iframe title="{esc(t['map_title'])}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
  <p class="cta"><a class="btn" href="{DIRECTIONS}">{esc(t['btn_dir'])}</a></p>
</section>
</main>
<footer>
  <p>{esc(t['follow'])}: <a href="{FACEBOOK}" rel="noopener">Facebook</a> · <a href="{MAPS_SHORT}" rel="noopener">Google Maps</a></p>
  <p>{esc(t['updated'])}</p>
  <p>{esc(t['footer'])}</p>
</footer>
<script>
{LIGHTBOX_JS}</script>
</body>
</html>
"""


CSS = """:root{--ink:#2b2522;--wood:#8a5a3b;--red:#c8372d;--paper:#faf6f0;--line:#e6dccd}
*{box-sizing:border-box}
html{overflow-x:clip;scroll-behavior:smooth;-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:4.5rem}
body{margin:0;font-family:"Sarabun","Noto Sans Thai","Segoe UI",system-ui,-apple-system,sans-serif;font-size:clamp(1rem,.95rem + .25vw,1.125rem);color:var(--ink);background:var(--paper);line-height:1.65;overflow-wrap:break-word;overflow-x:clip}
img{max-width:100%;height:auto}
a{color:var(--red)}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #1a73e8;outline-offset:2px}
.skip{position:absolute;left:-999px;top:0;background:#fff;color:var(--ink);padding:.6rem 1rem;z-index:20;border-radius:0 0 8px 0}
.skip:focus{left:0}
.top{display:flex;flex-wrap:wrap;gap:.25rem 1.25rem;align-items:center;justify-content:space-between;padding:.5rem max(1rem,env(safe-area-inset-right)) .5rem max(1rem,env(safe-area-inset-left));background:var(--ink);position:sticky;top:0;z-index:5}
.top a{color:#fff;text-decoration:none}
.brand{font-weight:700;font-size:1.1rem}
.top nav{display:flex;flex-wrap:wrap;gap:.1rem .25rem;font-size:.95rem;align-items:center}
.top nav a{padding:.55rem .6rem;min-height:44px;display:inline-flex;align-items:center}
.top .lang{border:1px solid #fff8;border-radius:999px;padding:.35rem .9rem;min-height:40px}
main{max-width:1040px;margin:0 auto;padding:0 max(1rem,env(safe-area-inset-right)) 2rem max(1rem,env(safe-area-inset-left))}
.hero{margin:0 calc(50% - 50vw);padding:1rem max(1rem,calc(50vw - 520px)) 1.5rem;background:var(--ink);color:#fff}
.hero img{display:block;width:100%;height:auto;aspect-ratio:2/1;border-radius:14px;box-shadow:0 8px 30px #0008}
.hero-text{margin-top:1.1rem}
.hero h1{margin:0;font-size:clamp(2rem,5.5vw,3.4rem);line-height:1.15}
.hero p{margin:.4rem 0}
.hero-hours{font-size:1.1rem;opacity:.9}
.btn{display:inline-flex;align-items:center;min-height:44px;background:var(--red);color:#fff;text-decoration:none;padding:.55rem 1.1rem;border-radius:8px;font-weight:600;margin:.3rem .3rem 0 0}
.btn.alt{background:#fff;color:var(--ink)}
section{padding:1.5rem 0;border-bottom:1px solid var(--line)}
h2{font-size:clamp(1.35rem,1.2rem + .8vw,1.75rem);margin:0 0 .75rem;color:var(--wood);line-height:1.3}
h3{margin:1.2rem 0 .4rem;line-height:1.35}
h4{margin:1rem 0 .3rem;color:var(--red)}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:.4rem 1rem;margin:0}
.facts dt{font-weight:700}.facts dd{margin:0}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:1rem}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:.5rem 1rem}
.card h3{margin:.4rem 0}
.note{font-size:.9rem;color:#6b5d52}
.menu-part{margin:1.6rem 0 .8rem;padding-left:.7rem;border-left:5px solid var(--red);font-size:1.25rem}
.menu-grid{columns:280px;column-gap:1rem}
.menu-card{break-inside:avoid;margin:0 0 1rem;padding:0;border:1px solid var(--line);border-radius:12px;background:#fff;overflow:hidden}
.menu-card h4{margin:0;padding:.55rem .9rem;background:var(--wood);color:#fff;display:flex;justify-content:space-between;align-items:center;font-size:1.05rem}
.menu-card .cnt{background:#fff3;border-radius:999px;font-size:.8rem;min-width:1.6rem;text-align:center;padding:0 .45rem}
.menu-card ul{list-style:none;margin:0;padding:0}
.menu-card li{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:0 .8rem;padding:.42rem .9rem;border-bottom:1px solid var(--line)}
.menu-card li:nth-child(even){background:#fcf9f4}
.menu-card li:last-child{border-bottom:0}
.menu-card small{color:#7a6c60;font-size:.82rem;text-align:right;margin-left:auto}
.p{font-weight:700;white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr));gap:.6rem}
.grid img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px;display:block}
.story{margin:.1rem 0 .7rem;color:#5d5047;font-size:.97rem}
.grid.wide{grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr))}
.grid.wide img{aspect-ratio:4/3}
.grid img.fit{object-fit:contain;background:#efe7da}
.grid figcaption{font-size:.85rem;color:#5d5047;padding:.25rem .15rem 0}
a.lb{display:block;cursor:zoom-in;border-radius:10px;overflow:hidden}
a.lb img{transition:transform .2s}
a.lb:hover img{transform:scale(1.03)}
figure{margin:0}
details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:.2rem 1rem;margin:.5rem 0}
summary{cursor:pointer;font-weight:600;padding:.5rem 0;min-height:44px}
.route{padding-left:1.3rem}
.chips{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.5rem}
.chips li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:.2rem .9rem;font-size:.95rem}
.recs{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:1rem}
.rec{background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.rec img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.rec h3{margin:.6rem .9rem .2rem;font-size:1.05rem}
.rec p{margin:0 .9rem .9rem;font-size:.92rem;color:#5d5047}
.promos{margin:0 0 .5rem;padding-left:1.3rem}
.promos li{font-weight:600}
iframe{width:100%;aspect-ratio:16/9;min-height:280px;max-height:480px;border:0;border-radius:12px;margin:.5rem 0}
footer{text-align:center;padding:1.5rem 1rem;background:var(--ink);color:#ddd;font-size:.9rem}
footer a{color:#fff;padding:.4rem .2rem}
dialog.lbx{border:0;padding:0;margin:0;inset:0;width:100vw;max-width:100vw;height:100vh;height:100dvh;max-height:100dvh;background:transparent;color:#fff}
dialog.lbx::backdrop{background:#000e}
.lbx figure{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:3.2rem .5rem 1rem}
.lbx img{max-width:100%;max-height:calc(100dvh - 8rem);object-fit:contain}
.lbx figcaption{margin-top:.6rem;text-align:center;font-size:.95rem;padding:0 1rem}
.lbx button{position:fixed;background:#000a;color:#fff;border:1px solid #fff5;font-size:1.8rem;line-height:1;width:48px;height:48px;border-radius:50%;cursor:pointer}
.lbx-x{top:.7rem;right:.7rem}.lbx-p{left:.5rem;top:50%}.lbx-n{right:.5rem;top:50%}
@media (max-width:760px){.top{display:grid;grid-template-columns:1fr auto;grid-template-areas:'brand lang' 'nav nav';padding-top:.4rem;padding-bottom:.4rem}.brand{grid-area:brand}.top .lang{grid-area:lang}.top nav{grid-area:nav;overflow-x:auto;flex-wrap:nowrap;-webkit-overflow-scrolling:touch}.top nav a{white-space:nowrap}.hero{padding-top:.8rem}.hero img{border-radius:10px}}
@media (max-width:640px){.grid.wide,.grid{grid-template-columns:repeat(2,1fr)}}
@media (max-width:520px){.facts{grid-template-columns:1fr}.facts dt{margin-top:.5rem}.menu-grid{columns:1}}
@media (min-width:1100px){.grid.wide{grid-template-columns:repeat(4,1fr)}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}a.lb img{transition:none}}
@media print{.top,iframe,.skip{display:none}body{background:#fff}}
"""


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#c8372d"/>'
           '<text x="32" y="45" font-family="Arial,sans-serif" font-size="38" font-weight="700" fill="#fff" text-anchor="middle">W</text></svg>')


def llms_txt():
    th, en = L["th"], L["en"]
    out = [f"# {NAME_EN} ({NAME_TH})", "",
           f"> {en['tagline']}. {en['desc']}", "",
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
