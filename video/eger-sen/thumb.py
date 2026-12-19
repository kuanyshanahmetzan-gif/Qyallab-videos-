"""YouTube thumbnail v3: Aibek's overloaded brain, a broken IQ meter, Einstein for scale, asteroid vs Earth."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import *   # noqa
import qlab as Q

OUTD = '/home/user/Qyallab-videos-/out/'
c = Canvas((12, 10, 40))

# --- background: electric rays from the brain, space on the right
rays(c, 0.25, (22, 18, 70), (40, 30, 110), cx=760, cy=170)
sp = bg_space(4).copy()
mask = Image.new('L', sp.size, 0)
md = ImageDraw.Draw(mask)
for k in range(40):   # soft fade of the star field from right to left
    x0 = (1100 + k * 15) * Q.SS
    md.rectangle([x0, 0, sp.size[0], sp.size[1]], fill=int(255 * k / 40))
c.img.paste(sp, (0, 0), mask); c.d = ImageDraw.Draw(c.img)
glow(c, 760, 170, 520, (120, 90, 255), 150)
glow(c, 760, 170, 260, (140, 220, 255), 170)


def bolt(pts, w=14, seed=0):
    rng = random.Random(seed)
    path = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = 5
        for i in range(1, n + 1):
            t = i / n
            j = 0 if i == n else rng.uniform(-28, 28)
            path.append((x0 + (x1 - x0) * t + j, y0 + (y1 - y0) * t + j * 0.4))
    c.line(path, (255, 210, 60), w * 1.8)
    c.line(path, (255, 255, 230), w * 0.7)


# --- lightning from the brain out into the scene
for k, end in enumerate([(380, 60), (330, 300), (1130, 70), (1180, 330), (560, -20), (980, -20)]):
    bolt([(760, 170), end], 9, k)

# --- giant glowing brain
glow(c, 760, 170, 230, (255, 160, 200), 200)
brain(c, 760, 170, 125, (255, 160, 185))
for dx in (-150, 0, 150):   # sparks around it
    c.ell(760 + dx, 40 if dx == 0 else 70, 9, 9, (255, 255, 220))

# --- Einstein for comparison (smaller, shocked)
einstein(c, 230, 1130, 0.82, 0, face="surprised")
c.rect(95, 330, 365, 420, (40, 40, 60), 6, r=24)
c.text(230, 375, "IQ 160", 58, fill=(210, 215, 230), path=FB)

# --- Aibek, cool and glowing
bolt([(760, 260), (760, 330)], 10, 9)
c.aibek(760, 1400, 1.32, 0.0, face="cool", arms="hips", shadow=False)
eye_glow(c, 760, 1400, 1.32, 0)

# --- broken IQ meter
gx, gy, R = 1480, 430, 270
c.d.pieslice([(gx - R - 40) * Q.SS, (gy - R - 40) * Q.SS, (gx + R + 40) * Q.SS, (gy + R + 40) * Q.SS], 180, 360,
             fill=(25, 25, 45), outline=Q.OUT, width=int(10 * Q.SS))
c.rect(gx - R - 40, gy - 4, gx + R + 40, gy + 46, (25, 25, 45), 10, r=14)
segs = [((70, 200, 90), 180, 225), ((240, 210, 50), 225, 270), ((255, 140, 40), 270, 315), ((230, 40, 40), 315, 360)]
for col, a0, a1 in segs:
    c.d.arc([(gx - R) * Q.SS, (gy - R) * Q.SS, (gx + R) * Q.SS, (gy + R) * Q.SS], a0, a1, fill=col, width=int(46 * Q.SS))
for i, v in enumerate(range(0, 301, 50)):
    a = math.radians(180 + i * 30)
    x0, y0 = gx + math.cos(a) * (R - 40), gy + math.sin(a) * (R - 40)
    x1, y1 = gx + math.cos(a) * (R - 72), gy + math.sin(a) * (R - 72)
    c.line([(x0, y0), (x1, y1)], WHITE, 6)
    if v % 100 == 0:
        c.text(gx + math.cos(a) * (R - 110), gy + math.sin(a) * (R - 110), str(v), 40, fill=WHITE, path=FB)
# needle bent past the maximum
a = math.radians(372)
tip = (gx + math.cos(a) * (R + 40), gy + math.sin(a) * (R + 40))
c.line([(gx, gy), tip], (255, 255, 255), 22)
c.line([(gx, gy), tip], (230, 40, 40), 12)
c.ell(gx, gy, 30, 30, (230, 40, 40), 8)
for k in range(9):   # sparks at the tip
    aa = k / 9 * 2 * math.pi
    c.line([(tip[0] + math.cos(aa) * 20, tip[1] + math.sin(aa) * 20),
            (tip[0] + math.cos(aa) * 62, tip[1] + math.sin(aa) * 62)], (255, 240, 150), 7)
# crack in the glass
c.line([(gx - 60, gy - 210), (gx - 20, gy - 150), (gx - 70, gy - 95), (gx - 30, gy - 40)], (220, 230, 255), 5)
c.line([(gx - 20, gy - 150), (gx + 40, gy - 170)], (220, 230, 255), 4)

# --- title text
c.text(1480, 640, "IQ 300", 230, fill=(255, 214, 40), stroke=26, path=FB)

# --- stakes: asteroid heading for Earth
earth(c, 1840, 1080, 230)
asteroid(c, 1420, 990, 62, 0.6)

im = c.final()
im.save(OUTD + 'eger-sen-preview-1920.png')
im.resize((1280, 720), Image.LANCZOS).save(OUTD + 'eger-sen-preview.png')
print('ok')
