"""ҚиялLab TikTok (9:16) drawing kit. All coordinates in 1080x1920 units; drawn at SS supersampling."""
import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1920, 1080, 30
SS = float(__import__("os").environ.get("QLAB_SS", "1.5"))   # supersampling (vertical clips use 2.0)
STATE = {"role": None, "talk": 0.0, "text": "", "t0": 0.0, "T": 0.0}   # set per frame by engine
OUT = (43, 43, 43)
SKIN = (246, 197, 154)
TEAL = (9, 142, 149)
YEL = (254, 190, 20)
YEL_D = (236, 158, 0)
NAVY = (42, 59, 87)
GOLD, GOLD_D = (250, 200, 40), (205, 140, 20)
FV = "/home/user/Qyallab-videos-/public/fonts/Montserrat-Variable.ttf"
FB, FX = "black", "xbold"   # Montserrat weights 900 / 800
_fc = {}
def font(size, path=FX):
    px = max(1, int(round(size * SS)))
    k = (px, path)
    if k not in _fc:
        f = ImageFont.truetype(FV, px)
        f.set_variation_by_axes([900 if path == FB else 800])
        _fc[k] = f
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
    amb = None    # colour of the light in the scene (multiplied onto characters), set by the scene
    def aibek(self, fx, fy, s, t=0.0, shadow=True, **kw):
        """the character with soft volume shading, so that it fits the realistic places"""
        if self.img.mode != 'RGB' or s < 0.12: return self.aibek_flat(fx, fy, s, t, shadow=shadow, **kw)
        if shadow and kw.get('pose') != 'sit': self.soft_shadow(fx, fy, 105 * s, 17 * s, 95)
        X0, Y0 = int((fx - 340 * s) * SS), int((fy - 960 * s) * SS); X1, Y1 = int((fx + 340 * s) * SS) + 1, int((fy + 50 * s) * SS) + 1; cx0, cy0, cx1, cy1 = max(0, X0), max(0, Y0), min(self.img.width, X1), min(self.img.height, Y1)
        if cx1 - cx0 < 4 or cy1 - cy0 < 4: return
        tmp = Canvas.__new__(Canvas); tmp.img = Image.new('RGBA', (cx1 - cx0, cy1 - cy0), (0, 0, 0, 0)); tmp.d = ImageDraw.Draw(tmp.img); tmp.aibek_flat(fx - cx0 / SS, fy - cy0 / SS, s, t, shadow=False, bx=fx, **kw)
        im = tmp.img; al = im.getchannel('A'); w, h = im.size; q = 4; sm = al.resize((max(2, w // q), max(2, h // q)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(max(1, 17 * s * SS / q))); o = max(1, int(15 * s * SS / q)); up = lambda m: ImageChops.multiply(m.resize((w, h), Image.BILINEAR), al)
        lt = ImageChops.subtract(ImageChops.offset(sm, -o, -o), sm); dk = ImageChops.subtract(ImageChops.offset(sm, o, o), sm)   # rim that faces the light / the shaded rim
        rgb = im.convert('RGB'); rgb.paste((30, 22, 60), (0, 0), up(lt.point(lambda v: min(125, int(v * 1.5))))); rgb.paste((255, 252, 236), (0, 0), up(dk.point(lambda v: min(95, int(v * 1.0)))))
        if self.amb: rgb = ImageChops.multiply(rgb, Image.new('RGB', rgb.size, self.amb))
        self.img.paste(rgb, (cx0, cy0), al)
    def aibek_flat(self, fx, fy, s, t=0.0, face="cool", arms="down", pose="stand", look=(0, 0), phone=False,
              shirt=TEAL, prop=None, cap=True, pants=NAVY, dress=None, scarf=False, tie=False, glasses=False,
              hair=(70, 50, 40), ornament=True, soot=False, long_hair=False, beard=False, hat=None, chapan=None,
              walk=None, talk=0.0, shadow=True, mustache=None, wild_hair=None, bx=None, suit=False):
        """Slim Aibek (master reference build); feet at (fx, fy); s = px per unit (≈830 units tall incl. cap)."""
        def P(x, y): return (fx + x * s, fy + y * s)
        if dress: shirt = dress   # no teal showing at the collar of a dress
        ac, aw = (chapan, 22) if chapan else (SKIN, 20)   # arm colour/width (approved thicker arms) (chapan = long sleeves)
        ow = 6.5 * s
        dy = 0
        if shadow and pose != "sit":
            self.soft_shadow(fx, fy, 95 * s, 16 * s)
        if walk is None and pose != "sit":   # breathing: a slow, tiny rise and fall so nobody stands frozen
            fy += math.sin(STATE.get("T", 0.0) * 2.3 + (fx if bx is None else bx) * 0.013) * 3.5 * s
        sw = math.sin(walk) if walk is not None else 0.0
        if pose == "sit":
            dy = 150
            self.rect(*P(-56, -180), *P(56, -98), pants, ow, r=10 * s)
            for sx in (-1, 1):
                self.rect(*P(sx * 32 - 28, -104), *P(sx * 32 + 28, -32), pants, ow)
                self.rect(*P(sx * 35 - 31, -36), *P(sx * 35 + 31, 0), (255, 255, 255), ow, r=12 * s)
        elif dress:
            for sx in (-1, 1):
                k = sx * sw * 30
                lift = max(0.0, sx * math.cos(walk)) * 14 if walk is not None else 0
                self.limb(P(sx * 30, -140), P(sx * 30 + k, -34 - lift), s, 14)
                self.rect(*P(sx * 34 - 30 + k, -38 - lift), *P(sx * 34 + 30 + k, -lift), (60, 50, 50), ow, r=14 * s)
        elif walk is not None:   # natural walk: two legs swinging from the hips
            self.rect(*P(-55, -330), *P(55, -250), pants, ow, r=8 * s)
            for sx in (-1, 1):
                k = sx * sw * 60
                lift = max(0.0, sx * math.cos(walk)) * 22
                hip, foot = P(sx * 27, -270), P(sx * 27 + k, -26 - lift)
                self.line([hip, foot], OUT, 62 * s); self.line([hip, foot], pants, 50 * s)
                self.rect(foot[0] - 36 * s, foot[1] - 4 * s, foot[0] + 36 * s, foot[1] + 26 * s, (255, 255, 255), ow, r=10 * s)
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
        if walk is not None and arms in ("down", "think", "point", "wave"):
            hx_, hy__ = hands[-1]; hands = dict(hands); hands[-1] = (hx_ + sw * 50, hy__)
            if arms == "down":
                hx_, hy__ = hands[1]; hands[1] = (hx_ - sw * 50, hy__)
        if arms == "up":
            j = math.sin(t * 9) * 22
            hands = {-1: (-185, -850 + j), 1: (185, -850 - j)}
        front, hung = [], []
        lifted = {}   # side -> (pivot, direction) for arms that leave the hanging sleeve: they get a turned sleeve
        for sx in (-1, 1):
            hx, hy_ = hands[sx]
            hang = arms in ("down", "bags") or (arms in ("think", "point", "wave") and sx == -1)
            sh = (sx * 90, Y(-492)) if hang else (sx * 88, Y(-525))
            if not hang and not (arms in ("phone", "think") and (arms == "phone" or sx == 1)):
                sh = (sx * 82, Y(-528))
                if arms in ("up", "point", "wave"):   # a straight arm keeps the same length as a hanging one
                    ddx, ddy = hx - sh[0], Y(hy_) - sh[1]; dd = math.hypot(ddx, ddy) or 1
                    hx, hy_ = sh[0] + ddx / dd * 275, sh[1] + ddy / dd * 275 - dy
                jx, jy = (sx * 150, Y(-415)) if arms == "hips" else (hx, Y(hy_))
                dx, dy_ = jx - sh[0], jy - sh[1]; dl = math.hypot(dx, dy_) or 1
                lifted[sx] = (sh, (dx / dl, dy_ / dl))
            if arms in ("phone", "think") and (arms == "phone" or sx == 1):
                el = (sx * 100, Y(-370))
                self.limb(P(*sh), P(*el), s, aw, ac)
                front.append((el, (hx, Y(hy_))))
            elif arms == "hips":
                el = (sx * 150, Y(-415))
                pts = [P(*sh), P(*el), P(hx, Y(hy_))]   # one bent line: outline first, then fill = clean elbow
                self.line(pts, OUT, (aw + 13) * s); self.line(pts, ac, aw * s)
                self.ell(*P(hx, Y(hy_)), 20 * s, 20 * s, SKIN, ow)
            else:
                self.limb(P(*sh), P(hx, Y(hy_)), s, aw, ac)
                self.ell(*P(hx, Y(hy_)), 20 * s, 20 * s, SKIN, ow)
                hung.append((sh, (hx, Y(hy_))))
        # shirt: narrow straight torso, rounded sloping shoulders, short sleeves; clear gap under the arms
        def side(sx):   # one side of the shirt, collar -> hem; a lifted arm's side has no hanging sleeve
            pts = [(30, -578), (55, -574), (80, -562), (95, -546), (102, -528), (106, -505), (107, -474), (72, -470), (68, -462), (68, -321)] \
                if sx not in lifted else [(30, -578), (55, -574), (76, -563), (86, -546), (82, -518), (71, -482), (68, -462), (68, -321)]
            return [P(sx * x, Y(y)) for x, y in pts]
        self.poly(side(1) + side(-1)[::-1], shirt, ow)
        def sleeves(col):
            for sx in (-1, 1):
                if sx in lifted:   # a short sleeve turned along the raised arm
                    (px0, py0), (ux, uy) = lifted[sx]
                    nx, ny = -uy, ux
                    L0, L1, hw = -6, 70, 25
                    q = [(px0 + ux * L0 + nx * hw, py0 + uy * L0 + ny * hw), (px0 + ux * L1 + nx * hw * 0.92, py0 + uy * L1 + ny * hw * 0.92),
                         (px0 + ux * L1 - nx * hw * 0.92, py0 + uy * L1 - ny * hw * 0.92), (px0 + ux * L0 - nx * hw, py0 + uy * L0 - ny * hw)]
                    self.poly([P(*v) for v in q], col, ow)
                    self.ell(*P(px0, py0), 25 * s, 25 * s, col)
                    self.line([P(*q[1]), P(*q[2])], OUT, ow)
                    self.line([P(*q[0]), P(*q[1])], OUT, ow); self.line([P(*q[2]), P(*q[3])], OUT, ow * 0.6)
                else:
                    self.line([P(sx * 72, Y(-470)), P(sx * 68, Y(-505))], OUT, ow * 0.8)
        if not dress: sleeves(shirt)
        self.d.arc([c * SS for c in (*P(-30, Y(-598)), *P(30, Y(-562)))], start=20, end=160, fill=OUT, width=int(ow * 0.8 * SS))
        if dress:
            def dside(sx):
                pts = [(80, -562), (102, -528), (107, -474), (72, -470), (105, -130)] if sx not in lifted else \
                      [(76, -563), (86, -546), (82, -518), (71, -482), (105, -130)]
                return [P(sx * x, Y(y)) for x, y in pts]
            self.poly(dside(1) + dside(-1)[::-1], dress, ow)
            sleeves(dress)
        if chapan:
            if suit:   # a jacket to the hips: lapels, two buttons, a pocket square
                dk = tuple(int(v * .72) for v in chapan)
                for sx in (-1, 1):
                    self.poly([P(sx * 26, Y(-580)), P(sx * 55, Y(-576)), P(sx * 86, Y(-562)), P(sx * 100, Y(-540)), P(sx * 103, Y(-470)), P(sx * 82, Y(-455)), P(sx * 82, Y(-300)), P(sx * 10, Y(-292)), P(0, Y(-420))], chapan, ow)
                    self.poly([P(sx * 26, Y(-580)), P(sx * 52, Y(-548)), P(sx * 40, Y(-520)), P(sx * 46, Y(-508)), P(0, Y(-420))], dk, ow * .7)
                [self.ell(*P(0, Y(y)), 6 * s, 6 * s, (226, 190, 100), ow * .4) for y in (-398, -352)]
                self.poly([P(48, Y(-486)), P(74, Y(-486)), P(68, Y(-502)), P(58, Y(-496)), P(52, Y(-504))], (250, 250, 250), ow * .5)
            for sx in (-1, 1) if not suit else ():
                self.poly([P(sx * 14, Y(-578)), P(sx * 55, Y(-576)), P(sx * 86, Y(-562)), P(sx * 100, Y(-540)),
                           P(sx * 104, Y(-470)), P(sx * 112, Y(-170)), P(sx * 16, Y(-170)), P(sx * 16, Y(-470))], chapan, ow)
                self.line([P(sx * 22, Y(-570)), P(sx * 22, Y(-176))], (230, 180, 40), 7 * s)
                self.line([P(sx * 20, Y(-182)), P(sx * 106, Y(-182))], (230, 180, 40), 7 * s)
            for a_, h_ in hung:   # long sleeves stay in front of the robe
                self.limb(P(*a_), P(*h_), s, aw, ac)
                self.ell(*P(*h_), 20 * s, 20 * s, SKIN, ow)
        if tie:
            self.poly([P(0, Y(-572)), P(14, Y(-555)), P(8, Y(-420 if not suit else -450)), P(0, Y(-400 if not suit else -432)), P(-8, Y(-420 if not suit else -450)), P(-14, Y(-555))], (40, 40, 60) if not suit else (176, 34, 48), ow * 0.6)
        y0 = Y(-500) if ornament and not dress and not tie else -99999
        if y0 > -9999:
            ww = int(7 * s * SS)
            self.d.arc([c * SS for c in (*P(-30, y0 - 13), *P(0, y0 + 15))], start=180, end=360, fill=YEL, width=ww)
            self.d.arc([c * SS for c in (*P(0, y0 - 13), *P(30, y0 + 15))], start=180, end=360, fill=YEL, width=ww)
            self.line([P(-30, y0 + 1), P(-27, y0 + 10)], YEL, 7 * s); self.line([P(30, y0 + 1), P(27, y0 + 10)], YEL, 7 * s)
            self.line([P(0, y0 + 1), P(0, y0 + 28)], YEL, 7 * s)
        for el, hd in front:   # forearms that cross in front of the body
            self.limb(P(*el), P(*hd), s, aw, ac)
            self.ell(*P(*el), aw * 0.5 * s, aw * 0.5 * s, ac)   # smooth elbow joint
            self.ell(*P(*hd), 20 * s, 20 * s, SKIN, ow)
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
        ey = hy - 6
        SKD, BROW, IRIS = (226, 162, 118), (55, 40, 32), (96, 60, 34)
        # semi-realistic face (approved 2026-12-19): ear lines, light blush, nose on every face
        for sx in (-1, 1):
            self.d.arc([c * SS for c in (*P(sx * 112 - 9, hy + 2), *P(sx * 112 + 9, hy + 24))],
                       start=90 if sx < 0 else 270, end=270 if sx < 0 else 90, fill=SKD, width=int(4 * s * SS))
        for x in (-70, 70):
            self.ell(*P(x, hy + 36), 15 * s, 7 * s, (246, 184, 160))
        self.poly([P(8, hy + 12), P(15, hy + 29), P(6, hy + 33)], SKD)
        self.line([P(6, hy + 10), P(14, hy + 27), P(10, hy + 32), P(0, hy + 32)], OUT, ow * 0.6)
        def brow(x, lift=0, sad=False):
            if sad:   # inner ends raised
                k = 1 if x < 0 else -1
                self.poly([P(x - 26 * k, ey - 16), P(x + 24 * k, ey - 32), P(x + 26 * k, ey - 25), P(x - 26 * k, ey - 10)], BROW)
            elif x < 0:
                self.poly([P(x - 28, ey - 24 - lift), P(x + 24, ey - 30 - lift), P(x + 26, ey - 22 - lift), P(x - 26, ey - 18 - lift)], BROW)
            else:
                self.poly([P(x - 26, ey - 30 - lift), P(x + 28, ey - 26 - lift), P(x + 26, ey - 20 - lift), P(x - 24, ey - 22 - lift)], BROW)
        _T = STATE.get("T", 0.0)
        blink = ((_T + (fx % 97) * 0.037) % 3.9) < 0.13
        def eye(x, ry=13, rx=23, lid=False, px=0, py=0):
            if blink:
                self.d.arc([c * SS for c in (*P(x - 20, ey - 10), *P(x + 20, ey + 10))], start=20, end=160, fill=OUT, width=int(ow * SS))
                return
            self.ell(*P(x, ey), rx * s, ry * s, (255, 255, 255), ow * 0.7)
            ir = min(11, ry - 1)
            ix, iy = x + px, ey + (3 if lid else 0) + py
            self.ell(*P(ix, iy), ir * s, ir * s, IRIS)
            self.ell(*P(ix, iy), ir * 0.5 * s, ir * 0.5 * s, OUT)
            self.ell(*P(ix + 4, iy - 4), 3 * s, 3 * s, (255, 255, 255))
            if lid:   # half-closed upper lid = the "cool" look
                self.d.chord([c * SS for c in (*P(x - 25, ey - 17), *P(x + 25, ey + 9))], start=180, end=360, fill=SKIN)
                self.line([P(x - 24, ey - 4), P(x + 24, ey - 4)], OUT, ow * 1.15)
        if face == "pain":   # squeezed eyes, raised inner brows, grimace with teeth, tears
            brow(-40, sad=True); brow(40, sad=True)
            for x, k in ((-40, 1), (40, -1)):
                self.line([P(x - 18 * k, ey - 12), P(x + 14 * k, ey), P(x - 18 * k, ey + 12)], OUT, ow * 1.2)
            self.rect(*P(-36, hy + 40), *P(36, hy + 74), (150, 40, 50), ow, r=14 * s)
            self.rect(*P(-30, hy + 44), *P(30, hy + 54), (255, 255, 255), 0, r=4 * s)
            self.rect(*P(-30, hy + 61), *P(30, hy + 70), (255, 255, 255), 0, r=4 * s)
            for x in (-62, 62):
                k = (t * 1.6 + (0.5 if x > 0 else 0)) % 1.0
                self.ell(*P(x, ey + 22 + k * 60), 8 * s, 12 * s, (120, 190, 250), ow * 0.5)
        elif face == "cry":
            brow(-40, sad=True); brow(40, sad=True)
            for x in (-40, 40):
                eye(x, ry=15, rx=22, py=4)
                self.line([P(x - 22, ey + 14), P(x + 22, ey + 14)], (120, 190, 250), ow * 1.2)
            self.d.arc([c * SS for c in (*P(-26, hy + 52), *P(26, hy + 84))], start=200, end=340, fill=OUT, width=int(ow * SS))
            for x in (-58, 58):
                k = (t * 1.2 + (0.4 if x > 0 else 0)) % 1.0
                self.ell(*P(x, ey + 24 + k * 70), 9 * s, 13 * s, (120, 190, 250), ow * 0.5)
        elif face == "scared":
            brow(-40, sad=True); brow(40, sad=True)
            for x in (-40, 40):
                if blink: eye(x)
                else:
                    self.ell(*P(x, ey), 24 * s, 20 * s, (255, 255, 255), ow * 0.7)
                    self.ell(*P(x, ey + 2), 5 * s, 5 * s, OUT)
            self.line([P(-26, hy + 60), P(-13, hy + 54), P(0, hy + 60), P(13, hy + 54), P(26, hy + 60)], OUT, ow)
            self.ell(*P(78, hy - 52), 10 * s, 15 * s, (150, 210, 250), ow * 0.5)
        elif face == "angry":
            for x in (-40, 40):
                eye(x, ry=12, rx=22)
            for x, k in ((-40, 1), (40, -1)):   # inner ends pulled down
                self.poly([P(x - 26 * k, ey - 34), P(x + 24 * k, ey - 18), P(x + 22 * k, ey - 11), P(x - 26 * k, ey - 26)], BROW)
            self.d.arc([c * SS for c in (*P(-24, hy + 56), *P(24, hy + 80))], start=200, end=340, fill=OUT, width=int(ow * SS))
        if face == "cool":
            for x in (-40, 40):
                eye(x, lid=True, px=lx * 5)
            brow(-40, -2); brow(40, 0)
            self.line([P(-26, hy + 52), P(-6, hy + 57), P(14, hy + 55), P(30, hy + 44)], OUT, ow)
            self.d.arc([c * SS for c in (*P(-10, hy + 58), *P(12, hy + 70))], start=20, end=160, fill=SKD, width=int(4 * s * SS))
        elif face in ("smile", "surprised", "think", "sad"):
            big = face == "surprised"
            for x in (-40, 40):
                px_, py_ = (6, -5) if face == "think" else (lx * 6, ly * 4)
                eye(x, ry=19 if big else 15, rx=24 if big else 22, px=px_, py=py_)
            if face == "sad":
                brow(-40, sad=True); brow(40, sad=True)
            elif face == "think":
                brow(-40, 0); brow(40, 9)
            else:
                brow(-40, 12 if big else 5); brow(40, 12 if big else 5)
        elif face in ("happy", "sleep", "dream"):
            brow(-40, 6 if face == "happy" else 0); brow(40, 6 if face == "happy" else 0)
        if face in ("smile", "dream"):
            self.d.arc([c * SS for c in (*P(-30, hy + 14), *P(30, hy + 62))], start=20, end=160, fill=OUT, width=int(ow * SS))
        elif face == "surprised":
            self.ell(*P(0, hy + 58), 15 * s, 18 * s, (150, 40, 50), ow)
        elif face == "think":
            self.line([P(-14, hy + 56), P(22, hy + 50)], OUT, ow)
        elif face == "sad":
            self.d.arc([c * SS for c in (*P(-26, hy + 52), *P(26, hy + 84))], start=200, end=340, fill=OUT, width=int(ow * SS))
        elif face in ("happy", "sleep", "dream"):
            for x in (-40, 40):
                if face == "happy":
                    self.d.arc([c * SS for c in (*P(x - 18, ey - 12), *P(x + 18, ey + 14))], start=200, end=340, fill=OUT, width=int(ow * SS))
                else:
                    self.d.arc([c * SS for c in (*P(x - 16, ey - 16), *P(x + 16, ey + 8))], start=20, end=160, fill=OUT, width=int(ow * SS))
            if face == "happy":
                self.d.chord([c * SS for c in (*P(-38, hy + 14), *P(38, hy + 80))], start=0, end=180, fill=(190, 50, 60),
                             outline=OUT, width=int(ow * SS))
                for x in (-70, 70):
                    self.ell(*P(x, hy + 34), 17 * s, 10 * s, (245, 160, 160))
        if beard:
            bc = beard if isinstance(beard, tuple) else (235, 235, 235)
            self.poly([P(-96, hy + 30), P(-70, hy + 60), P(-30, hy + 78), P(30, hy + 78), P(70, hy + 60), P(96, hy + 30),
                       P(88, hy + 110), P(50, hy + 165), P(0, hy + 190), P(-50, hy + 165), P(-88, hy + 110)], bc, ow)
            self.poly([P(-50, hy + 52), P(-10, hy + 36), P(0, hy + 44), P(10, hy + 36), P(50, hy + 52), P(30, hy + 64),
                       P(0, hy + 56), P(-30, hy + 64)], bc, ow * 0.8)
        if talk > 0.08:   # lip-sync: open mouth driven by the voice level
            if not beard:
                self.ell(*P(0, hy + 54), 38 * s, 21 * s, (75, 72, 78) if soot else SKIN)
            self.ell(*P(0, hy + 54), (16 + 6 * talk) * s, (4 + 17 * talk) * s, (150, 40, 50), ow * 0.8)
            if talk > 0.4:
                self.ell(*P(0, hy + 54 + (2 + 10 * talk)), 9 * s, 4 * s, (235, 120, 120))
        if mustache:
            self.poly([P(-38, hy + 44), P(-8, hy + 32), P(0, hy + 38), P(8, hy + 32), P(38, hy + 44), P(22, hy + 52), P(0, hy + 46), P(-22, hy + 52)], mustache, ow * 0.8)
        if glasses:
            for x in (-38, 38):
                self.d.ellipse([c * SS for c in (*P(x - 26, ey - 24), *P(x + 26, ey + 24))], outline=OUT, width=int(ow * 1.2 * SS))
            self.line([P(-12, ey), P(12, ey)], OUT, ow)
        if scarf:
            sc_, dc_ = (scarf if isinstance(scarf, tuple) else ((205, 60, 55), (255, 255, 255)))
            self.d.chord([c * SS for c in (*P(-120, hy - 128), *P(120, hy + 40))], start=180, end=360, fill=sc_,
                         outline=OUT, width=int(ow * SS))
            for (x, y) in [(-60, -85), (0, -110), (60, -85), (-95, -50), (95, -50), (-25, -60), (35, -62)]:
                self.ell(*P(x, hy + y), 7 * s, 7 * s, dc_)
            return
        if not cap:
            self.d.chord([c * SS for c in (*P(-114, hy - 118), *P(114, hy + 40))], start=180, end=360, fill=hair,
                         outline=OUT, width=int(ow * SS))
            self.poly([P(-110, hy - 40), P(-40, hy - 70), P(40, hy - 76), P(110, hy - 40), P(112, hy - 50), P(0, hy - 120), P(-112, hy - 50)], hair)
            if wild_hair:
                for k in range(11):
                    a = math.pi * (0.95 + k * 0.11)
                    cx_, cy_ = math.cos(a) * 125, hy - 30 + math.sin(a) * 105
                    self.ell(*P(cx_, cy_), 34 * s, 26 * s, wild_hair, ow * 0.8)
                for sx in (-1, 1):
                    self.ell(*P(sx * 128, hy + 10), 26 * s, 40 * s, wild_hair, ow * 0.8)
                self.d.chord([c * SS for c in (*P(-114, hy - 118), *P(114, hy + 40))], start=180, end=360, fill=hair)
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

    def soft_shadow(self, x, y, rx, ry, a=70):
        box = [int((x - rx) * SS), int((y - ry) * SS), int((x + rx) * SS), int((y + ry) * SS)]
        W_, H_ = self.img.size
        box = [max(0, box[0]), max(0, box[1]), min(W_, box[2]), min(H_, box[3])]
        if box[2] <= box[0] or box[3] <= box[1]: return
        reg = self.img.crop(box)
        m = Image.new('L', reg.size, 0)
        ImageDraw.Draw(m).ellipse([int((x - rx) * SS) - box[0], int((y - ry) * SS) - box[1], int((x + rx) * SS) - box[0], int((y + ry) * SS) - box[1]], fill=a)
        reg.paste((20, 20, 30), (0, 0), m)
        self.img.paste(reg, box[:2])
    def aibek_rot(self, cx, cy, s, angle, t=0.0, **kw):
        """Draw Aibek rotated by `angle` degrees (CCW) around his body centre placed at (cx, cy)."""
        tmp = Canvas((0, 0, 0, 0), size=(1000, 1000), mode="RGBA")
        tmp.aibek(500, 500 + 430 * s, s, t, **kw)
        im = tmp.img.rotate(angle, resample=Image.BICUBIC)
        self.img.paste(im, (int((cx - 500) * SS), int((cy - 500) * SS)), im)
        self.d = ImageDraw.Draw(self.img)
