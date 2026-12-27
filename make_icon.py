from PIL import Image, ImageDraw
import random

size = 512
img = Image.new("RGBA", (size, size), (18, 22, 36, 255))
draw = ImageDraw.Draw(img)

# طرطشة وبقع ألوان متناثرة في كل حتة على الأرضية
random.seed(42)
splash_colors = [
    (255, 0, 85, 255), (255, 204, 0, 255), (0, 255, 204, 255),
    (0, 153, 255, 255), (204, 0, 255, 255), (56, 239, 125, 255),
    (255, 107, 107, 255), (254, 202, 87, 255)
]

for _ in range(90):
    cx = random.randint(20, 490)
    cy = random.randint(20, 490)
    rad = random.randint(8, 38)
    col = random.choice(splash_colors)
    draw.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=col)
    for _ in range(4):
        dx = cx + random.randint(-45, 45)
        dy = cy + random.randint(-45, 45)
        dr = random.randint(3, 10)
        draw.ellipse((dx - dr, dy - dr, dx + dr, dy + dr), fill=col)

# إطار نيون لامع للأيقونة
draw.rounded_rectangle((14, 14, 498, 498), radius=90, outline=(255, 210, 0, 255), width=14)

# فرشاة رسم كبيرة في المنتصف
draw.line((120, 400, 340, 180), fill=(160, 82, 45, 255), width=34)
draw.line((120, 400, 340, 180), fill=(210, 105, 30, 255), width=16)
draw.line((330, 190, 365, 155), fill=(220, 221, 225, 255), width=40)
draw.polygon([(355, 165), (435, 85), (415, 185), (370, 195)], fill=(255, 0, 85, 255))
draw.polygon([(395, 125), (435, 85), (425, 145)], fill=(255, 204, 0, 255))

img.save("icon.png")
print("✅ تم تصميم أيقونة الفرشاة والألوان المتناثرة بنجاح!")
