---
name: "qiyallab-aibek"
description: "Use when making any ҚиялLab video, TikTok/Shorts part, scene or picture with Айбек or other ҚиялLab characters."
---

# ҚиялLab: Айбек and the channel's drawing style

ҚиялLab (@qiyal_lab2d) is a Kazakh-language 2D "Егер сен ... ше?" animation channel. The main character **Айбек** must look **exactly the same in every video**. Never redesign him, never change his body or clothes. Other characters share his body style but must NOT be identical to him.

## STRICT CHARACTER CONSISTENCY RULE (the user's rule, highest priority)
- The user's approved image of Айбек (the Shorts frame «Әр секунд 1 теңге тапсаң?» — Айбек standing next to the big «1» coin) is the MASTER CHARACTER REFERENCE for his build, clothes, cap and colours. Every scene, frame and video uses exactly this design.
- UPDATE approved by the user on 2026-12-19 (from the video «Егер сен өте ақылды болсаң ше?» on): thicker arms and a semi-realistic face. This is now part of the fixed design; the kit below already draws it. Only the user can approve such a change.
- Never redesign, replace or reinterpret him. Never change his face, clothes, hairstyle, accessories, body proportions, head size, height or silhouette; never make him taller, shorter, wider, thinner, older or younger.
- Keep the same cartoon style, outlines and colours in close-ups, wide shots, side views, back views and every pose.
- Only facial expression, body position, gestures and movement may change, and only when the scene needs it.
- Before each new scene, check Айбек against the master reference. Character consistency ranks above visual creativity: never trade his identity for artistic variation.
- In code: always draw him with `c.aibek(...)` / `c.aibek_rot(...)` from the kit below with the default design arguments (do not pass shirt/pants/cap/hair/ornament overrides for Айбек); only scale, position, face, arms, pose and look change.

## Айбек — fixed design (do not change)
- SLIM build exactly as in the master reference (user-approved, measured from it): ~830 design units tall incl. cap; big round head with ears sitting right on the collar (no visible neck); NARROW straight torso, clearly narrower than the head (about 0.6 of head width), with rounded sloping shoulders; short sleeves; skin-coloured arms of medium thickness (approved 2026-12-19: limb width 20, hands radius 20) that come out from INSIDE the sleeve openings — never past the sleeve's outer edge — hanging down slightly away from the body so there is a clear open gap (armpit gap) between each arm and the torso; arms never stick to the body; bent arms are drawn as one bent line so the elbow stays clean; round hands a bit below the shirt hem; thin straight navy legs with a centre seam; bold dark outlines. Never make him wider or give him broad shoulders.
- Yellow baseball cap (#FEBE14, underside/seam #EC9E00) with a seam line, a button on top and a curved brim pointing to the viewer's right; a little dark hair fringe on the left under the cap.
- Deep teal short-sleeved T-shirt (#098E95) with a round collar line and a small yellow ram-horn (қошқар мүйіз) ornament on the chest, shaped like the ♈ sign (two curls joined at the top, short stem down).
- Dark navy-blue straight trousers (#2A3B57), white sneakers, skin #F6C59A. Use exactly these colours (sampled from the master reference).
- Semi-realistic face (approved 2026-12-19), still flat 2D with outlines: white eyes with brown irises, dark pupils and a small white highlight; thick eyebrows tapering at the ends; a small nose line with a flat shadow; a light flat blush on the cheeks; inner ear lines.
- DEFAULT face = "cool" (the user's approved look): half-closed eyes (upper lid covers the top of the iris, thick lid line), thick eyebrows, a confident smirk raised on the right with a small lower-lip line. Use it whenever no special emotion is needed. Other faces for emotions: smile, happy (closed eyes, open mouth, pink cheeks), surprised, think, sad, sleep.
- Dark outline (#2B2B2B) on everything, flat colours, no gradients on characters.

## Other characters
- Same slim body, head and limb style as Айбек, but different hair/headwear/clothes/colours so they never look like copies.
- His mother: red headscarf with white dots worn like a cap (no hanging knot), purple short-sleeved dress to the knees, thin legs, dark shoes.
- Fixed recipes (always draw them with exactly these arguments, scale and face aside, so they look the same in every video):
  - Mother: `face="smile", scarf=True, dress=(130, 70, 160), ornament=False`
  - Office worker: `face="smile", cap=False, shirt=(245, 245, 245), tie=True, glasses=True, ornament=False, hair=(60, 45, 35)`
  - Waiter: `face="smile", cap=False, shirt=(245, 245, 245), tie=True, ornament=False, hair=(25, 25, 30)`
  - Friend (boy): `face="smile", cap=False, shirt=(240, 130, 40), ornament=False, hair=(90, 60, 40)`
  - Friend (girl): `face="smile", cap=False, dress=(70, 130, 220), ornament=False, hair=(60, 35, 25), long_hair=True`
  - Shepherd grandpa: `face="smile", cap=False, hat="skullcap", beard=True, chapan=(40, 120, 70), shirt=(245, 245, 245), ornament=False, hair=(200, 200, 200)`
  - Fisherman: `face="smile", cap=False, hat="bucket", shirt=(70, 110, 90), pants=(90, 80, 60), ornament=False, hair=(70, 50, 40)`
- A new character gets its own recipe the same way (different hair/clothes/colours from all of the above); add it to this list once the user approves it.

## Formats
- Every video in two formats: 16:9 (1920×1080) for YouTube and 9:16 (1080×1920) for TikTok / Shorts.
- Vertical scenes are drawn natively vertical — never crop a 16:9 frame.
- Characters fully visible (head, hands, feet), main character centred, important objects never cut off; wide framing.
- TikTok safe zones: keep text and characters out of the bottom ~20% (y > 1536) and the right edge (x > 930, y 900–1500). Top bar y < 180 only for the small logo.
- Layout used: logo «ҚиялLab» red pill top-left (y≈150), part tag next to it for the first 3 s, counter pill below the logo (y≈232), titles from y≈340, floor line y≈1300, subtitles at y≈1390 (white, bold, black stroke).
- Use egerSen-style devices: 3-second hook, cuts every 2–4 s, red day/place tags, big yellow numbers, speech bubbles above characters, labels next to objects, close-ups, «Комментке жаз!» ending. Speech bubbles must never cover a character's head.
- TikTok parts end with «Жалғасы — N-бөлімде!»; the last part ends with «Толық видео — YouTube-та!».

## Script and animation quality rules (the user's own rules, apply to every new script/video)
**Script**
- Hook the viewer in the first seconds; show the main "what if" premise in an intriguing way at the start.
- Develop the story step by step; never reveal everything at once.
- Every section brings a new event, problem or surprise; use humour, surprise, tension and twists where they fit.
- End every section/part with curiosity for the next one; watch that interest does not sag in the middle.

**Shots and composition**
- Never hold the same angle for long; alternate wide, medium and close-up shots.
- Close-ups for emotions; wide shots for cities, buildings, nature and big events.
- Every shot matches the narrator's words at that moment and adds new visual information; no shot just repeats the previous one.

**Characters**
- Face, clothes, body and colours stay identical in every shot (see fixed design above); emotions change with the situation.
- Movements natural and readable; the character's action matches the narration; always clear what he is doing.

**Camera and motion**
- Zoom in where needed; also use zoom-out and side/pan views.
- Background and camera move together with the character; avoid too many static frames; vary the kinds of motion.

**Sound and music**
- Music that fits each scene's mood; sound effects on interesting moments; separate accents for jokes, surprises, tension and twists.
- Narration always clear; music ducked well under the voice (roughly -18 to -22 dB below it).
- Music: use a track the user supplies (no web downloads here); otherwise tell him to add it from the YouTube/TikTok audio library. Simple SFX (whoosh, pop, ding, boom, coin) can be synthesised with numpy/ffmpeg.

**Editing**
- Smooth transitions, but do not repeat the same transition every time (mix cut, crossfade, whip/slide, zoom, flash).
- Change editing pace with the story's pace; give important moments a visual accent; cut meaningless shots.

**Final check**
- Every shot contributes to the story; quality visuals and a clear story come first; character consistency is mandatory.
- The whole video must feel like one coherent animated piece, and make the viewer want to know what happens in the next second.

## Visual production workflow (the user's permanent rule for every new video)
Act as a professional 2D cartoon production team. Never prioritise the main character at the expense of the environment: the whole world must look illustrated, harmonious, detailed and alive — one animated movie, not unrelated images.
1. **World design first** (before any scene): read the whole story, list its locations, and design one consistent cartoon world — streets, buildings, houses, neighbourhoods; cars, buses, bicycles; trees, parks, sidewalks, shops, street furniture; believable proportions and perspective; cartoon colours, natural light, soft shadows. A Kazakh-city flavour (ornament bands, Kazakh shop signs like ДӘРІХАНА / НАН / ДӘМХАНА, ту) fits the channel.
2. **One art direction** for the whole video: stylised 2D, layered depth (sky → mountains/far skyline → buildings → street → characters → foreground bushes), cinematic composition, rich detail. No photorealism, 3D CGI, flat generic or empty backgrounds; never copy another channel's artwork.
3. **Per scene, decide first**: exact location; surrounding buildings/objects; foreground, middle ground, background; light and atmosphere; what moves; camera angle; how it connects to the previous scene. Don't reuse a background unnecessarily — each story beat gets its own place.
4. **Movement**: moving cars and buses, background pedestrians, trees swaying, drifting clouds, birds, particles (leaves, steam, water), subtle camera moves, varied transitions. Never a static slideshow.
5. **Final QC before delivery**: characters consistent and fitting their surroundings; buildings, roads, vehicles well designed; consistent style; no empty, generic or inconsistent scene; bubbles never cover a face or get cut at the frame edge. Fix anything weak before delivering.

Technique that worked (video «Егер сен адамдардың ойын оқи алсаң ше?», user said it beat the previous video): a world kit (sky, clouds, skyline, mountains, panel buildings with windows/balconies/ornament band, shops with striped awnings, trees with sway, lamps, benches, flowers, cars, bus with passengers, dog, cloud-shaped thought bubbles distinct from speech bubbles); static layers per scene cached (sky RGB + scenery RGBA), dynamic objects drawn per frame; camera = crop/zoom of a wider world canvas; karaoke subtitles with the spoken word in yellow, timed from the ElevenLabs transcript's word timestamps. The ElevenLabs file host can't be downloaded from the workspace: time the video to the transcript and either mux the mp3 the user sends or tell him to place it at 0:00 in CapCut.

## Voice
- Narration: ElevenLabs voice "nur-kazakh" (voice_id zUd7njkwDnRf7HMG4g8N), Kazakh. When cutting parts from an existing video, reuse that video's own narration instead (no credits).

## How to draw (Python + Pillow, rendered by piping frames to ffmpeg)
1. Write the code block below to `qlab.py` (unchanged) and `from qlab import *`.
2. Per frame: `c = Canvas(bg)`; draw background; `c.aibek(x_feet, y_feet, scale, t, face=..., arms=...)` (scale ≈ 0.6–0.8 for a full-body vertical shot); `c.aibek_rot(cx, cy, s, -90, ...)` for flying (head to the right); `c.bubble`, `c.title`, `c.subtitle`, `c.counter`, `c.logo()`; then `c.final()`.
3. Arms: down, up, think, phone, point, wave, shrug, hips, bags. Poses: stand, sit. Extra kwargs for other characters: cap=False, hair, shirt, pants, dress, scarf (mother), tie, glasses, ornament=False, soot, long_hair, beard (True or a colour), hat ("skullcap" / "bucket", with cap=False), chapan (robe colour, long sleeves).
4. Render: stream `frame(i/30).tobytes()` to `ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p`, then add audio with `-c:v copy`. Check full-size stills of the busiest moments before the full render.

```python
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
              hair=(70, 50, 40), ornament=True, soot=False, long_hair=False, beard=False, hat=None, chapan=None):
        """Slim Aibek (master reference build); feet at (fx, fy); s = px per unit (≈830 units tall incl. cap)."""
        def P(x, y): return (fx + x * s, fy + y * s)
        if dress: shirt = dress   # no teal showing at the collar of a dress
        ac, aw = (chapan, 22) if chapan else (SKIN, 20)   # arm colour/width (approved thicker arms) (chapan = long sleeves)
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
                self.limb(P(sx * 30, -140), P(sx * 30, -34), s, 14)
                self.rect(*P(sx * 34 - 30, -38), *P(sx * 34 + 30, 0), (60, 50, 50), ow, r=14 * s)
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
        front, hung = [], []
        for sx in (-1, 1):
            hx, hy_ = hands[sx]
            hang = arms in ("down", "bags") or (arms in ("think", "point", "wave") and sx == -1)
            sh = (sx * 90, Y(-492)) if hang else (sx * 88, Y(-525))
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
                self.ell(*P(*h_), 20 * s, 20 * s, SKIN, ow)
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
        def eye(x, ry=13, rx=23, lid=False, px=0, py=0):
            self.ell(*P(x, ey), rx * s, ry * s, (255, 255, 255), ow * 0.7)
            ir = min(11, ry - 1)
            ix, iy = x + px, ey + (3 if lid else 0) + py
            self.ell(*P(ix, iy), ir * s, ir * s, IRIS)
            self.ell(*P(ix, iy), ir * 0.5 * s, ir * 0.5 * s, OUT)
            self.ell(*P(ix + 4, iy - 4), 3 * s, 3 * s, (255, 255, 255))
            if lid:   # half-closed upper lid = the "cool" look
                self.d.chord([c * SS for c in (*P(x - 25, ey - 17), *P(x + 25, ey + 9))], start=180, end=360, fill=SKIN)
                self.line([P(x - 24, ey - 4), P(x + 24, ey - 4)], OUT, ow * 1.15)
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
        elif face in ("happy", "sleep"):
            brow(-40, 6 if face == "happy" else 0); brow(40, 6 if face == "happy" else 0)
        if face == "smile":
            self.d.arc([c * SS for c in (*P(-30, hy + 14), *P(30, hy + 62))], start=20, end=160, fill=OUT, width=int(ow * SS))
        elif face == "surprised":
            self.ell(*P(0, hy + 58), 15 * s, 18 * s, (150, 40, 50), ow)
        elif face == "think":
            self.line([P(-14, hy + 56), P(22, hy + 50)], OUT, ow)
        elif face == "sad":
            self.d.arc([c * SS for c in (*P(-26, hy + 52), *P(26, hy + 84))], start=200, end=340, fill=OUT, width=int(ow * SS))
        elif face in ("happy", "sleep"):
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
```