"""ҚиялLab TikTok (9:16) drawing kit. All coordinates in 1080x1920 units; drawn at SS supersampling."""
import math, random, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SS = 1080, 1920, 30, 2
OUT = (43, 43, 43)
SKIN = (246, 197, 154)
TEAL = (9, 142, 149)
YEL = (254, 190, 20)
YEL_D = (236, 158, 0)
NAVY = (42, 59, 87)
GOLD, GOLD_D = (250, 200, 40), (205, 140, 20)
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FX = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
if not os.path.exists(FB):   # fallback: any bold font with Kazakh letters
    FB = FX = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_fc = {}
def font(size, path=FX):
    px = max(1, int(round(size * SS)))
    k = (px, path)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, px)
    return _fc[k]

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, t): return a + (b - a) * t
def pop(t, t0, dur=0.25):
    """0 -> overshoot -> 1 scale for pop-in."""
    x = clamp((t - t0) / dur)
    if x <= 0: return 0.0
    return 1 + 0.18 * math.sin(x * math.pi) if x < 1 else 1.0

def S(*v): return [c * SS for c in v]

class Canvas:
    def __init__(self, bg=(255, 255, 255), size=None, mode="RGB"):
        w, h = size or (W, H)
        self.img = Image.new(mode, (int(w * SS), int(h * SS)), bg)
        self.d = ImageDraw.Draw(self.img)
    def final(self): return self.img.resize((W, H), Image.LANCZOS)
    # --- primitives
    def rect(self, x0, y0, x1, y1, fill, ow=0, r=0, outline=OUT):
        if r:
            self.d.rounded_rectangle(S(x0, y0, x1, y1), radius=r * SS, fill=fill,
                                     outline=outline if ow else None, width=int(ow * SS))
        else:
            self.d.rectangle(S(x0, y0, x1, y1), fill=fill, outline=outline if ow else None, width=int(ow * SS))
    def ell(self, cx, cy, rx, ry, fill, ow=0, outline=OUT):
        self.d.ellipse(S(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill,
                       outline=outline if ow else None, width=int(ow * SS))
    def line(self, pts, fill=OUT, w=4):
        self.d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=max(1, int(w * SS)), joint="curve")
    def poly(self, pts, fill, ow=0, outline=OUT):
        self.d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=outline if ow else None,
                       width=int(ow * SS) if ow else 0)
    def text(self, x, y, s, size, fill=(255, 255, 255), stroke=0, sfill=OUT, path=FX, anchor="mm"):
        self.d.text((x * SS, y * SS), s, font=font(size, path), fill=fill, anchor=anchor,
                    stroke_width=int(stroke * SS), stroke_fill=sfill)
    def tw(self, s, size, path=FX): return self.d.textlength(s, font=font(size, path)) / SS

    # --- backgrounds
    def rays(self, c1, c2, cx=540, cy=900, n=18, rot=0.0):
        self.d.rectangle([0, 0, W * SS, H * SS], fill=c1)
        R = 2600
        for i in range(n):
            a0 = rot + i * 2 * math.pi / n
            a1 = a0 + math.pi / n
            self.poly([(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R),
                       (cx + math.cos(a1) * R, cy + math.sin(a1) * R)], c2)

    # --- UI bits
    def wrap(self, s, size, maxw, path=FX):
        words, lines, cur = s.split(), [], ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if self.tw(t, size, path) > maxw and cur:
                lines.append(cur); cur = w_
            else:
                cur = t
        lines.append(cur)
        return lines
    def subtitle(self, s, y=1390, size=50):
        lines = self.wrap(s, size, 880)
        for i, ln in enumerate(lines):
            self.text(540, y + i * size * 1.25, ln, size, stroke=7)
    def title(self, s, y, size=84, fill=(255, 255, 255), maxw=940, scale=1.0):
        if scale < 0.03: return y
        size = size * scale
        lines = self.wrap(s, size, maxw, FB)
        for i, ln in enumerate(lines):
            self.text(540, y + i * size * 1.08, ln, size, fill=fill, stroke=size * 0.11, path=FB)
        return y + len(lines) * size * 1.08
    def bubble(self, cx, cy, s, size=40, tail=(0, 1), sc=1.0, maxw=520, fill=(255, 255, 255)):
        if sc <= 0: return
        size *= sc
        lines = self.wrap(s, size, maxw * sc)
        wmax = max(self.tw(l, size) for l in lines)
        pw, ph = 34 * sc, 24 * sc
        bw, bh = wmax + 2 * pw, len(lines) * size * 1.25 + 2 * ph - size * 0.25
        x0, y0 = cx - bw / 2, cy - bh / 2
        tx, ty = cx + tail[0] * bw * 0.25, cy + bh / 2
        if tail[1] > 0:
            self.poly([(tx - 22 * sc, ty - 4), (tx + 22 * sc, ty - 4), (tx + tail[0] * 40 * sc, ty + 46 * sc)], fill, 5 * sc)
        self.rect(x0, y0, x0 + bw, y0 + bh, fill, 5 * sc, r=26 * sc)
        if tail[1] > 0:
            self.poly([(tx - 18 * sc, ty - 8 * sc), (tx + 18 * sc, ty - 8 * sc), (tx + tail[0] * 34 * sc, ty + 36 * sc)], fill)
        for i, ln in enumerate(lines):
            self.text(cx, y0 + ph + size * 0.5 + i * size * 1.25, ln, size, fill=OUT)
    def counter(self, value, x0=40, y=232):
        s = f"{value:,}".replace(",", " ")
        w = self.tw(s, 40) + 110
        self.rect(x0, y - 38, x0 + w, y + 38, (255, 255, 255), 5, r=38)
        self.coin(x0 + 40, y, 24)
        self.text(x0 + w - 30, y, s, 40, fill=(30, 140, 90), anchor="rm")
    def tag(self, s, x=232, y=150, fill=(220, 50, 50)):
        w = self.tw(s, 38, FB) + 44
        self.rect(x, y - 32, x + w, y + 32, fill, 0, r=14)
        self.text(x + w / 2, y, s, 38, path=FB)
    def logo(self, x=50, y=150):
        s = "ҚиялLab"
        w = self.tw(s, 30, FB) + 34
        self.rect(x, y - 24, x + w, y + 24, (225, 70, 70), 4, r=18)
        self.text(x + w / 2, y + 1, s, 30, path=FB)
    def coin(self, cx, cy, r, spin=0.0, label=True):
        k = abs(math.cos(spin)) * 0.85 + 0.15
        self.ell(cx, cy, r * k, r, GOLD_D, max(2, r * 0.08))
        self.ell(cx, cy, r * k * 0.78, r * 0.78, GOLD)
        if label and k > 0.55 and r > 20:
            self.text(cx, cy + r * 0.04, "1", r * 1.0, fill=GOLD_D, path=FB)

    # --- Aibek (original YouTube design: slim) -----------------------------
    def limb(self, a, b, s, w=12, col=SKIN):
        self.line([a, b], OUT, (w + 13) * s)
        self.line([a, b], col, w * s)
    def aibek(self, fx, fy, s, t=0.0, face="cool", arms="down", pose="stand", look=(0, 0), phone=False,
              shirt=TEAL, prop=None, cap=True, pants=NAVY, dress=None, scarf=False, tie=False, glasses=False,
              hair=(70, 50, 40), ornament=True, soot=False, long_hair=False, beard=False, hat=None, chapan=None,
              walk=None, blink=False, brows=True):
        """Slim Aibek (master reference build); feet at (fx, fy); s = px per unit (≈830 units tall incl. cap).
        walk=(phase, amount) animates a stride; blink closes the eyes for a frame; brows adds expression brows."""
        wph, wam = walk if walk else (0.0, 0.0)
        if pose == "sit": wam = 0.0
        if wam > 0:
            fy -= abs(math.sin(wph)) * 9 * wam * s          # body rises on each step
        def P(x, y): return (fx + x * s, fy + y * s)
        if dress: shirt = dress   # no teal showing at the collar of a dress
        ac, aw = (chapan, 22) if chapan else (SKIN, 12)   # arm colour/width (chapan = long sleeves)
        ow = 6.5 * s
        dy = 0
        if pose == "sit":
            dy = 150
            self.rect(*P(-56, -180), *P(56, -98), pants, ow, r=10 * s)
            for sx in (-1, 1):
                self.rect(*P(sx * 32 - 28, -104), *P(sx * 32 + 28, -32), pants, ow)
                self.rect(*P(sx * 35 - 31, -36), *P(sx * 35 + 31, 0), (255, 255, 255), ow, r=12 * s)
        elif dress:
            for sx in (-1, 1):
                sw = math.sin(wph) * 34 * wam * sx
                lift = max(0.0, math.cos(wph) * sx) * 16 * wam
                self.limb(P(sx * 30, -140), P(sx * 30 + sw, -34 - lift), s, 14)
                self.rect(*P(sx * 34 - 30 + sw, -38 - lift), *P(sx * 34 + 30 + sw, -lift), (60, 50, 50), ow, r=14 * s)
        elif wam > 0:
            for sx in (-1, 1):            # back leg first
                sw = math.sin(wph) * 52 * wam * sx
                lift = max(0.0, math.cos(wph) * sx) * 22 * wam
                self.line([P(sx * 27, -300), P(sx * 27 + sw * 0.5, -150 - lift * 0.5), P(sx * 30 + sw, -28 - lift)], OUT, 63 * s)
                self.line([P(sx * 27, -300), P(sx * 27 + sw * 0.5, -150 - lift * 0.5), P(sx * 30 + sw, -28 - lift)], pants, 50 * s)
                self.rect(*P(sx * 36 - 32 + sw, -30 - lift), *P(sx * 36 + 34 + sw, -lift), (255, 255, 255), ow, r=10 * s)
            self.rect(*P(-55, -330), *P(55, -250), pants, ow, r=8 * s)
        else:
            self.poly([P(-55, -330), P(55, -330), P(55, -26), P(4, -26), P(0, -240), P(-4, -26), P(-55, -26)], pants, ow)
            for x0, x1 in [(-68, -5), (5, 68)]:
                self.rect(*P(x0, -30), *P(x1, 0), (255, 255, 255), ow, r=10 * s)
        Y = lambda y: y + dy
        # arms: hand positions (drawn under the shirt so they come out of the sleeves)
        hands = {"down": {-1: (-106, -262), 1: (106, -262)},
                 "up": {-1: (-185, -850), 1: (185, -850)},
                 "think": {-1: (-106, -262), 1: (50, -572)},
                 "phone": {-1: (-40, -460), 1: (40, -460)},
                 "point": {-1: (-106, -262), 1: (270, -600)},
                 "wave": {-1: (-106, -262), 1: (200 + 30 * math.sin(t * 10), -800)},
                 "shrug": {-1: (-200, -480), 1: (200, -480)},
                 "hips": {-1: (-72, -345), 1: (72, -345)},
                 "bags": {-1: (-150, -400), 1: (150, -400)}}[arms]
        if arms == "up":
            j = math.sin(t * 9) * 22
            hands = {-1: (-185, -850 + j), 1: (185, -850 - j)}
        if wam > 0 and arms in ("down", "think", "point", "wave"):
            hands = dict(hands)
            for sx in (-1, 1):
                if arms == "down" or sx == -1:
                    hx0, hy0 = hands[sx]
                    hands[sx] = (hx0 - math.sin(wph) * 38 * wam * sx, hy0 - abs(math.sin(wph)) * 6 * wam)
        front, hung = [], []
        for sx in (-1, 1):
            hx, hy_ = hands[sx]
            hang = arms in ("down", "bags") or (arms in ("think", "point", "wave") and sx == -1)
            sh = (sx * 99, Y(-480)) if hang else (sx * 88, Y(-525))
            if arms in ("phone", "think") and (arms == "phone" or sx == 1):
                el = (sx * 100, Y(-370))
                self.limb(P(*sh), P(*el), s, aw, ac)
                front.append((el, (hx, Y(hy_))))
            elif arms == "hips":
                el = (sx * 150, Y(-415))
                self.limb(P(*sh), P(*el), s, aw, ac); self.limb(P(*el), P(hx, Y(hy_)), s, aw, ac)
                self.ell(*P(hx, Y(hy_)), 16 * s, 16 * s, SKIN, ow)
            else:
                self.limb(P(*sh), P(hx, Y(hy_)), s, aw, ac)
                self.ell(*P(hx, Y(hy_)), 16 * s, 16 * s, SKIN, ow)
                hung.append((sh, (hx, Y(hy_))))
        # shirt: narrow straight torso, rounded sloping shoulders, short sleeves; clear gap under the arms
        self.poly([P(-30, Y(-578)), P(30, Y(-578)), P(55, Y(-574)), P(80, Y(-562)), P(95, Y(-546)), P(102, Y(-528)),
                   P(106, Y(-505)), P(107, Y(-474)), P(72, Y(-470)), P(68, Y(-462)), P(68, Y(-321)),
                   P(-68, Y(-321)), P(-68, Y(-462)), P(-72, Y(-470)), P(-107, Y(-474)), P(-106, Y(-505)),
                   P(-102, Y(-528)), P(-95, Y(-546)), P(-80, Y(-562)), P(-55, Y(-574))], shirt, ow)
        self.line([P(-72, Y(-470)), P(-68, Y(-505))], OUT, ow * 0.8); self.line([P(72, Y(-470)), P(68, Y(-505))], OUT, ow * 0.8)
        self.d.arc([c * SS for c in (*P(-30, Y(-598)), *P(30, Y(-562)))], start=20, end=160, fill=OUT, width=int(ow * 0.8 * SS))
        if dress:
            self.poly([P(-80, Y(-562)), P(80, Y(-562)), P(102, Y(-528)), P(107, Y(-474)), P(72, Y(-470)), P(105, Y(-130)),
                       P(-105, Y(-130)), P(-72, Y(-470)), P(-107, Y(-474)), P(-102, Y(-528))], dress, ow)
        if chapan:
            for sx in (-1, 1):
                self.poly([P(sx * 14, Y(-578)), P(sx * 55, Y(-576)), P(sx * 86, Y(-562)), P(sx * 100, Y(-540)),
                           P(sx * 104, Y(-470)), P(sx * 112, Y(-170)), P(sx * 16, Y(-170)), P(sx * 16, Y(-470))], chapan, ow)
                self.line([P(sx * 22, Y(-570)), P(sx * 22, Y(-176))], (230, 180, 40), 7 * s)
                self.line([P(sx * 20, Y(-182)), P(sx * 106, Y(-182))], (230, 180, 40), 7 * s)
            for a_, h_ in hung:   # long sleeves stay in front of the robe
                self.limb(P(*a_), P(*h_), s, aw, ac)
                self.ell(*P(*h_), 16 * s, 16 * s, SKIN, ow)
        if tie:
            self.poly([P(0, Y(-572)), P(14, Y(-555)), P(8, Y(-420)), P(0, Y(-400)), P(-8, Y(-420)), P(-14, Y(-555))], (40, 40, 60), ow * 0.6)
        y0 = Y(-500) if ornament and not dress and not tie else -99999
        if y0 > -9999:
            ww = int(7 * s * SS)
            self.d.arc([c * SS for c in (*P(-30, y0 - 13), *P(0, y0 + 15))], start=180, end=360, fill=YEL, width=ww)
            self.d.arc([c * SS for c in (*P(0, y0 - 13), *P(30, y0 + 15))], start=180, end=360, fill=YEL, width=ww)
            self.line([P(-30, y0 + 1), P(-27, y0 + 10)], YEL, 7 * s); self.line([P(30, y0 + 1), P(27, y0 + 10)], YEL, 7 * s)
            self.line([P(0, y0 + 1), P(0, y0 + 28)], YEL, 7 * s)
        for el, hd in front:   # forearms that cross in front of the body
            self.limb(P(*el), P(*hd), s, aw, ac)
            self.ell(*P(*hd), 16 * s, 16 * s, SKIN, ow)
        if prop == "toothbrush":
            hx, hy_ = hands[1]
            self.line([P(hx - 10, Y(hy_) - 10), P(hx - 70, Y(hy_) - 40)], (120, 200, 255), 12 * s)
        if phone:
            self.rect(*P(-34, Y(-540)), *P(34, Y(-440)), (40, 40, 50), ow, r=10 * s)
            self.rect(*P(-25, Y(-530)), *P(25, Y(-450)), (150, 210, 255))
        # head (sits right on the collar, no visible neck)
        hy = Y(-690)
        if long_hair:   # long hair falling behind the head down to the shoulders
            self.rect(*P(-128, hy - 60), *P(128, hy + 150), hair, ow, r=60 * s)
        for sx in (-1, 1):
            self.ell(*P(sx * 112, hy + 12), 20 * s, 22 * s, SKIN, ow)
        self.ell(*P(0, hy), 112 * s, 112 * s, (75, 72, 78) if soot else SKIN, ow)
        lx, ly = look
        if look == (0, 0):          # eyes never stay perfectly still
            lx = 0.35 * math.sin(t * 0.7 + fx * 0.013) + 0.2 * math.sin(t * 1.9 + fx * 0.031)
            ly = 0.2 * math.sin(t * 0.9 + fx * 0.021)
        ey = hy - 8
        if face in ("smile", "surprised", "think", "sad"):
            r = 17 if face != "surprised" else 21
            for x in (-38, 38):
                if blink:
                    self.d.arc([c * SS for c in (*P(x - r, ey - r * 0.8), *P(x + r, ey + r * 0.8))], start=20, end=160, fill=OUT,
                               width=int(ow * SS))
                    continue
                self.ell(*P(x, ey), r * s, r * s, (255, 255, 255), ow)
                px_, py_ = (6, -6) if face == "think" else (lx * 6, ly * 6)
                self.ell(*P(x + px_, ey + py_), 8 * s, 8 * s, OUT)
                self.ell(*P(x + px_ + 3, ey + py_ - 3), 2.6 * s, 2.6 * s, (255, 255, 255))
            if brows:
                bw = ow * 0.95
                for x in (-38, 38):
                    sx = 1 if x > 0 else -1
                    if face == "sad":      # inner ends raised: worried, sorrowful
                        self.line([P(x - 18 * sx, ey - 26), P(x + 18 * sx, ey - 40)], OUT, bw)
                    elif face == "surprised":
                        self.d.arc([c * SS for c in (*P(x - 20, ey - 50), *P(x + 20, ey - 28))], start=200, end=340, fill=OUT, width=int(bw * SS))
                    elif face == "think":
                        yy = -44 if x > 0 else -30
                        self.line([P(x - 18, ey + yy + 2), P(x + 18, ey + yy - 2)], OUT, bw)
                    else:
                        self.d.arc([c * SS for c in (*P(x - 18, ey - 40), *P(x + 18, ey - 24))], start=200, end=340, fill=OUT, width=int(bw * SS))
        if face == "cool" and blink:
            for x in (-38, 38):
                self.line([P(x - 16, ey + 2), P(x + 16, ey + 2)], OUT, ow)
        if face == "cool":
            for x, br in ((-38, 0), (38, 1)):
                if not blink:
                    self.ell(*P(x, ey + 2), 15 * s, 9 * s, OUT)
                self.line([P(x - 20, ey - 8), P(x + 20, ey - 8)], OUT, ow * 1.1)
                self.line([P(x - 22, ey - 30 + (6 if br == 0 else -2)), P(x + 22, ey - 30 + (0 if br == 0 else -8))], OUT, ow * 1.2)
            self.line([P(-30, hy + 36), P(-12, hy + 46), P(8, hy + 47), P(26, hy + 40), P(38, hy + 28)], OUT, ow * 1.1)
        elif face == "smile":
            self.d.arc([c * SS for c in (*P(-30, hy + 10), *P(30, hy + 58))], start=20, end=160, fill=OUT, width=int(ow * SS))
        elif face == "surprised":
            self.ell(*P(0, hy + 52), 16 * s, 20 * s, (150, 40, 50), ow)
        elif face == "think":
            self.line([P(-14, hy + 50), P(22, hy + 44)], OUT, ow)
        elif face == "sad":
            self.d.arc([c * SS for c in (*P(-26, hy + 46), *P(26, hy + 80))], start=200, end=340, fill=OUT, width=int(ow * SS))
        elif face in ("happy", "sleep"):
            for x in (-38, 38):
                if face == "happy":
                    self.d.arc([c * SS for c in (*P(x - 18, ey - 12), *P(x + 18, ey + 14))], start=200, end=340, fill=OUT, width=int(ow * SS))
                else:
                    self.d.arc([c * SS for c in (*P(x - 16, ey - 16), *P(x + 16, ey + 8))], start=20, end=160, fill=OUT, width=int(ow * SS))
            if face == "happy":
                self.d.chord([c * SS for c in (*P(-38, hy + 6), *P(38, hy + 76))], start=0, end=180, fill=(190, 50, 60),
                             outline=OUT, width=int(ow * SS))
                for x in (-70, 70):
                    self.ell(*P(x, hy + 28), 16 * s, 10 * s, (245, 160, 160))
        if beard:
            bc = beard if isinstance(beard, tuple) else (235, 235, 235)
            self.poly([P(-96, hy + 30), P(-70, hy + 60), P(-30, hy + 78), P(30, hy + 78), P(70, hy + 60), P(96, hy + 30),
                       P(88, hy + 110), P(50, hy + 165), P(0, hy + 190), P(-50, hy + 165), P(-88, hy + 110)], bc, ow)
            self.poly([P(-50, hy + 52), P(-10, hy + 36), P(0, hy + 44), P(10, hy + 36), P(50, hy + 52), P(30, hy + 64),
                       P(0, hy + 56), P(-30, hy + 64)], bc, ow * 0.8)
        if glasses:
            for x in (-38, 38):
                self.d.ellipse([c * SS for c in (*P(x - 26, ey - 24), *P(x + 26, ey + 24))], outline=OUT, width=int(ow * 1.2 * SS))
            self.line([P(-12, ey), P(12, ey)], OUT, ow)
        if scarf:
            self.d.chord([c * SS for c in (*P(-120, hy - 128), *P(120, hy + 40))], start=180, end=360, fill=(205, 60, 55),
                         outline=OUT, width=int(ow * SS))
            for (x, y) in [(-60, -85), (0, -110), (60, -85), (-95, -50), (95, -50), (-25, -60), (35, -62)]:
                self.ell(*P(x, hy + y), 7 * s, 7 * s, (255, 255, 255))
            return
        if not cap:
            self.d.chord([c * SS for c in (*P(-114, hy - 118), *P(114, hy + 40))], start=180, end=360, fill=hair,
                         outline=OUT, width=int(ow * SS))
            self.poly([P(-110, hy - 40), P(-40, hy - 70), P(40, hy - 76), P(110, hy - 40), P(112, hy - 50), P(0, hy - 120), P(-112, hy - 50)], hair)
            if long_hair:   # side fringe framing the face
                self.poly([P(-108, hy - 50), P(-20, hy - 92), P(-60, hy - 40), P(-100, hy + 10)], hair)
            if hat == "skullcap":   # Kazakh тақия: white dome with dark embroidery
                self.d.chord([c * SS for c in (*P(-92, hy - 150), *P(92, hy - 10))], start=180, end=360, fill=(250, 250, 250),
                             outline=OUT, width=int(ow * SS))
                self.line([P(-88, hy - 84), P(88, hy - 84)], OUT, ow)
                for x in (-55, 0, 55):
                    self.d.arc([c * SS for c in (*P(x - 18, hy - 136), *P(x + 18, hy - 96))], start=200, end=340, fill=(40, 90, 60),
                               width=int(4 * s * SS))
            elif hat == "bucket":   # fisherman's khaki bucket hat
                self.poly([P(-150, hy - 52), P(150, hy - 52), P(118, hy - 80), P(-118, hy - 80)], (150, 140, 95), ow)
                self.d.chord([c * SS for c in (*P(-104, hy - 190), *P(104, hy - 10))], start=180, end=360, fill=(170, 160, 110),
                             outline=OUT, width=int(ow * SS))
                self.line([P(-100, hy - 104), P(100, hy - 104)], (110, 100, 70), 9 * s)
            return
        # hair fringe + cap
        self.poly([P(-104, hy - 40), P(-60, hy - 62), P(-10, hy - 58), P(-40, hy - 44), P(-90, hy - 22)], (70, 50, 40))
        self.d.chord([c * SS for c in (*P(-114, hy - 155), *P(114, hy + 65))], start=180, end=360, fill=YEL,
                     outline=OUT, width=int(ow * SS))
        self.line([P(0, hy - 152), P(0, hy - 48)], YEL_D, 4 * s)
        self.poly([P(40, hy - 62), P(120, hy - 70), P(178, hy - 58), P(186, hy - 44), P(120, hy - 40), P(50, hy - 30)], YEL_D, ow)
        self.poly([P(40, hy - 62), P(120, hy - 70), P(178, hy - 58), P(160, hy - 52), P(110, hy - 56), P(50, hy - 46)], YEL)
        self.ell(*P(0, hy - 156), 9 * s, 9 * s, YEL, ow)

    def aibek_rot(self, cx, cy, s, angle, t=0.0, **kw):
        """Draw Aibek rotated by `angle` degrees (CCW) around his body centre placed at (cx, cy)."""
        tmp = Canvas((0, 0, 0, 0), size=(1000, 1000), mode="RGBA")
        tmp.aibek(500, 500 + 430 * s, s, t, **kw)
        im = tmp.img.rotate(angle, resample=Image.BICUBIC)
        self.img.paste(im, (int((cx - 500) * SS), int((cy - 500) * SS)), im)
        self.d = ImageDraw.Draw(self.img)
