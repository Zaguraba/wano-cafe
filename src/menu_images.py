"""Which Odoo product photo goes with which menu item: (section id, Thai name) -> Odoo product.template id.

Chosen by hand (names repeat across sections, e.g. "นมสด"). Items missing here show a neutral placeholder.
Photos are fetched read-only from Odoo into SOURCE_DIR by E:\\wanocorp\\scripts\\fetch_odoo_menu_images.py.
"""
SOURCE_DIR = r"E:\รูปสินค้า-odoo"  # <template id>.<ext>, one file per template

# Photos supplied by the owner instead of the Odoo one: key -> (file, crop box l,t,r,b in source pixels or None[, pad colour]).
# With a pad colour a non-square crop is centred on a square of that colour instead of being cropped further.
# Use the key (a string) instead of a template id in MENU_IMAGE_IDS below.
CUSTOM_SOURCES = {
    "matcha-nutella": (r"E:\รูปร้าน-เพิ่ม\menu-matcha-nutella.jpg", (650, 880, 1450, 1680)),  # cup on the tray
    # cups 2, 3 and 4 cut out of the buy-5-get-1 poster and placed on the garden/table scene by
    # E:\\wanocorp\\scripts\\compose_menu_cups.py (square PNGs, no further crop)
    "green-tea": (r"E:\รูปร้าน-เพิ่ม\menu-green-tea.png", None),
    "milky-milk": (r"E:\รูปร้าน-เพิ่ม\menu-milky-milk.png", None),
    "thai-tea": (r"E:\รูปร้าน-เพิ่ม\menu-thai-tea.png", None),
    "matcha-latte": (r"E:\รูปร้าน-เพิ่ม\menu-matcha-latte.jpg", (540, 680, 1500, 1640)),  # cup on the bamboo tray
    "americano": (r"E:\รูปร้าน-เพิ่ม\menu-americano.jpg", (235, 380, 935, 1080)),  # cup held up in the shop doorway
    # Odoo template 585 is a price poster: keep only the cup, centred on a square of the poster's pale background
    "momo-x-cha": (r"E:\รูปสินค้า-odoo\585.png", (205, 52, 425, 372), "#efece2"),
    # signature drinks: Odoo photos 255/259 are tall scenes (cup low in the frame); 656/670 are Halloween price posters
    "zaguraba": (r"E:\รูปสินค้า-odoo\255.png", (0, 380, 1440, 1820)),
    "zaguratte": (r"E:\รูปสินค้า-odoo\259.png", (0, 420, 1440, 1860)),
    "yokai-tea": (r"E:\รูปสินค้า-odoo\656.png", (88, 178, 240, 462), "#d9c4a0"),
    "yokai-blood": (r"E:\รูปสินค้า-odoo\670.png", (430, 690, 960, 1710), "#2a1214"),
    "soda-pop": (r"E:\รูปร้าน-เพิ่ม\menu-soda-pop.jpg", (170, 410, 890, 1130)),  # cup only, no poster text
}

MENU_IMAGE_IDS = {
    ('coffee', 'เอสเพรสโซ'): 209,  # Espresso เอสเพรสโซ
    ('coffee', 'อเมริกาโน'): 'americano',  # owner's photo (Odoo template 428 replaced)
    ('coffee', 'ลาเต้'): 211,  # Latte ลาเต้
    ('coffee', 'คาปูชิโน'): 405,  # Cappuccino คาปูชิโน
    ('coffee', 'ลาเต้มะลิ'): 593,  # Jasmine Latte ลาเต้มะลิ
    ('coffee', 'มอคค่า'): 406,  # Mocha มอคค่า
    ('coffee', 'กาแฟน้ำผึ้ง'): 409,  # Black Honey กาแฟน้ำผึ้ง
    ('coffee', 'กาแฟเลม่อนน้ำผึ้ง'): 640,  # Black Honey Lemon กาแฟเลม่อนน้ำผึ้ง
    ('coffee', 'คาราเมลแมคคิอาโต'): 407,  # Caramel Macchiato คาราเมลแมคคิอาโต
    ('coffee', 'โคลด์บริว'): 214,  # Cold Brew โคลด์บริว
    ('coffee', 'โคลด์บริวผลไม้'): 216,  # Cold Brew Fruit โคลด์บริวผลไม้
    ('coffee', 'อเมริกาโนผลไม้'): 217,  # Fruit Americano อเมริกาโนผลไม้
    ('signature', 'ZAGURABA'): 'zaguraba',  # Odoo template 255, cropped square
    ('signature', 'ZAGURATTE'): 'zaguratte',  # Odoo template 259, cropped square
    ('signature', 'ชาไทยโยไค'): 'yokai-tea',  # Odoo template 656 (YOKAI TEA), cropped to the cup
    ('signature', 'สตรอว์เบอร์รีโยไค'): 'yokai-blood',  # Odoo template 670 (YOKAI Blood), cropped to the cup
    ('matcha', 'มัทฉะเพียว'): 243,  # Pure Matcha มัทฉะเพียว
    ('matcha', 'มัทฉะลาเต้'): 'matcha-latte',  # owner's photo (Odoo template 240 replaced)
    ('matcha', 'มัทฉะสตรอว์เบอร์รี'): 521,  # Strawberry Matcha Latte มัทฉะสตรอว์เบอร์รี
    ('matcha', 'มัทฉะมะพร้าว'): 544,  # Coconut Matcha มัทฉะมะพร้าว
    ('matcha', 'โมโม่ x ชา'): 'momo-x-cha',  # Odoo template 585 (MOMOxCha), cropped to the cup
    ('matcha', 'มัทฉะนูเทลล่า'): 'matcha-nutella',  # owner's photo (Odoo template 579 had a price poster)
    ('non-coffee', 'ชาไทย'): 'thai-tea',  # cup 4 of the poster
    ('non-coffee', 'ชาเขียว'): 'green-tea',  # cup 2 of the poster
    ('non-coffee', 'นมสด'): 'milky-milk',  # cup 3 of the poster
    ('non-coffee', 'ชาไทยนูเทลล่า'): 573,  # Nutella Thai Tea ชาไทยนูเทลล่า
    ('non-coffee', 'โกโก้'): 252,  # Cocoa โกโก้
    ('non-coffee', 'โกโก้มินท์'): 251,  # Mint Cocoa โกโก้มินท์
    ('non-coffee', 'โกโก้สตรอว์เบอร์รี'): 410,  # Strawberry Cocoa โกโก้สตรอว์เบอร์รี
    ('tea', 'ชาเขียวเลมอน'): 278,  # Lemon Green Tea ชาเขียวเลมอน
    ('tea', 'ชาไทยเลมอน'): 277,  # Lemon Thai Tea ชาไทยเลมอน
    ('soda', 'โซดาป๊อป'): 'soda-pop',  # owner's photo (Odoo template 484 is a price poster)
    ('soda', 'น้ำผึ้งเลมอนโซดา'): 261,  # Honey Lemon Soda น้ำผึ้งเลมอน
    ('soda', 'พีชเลมอนโซดา'): 262,  # Peach Lemon Soda พีชเลมอน
    ('soda', 'สตรอว์เบอร์รีเลมอนโซดา'): 265,  # Strawberry Lemon Soda สตรอว์เบอร์รีเลมอน
    ('biscoff', 'ชาไทยบิสคอฟฟ์'): 636,  # Thai Tea Biscoff ชาไทยบิสคอฟฟ์
    ('biscoff', 'ชาเขียวบิสคอฟฟ์'): 641,  # Green Tea Biscoff ชาเขียวบิสคอฟฟ์
    ('biscoff', 'โกโก้บิสคอฟฟ์'): 642,  # Cocoa Biscoff โกโก้บิสคอฟฟ์
    ('biscoff', 'กาแฟบิสคอฟฟ์'): 643,  # Coffee Biscoff กาแฟบิสคอฟฟ์
    ('bakery', 'ครัวซองต์เนยฝรั่งเศส'): 604,  # ครัวซองต์เนยฝรั่งเศษ (French Butter Croissant)
    ('bakery', 'ครัวซองต์อัลมอนด์'): 605,  # ครัวซองต์อัลมอนด์ (French Almond Croissant)
    ('bakery', 'ครัวซองต์แฮมชีส'): 646,  # ครัวซองต์แฮมชีส (Ham Cheese Croissant)
    ('bakery', 'มัฟฟินดาร์กช็อกโกแลต'): 645,  # มัฟฟินดาร์กช็อกโกแลต
    ('bakery', 'เค้กชิฟฟอนบลูเบอร์รี'): 546,  # เค้กชิฟฟอนบลูเบอร์รี (Blueberry Chiffon Cake)
    ('bakery', 'แซนด์วิช'): 534,  # แซนด์วิช (Sandwich)
    ('bakery', 'พายกะหรี่ไก่'): 779,  # ขนมพายกะหรี่ไก่ (Chicken Curry Pie)
    ('milk', 'นมสด'): 659,  # นมสด
    ('milk', 'ชาไทยนมสด'): 690,  # ชาไทยนมสด
    ('milk', 'ชาเขียวนมสด'): 691,  # ชาเขียวนมสด
    ('milk', 'โกโก้นมสด'): 689,  # โกโก้นมสด
    ('milk', 'นมสดชมพู'): 688,  # นมสดชมพู
    ('milk', 'น้ำผึ้งนมสด'): 692,  # น้ำผึ้งนมสด
    ('pang-ping', 'เนยนมน้ำตาล'): 663,  # ปังปิ้งรอยัล เนยนมน้ำตาล
    ('pang-ping', 'คลุกฝุ่น'): 674,  # ปังปิ้งรอยัล คลุกฝุ่น
    ('pang-ping', 'นูเทลล่า'): 681,  # ปังปิ้งรอยัล นูเทลล่า
    ('pang-ping', 'สังขยาไข่'): 679,  # ปังปิ้งรอยัล สังขยาไข่
    ('pang-ping', 'สังขยาใบเตย'): 678,  # ปังปิ้งรอยัล สังขยาใบเตย
    ('pang-ping', 'แยมสตรอว์เบอร์รี่'): 680,  # ปังปิ้งรอยัล แยมสตรอว์เบอร์รี
    ('pang-ping', 'นูเทลล่า + กล้วย'): 682,  # ปังปิ้งรอยัล นูเทลล่า + กล้วย
    ('pang-ping', 'นูเทลล่า + สตรอว์เบอร์รี่'): 683,  # ปังปิ้งรอยัล นูเทลล่า + สตรอว์เบอรี่
    ('pang-ping', 'วิป + กล้วย'): 685,  # ปังปิ้งรอยัล วิป + กล้วย
    ('pang-ping', 'วิป + มาร์ชแมลโลว์'): 686,  # ปังปิ้งรอยัล วิป + มาร์ชแมลโลว์
    ('pang-ping', 'วิป + สตรอว์เบอร์รี่'): 720,  # ปังปิ้งรอยัล วิป + สตรอว์เบอร์รี
    ('pang-ping', 'วิป + โอริโอ้'): 684,  # ปังปิ้งรอยัล วิป + โอริโอ้
    ('pang-nueng', 'นมข้นสูตรวาโนะ'): 716,  # ปังนึ่งรอยัล นมข้นสูตรวาโนะ
    ('pang-nueng', 'สังขยาไข่'): 715,  # ปังนึ่งรอยัล สังขยาไข่
    ('pang-nueng', 'สังขยาใบเตย'): 714,  # ปังนึ่งรอยัล สังขยาใบเตย
    ('pang-yen', 'คลุกฝุ่น'): 719,  # ปังเย็น รอยัล คลุกฝุ่น
    ('pang-yen', 'นมสด'): 717,  # ปังเย็น รอยัล นมสด
    ('pang-yen', 'สตรอว์เบอร์รี่'): 718,  # ปังเย็น รอยัล สตรอว์เบอร์รี
}
