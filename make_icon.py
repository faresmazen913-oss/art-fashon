from PIL import Image, ImageDraw, ImageFilter
import random, math

S = 1024
img = Image.new("RGBA", (S, S), (12, 16, 28, 255))
draw = ImageDraw.Draw(img)

# 1. خلفية متدرجة فخمة (Radial Glow)
for r in range(700, 0, -4):
    t = 1 - (r / 700)
    col = (int(15 + 35*t), int(20 + 45*t), int(40 + 80*t), 255)
    draw.ellipse((512-r, 512-r, 512+r, 512+r), fill=col)

# 2. طبقة طرطشة الألوان الـ 3D بظلال ولمعان
splash_layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
sdraw = ImageDraw.Draw(splash_layer)
random.seed(99)

palette = [
    ((255, 20, 90), (255, 130, 170)),   # وردي نيون
    ((255, 195, 0), (255, 240, 140)),   # ذهبي
    ((0, 220, 255), (160, 245, 255)),   # سماوي
    ((50, 235, 120), (170, 255, 200)),  # أخضر نيون
    ((170, 50, 255), (225, 160, 255)),  # بنفسجي
    ((255, 95, 20), (255, 180, 130))    # برتقالي
]

# رسم بقع ألوان كبيرة متداخلة
for i in range(28):
    ang = (i / 28) * 2 * math.pi + random.uniform(-0.2, 0.2)
    dist = random.randint(120, 360)
    cx = int(512 + math.cos(ang) * dist)
    cy = int(512 + math.sin(ang) * dist)
    rad = random.randint(45, 105)
    base_c, hi_c = random.choice(palette)
    # ظل البقعة
    sdraw.ellipse((cx-rad+8, cy-rad+12, cx+rad+8, cy+rad+12), fill=(0, 0, 0, 110))
    # جسم البقعة
    sdraw.ellipse((cx-rad, cy-rad, cx+rad, cy+rad), fill=base_c + (245,))
    # لمعة 3D فوق البقعة
    sdraw.ellipse((cx-rad*0.6, cy-rad*0.65, cx-rad*0.1, cy-rad*0.2), fill=hi_c + (180,))
    # قطرات متناثرة حول البقعة
    for _ in range(5):
        da = random.uniform(0, 6.28)
        dd = rad + random.randint(15, 65)
        dx, dy = int(cx + math.cos(da)*dd), int(cy + math.sin(da)*dd)
        dr = random.randint(6, 18)
        sdraw.ellipse((dx-dr, dy-dr, dx+dr, dy+dr), fill=base_c + (235,))

img = Image.alpha_composite(img, splash_layer)

# 3. رسم فرشاة احترافية 3D بزاوية مائلة مع ظل واقعي
brush = Image.new("RGBA", (S, S), (0, 0, 0, 0))
bdraw = ImageDraw.Draw(brush)

# ظل الفرشاة
bdraw.line((210, 830, 650, 390), fill=(0, 0, 0, 150), width=76)
# مقبض الفرشاة الخشبي الفخم
bdraw.line((200, 810, 640, 370), fill=(110, 52, 20, 255), width=64)
bdraw.line((200, 810, 640, 370), fill=(185, 95, 40, 255), width=36)
bdraw.line((195, 805, 635, 365), fill=(235, 150, 85, 255), width=10) # لمعة الخشب

# الطوق المعدني الفضي (Ferrule)
bdraw.line((625, 385, 705, 305), fill=(130, 140, 155, 255), width=74)
bdraw.line((625, 385, 705, 305), fill=(220, 228, 240, 255), width=42)
bdraw.line((620, 380, 700, 300), fill=(255, 255, 255, 255), width=12)

# شعر الفرشاة المغموس بالألوان النيون
bdraw.polygon([(685, 325), (860, 150), (820, 355), (715, 355)], fill=(255, 20, 90, 255))
bdraw.polygon([(745, 265), (860, 150), (840, 275)], fill=(255, 205, 0, 255))
bdraw.polygon([(795, 215), (860, 150), (850, 220)], fill=(0, 230, 255, 255))

img = Image.alpha_composite(img, brush)
img.save("assets/icon.png")
print("✅ تم توليد أيقونة 3D احترافية بنجاح!")
