"""YouTube thumbnail for «Жүз сөз» (1920x1080 + 1280x720)."""
import math
from PIL import Image, ImageDraw, ImageFilter
import engine as E

W, H = 1920, 1080
img = Image.new("RGB", (W, H), (255, 200, 60))
d = ImageDraw.Draw(img)
cx, cy = 560, 560
for i in range(24):
    a0 = i * 2 * math.pi / 24; a1 = a0 + math.pi / 24
    d.polygon([(cx, cy), (cx + math.cos(a0) * 3000, cy + math.sin(a0) * 3000), (cx + math.cos(a1) * 3000, cy + math.sin(a1) * 3000)],
              fill=(255, 176, 40))
# soft glow behind Aibek
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse([cx - 520, cy - 520, cx + 520, cy + 520], fill=200)
img = Image.composite(Image.new("RGB", (W, H), (255, 240, 190)), img, g.filter(ImageFilter.GaussianBlur(120)))

# Aibek, big, surprised, hands up in shock
im, ax, ay = E.sprite("A", 1.35, "surprised", "shrug", "stand", False, False, 0)
img.paste(im, (int(560 - ax), int(1460 - ay)), im)

# crossed-out 100 and the burning red 4 above his head
d = ImageDraw.Draw(img)
E.draw_counter(img, 300, 190, 100, 110, 0.0)
d.line([(200, 225), (400, 155)], fill=(230, 40, 40), width=14)
E.draw_counter(img, 590, 175, 4, 270, 0.0)

# right side text
def stroke_text(x, y, s, size, fill, sw, path=E.FB):
    E.text(d, x, y, s, size, fill=fill, stroke=sw, sfill=(25, 20, 20), path=path)

d = ImageDraw.Draw(img)
stroke_text(1420, 250, "КҮНІНЕ ТЕК", 110, (255, 255, 255), 12)
stroke_text(1420, 470, "100", 300, (255, 225, 40), 22)
stroke_text(1420, 680, "СӨЗ!", 190, (255, 255, 255), 18)
E.pill(d, 1420, 880, "Таусылса не болады?", 62, (225, 50, 50), anchor_left=False, pad=34)
E.pill(d, 40, 50, "ҚиялLab", 34, (225, 70, 70))
img.save("../../out/100-soz-thumbnail.png")
img.resize((1280, 720), Image.LANCZOS).save("../../out/100-soz-thumbnail-1280.jpg", quality=92)
print("ok")
