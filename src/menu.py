"""Menu items from the shop POS (the site shows no prices)."""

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
    ("signature", "ซิกเนเจอร์", "Signature", [
        ("ZAGURABA", "ZAGURABA"), ("ZAGURATTE", "ZAGURATTE"),
        ("ชาไทยโยไค", "YOKAI Tea"), ("สตรอว์เบอร์รีโยไค", "YOKAI Blood"),
    ]),
    ("matcha", "มัทฉะ", "Matcha", [
        ("มัทฉะเพียว", "Pure Matcha"), ("มัทฉะลาเต้", "Matcha Latte"),
        ("มัทฉะสตรอว์เบอร์รี", "Strawberry Matcha Latte"), ("มัทฉะมะพร้าว", "Coconut Matcha"),
        ("มัทฉะนูเทลล่า", "Matcha Nutella"), ("โมโม่ x ชา", "MOMOxCha"),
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
        ("โซดาป๊อป", "Soda Pop"), ("น้ำผึ้งเลมอนโซดา", "Honey Lemon Soda"), ("พีชเลมอนโซดา", "Peach Lemon Soda"),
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
