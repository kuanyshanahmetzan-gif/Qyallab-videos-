"""Shot-based 16:9 renderer: camera, transitions, karaoke subtitles, parallel ffmpeg render."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
from qlab import *   # noqa

TL = json.load(open(D + 'timeline.json'))
LINES = TL['lines']
MOUTH = json.load(open(D + 'mouth.json'))
import qlab as Q
ROLE = {}
def set_state(T):
    cur = None
    for l in LINES:
        if l['start'] <= T < l['end']:
            cur = l
    st = Q.STATE
    st['T'] = T
    if cur is None:
        st['role'] = None; return
    role = cur.get('role')
    st['role'] = role; st['text'] = cur['text']; st['t0'] = cur['start']; st['bubble'] = cur.get('bubble', True)
    i = int(T * 30)
    v = MOUTH[i] if i < len(MOUTH) else 0.0
    st['talk'] = 0.0 if v < 0.12 else min(1.0, v * 1.3)
FV = "/home/user/Qyallab-videos-/public/fonts/Montserrat-Variable.ttf"
_f1 = {}
def f1(size, wt=800):
    k = (size, wt)
    if k not in _f1:
        f = ImageFont.truetype(FV, size); f.set_variation_by_axes([wt]); _f1[k] = f
    return _f1[k]


class Shot:
    def __init__(self, start, end, fn, cam=None, trans='cut', tdur=0.35, subs=True):
        self.start, self.end, self.fn, self.cam, self.trans, self.tdur, self.subs = start, end, fn, cam, trans, tdur, subs
    def render(self, T):
        c = Canvas((0, 0, 0))
        t = T - self.start
        Q.STATE['T'] = T
        import world
        world.HEADS.clear(); world.FROZEN.clear(); world.OVR.clear()
        self.fn(c, t, self)
        self._tagged = draw_tags(c, T)
        world.draw_bubbles(c)
        z, cx, cy = self.cam(t, self) if self.cam else (1.0, 960, 540)
        return cam_final(c, z, cx, cy)
    @property
    def dur(self): return self.end - self.start


def cam_final(c, z=1.0, cx=960, cy=540):
    if z <= 1.001:
        return c.img.resize((W, H), Image.LANCZOS)
    w, h = W / z, H / z
    x0 = clamp(cx - w / 2, 0, W - w); y0 = clamp(cy - h / 2, 0, H - h)
    return c.img.resize((W, H), Image.LANCZOS, box=(x0 * SS, y0 * SS, (x0 + w) * SS, (y0 + h) * SS))


# --- camera helpers --------------------------------------------------------
def push(z0, z1, cx0=960, cy0=540, cx1=None, cy1=None):
    cx1 = cx0 if cx1 is None else cx1; cy1 = cy0 if cy1 is None else cy1
    def f(t, s):
        k = ease(t / max(0.01, s.dur))
        return lerp(z0, z1, k), lerp(cx0, cx1, k), lerp(cy0, cy1, k)
    return f
def still(z=1.0, cx=960, cy=540):
    return lambda t, s: (z, cx, cy)
def shake(base, amp=8, freq=31):
    def f(t, s):
        z, cx, cy = base(t, s)
        return z, cx + math.sin(t * freq) * amp, cy + math.cos(t * freq * 1.3) * amp
    return f


# --- overlays (drawn at 1x after the camera) --------------------------------
def words_of(line):
    """approximate per-word times inside a line span (by character weight)."""
    ws = line['text'].split()
    if line.get('words') and len(line['words']) == len(ws):
        return [(w, a, b) for w, (a, b) in zip(ws, line['words'])]
    a, b = line['start'], line['end']
    b = a + (b - a) * 0.97
    wt = [len(w) + 2 + (6 if w.endswith('...') else 0) + (2 if w[-1] in '.,!?:' else 0) for w in ws]
    tot = sum(wt); out = []; acc = a
    for w, x in zip(ws, wt):
        d = (b - a) * x / tot; out.append((w, acc, acc + d)); acc += d
    return out

WHO_COL = {'nur': (255, 255, 255)}
def subtitle(im, T):
    cur = None
    for l in LINES:
        if l['start'] - 0.05 <= T < l['end'] + 0.1:
            cur = l
    if not cur: return
    words = words_of(cur)
    # split into chunks of up to ~7 words / 42 chars; show the chunk holding the current word
    chunks, ch = [], []
    for w in words:
        if ch and (len(ch) >= 7 or sum(len(x[0]) + 1 for x in ch) + len(w[0]) > 42):
            chunks.append(ch); ch = []
        ch.append(w)
        if w[0][-1] in '.!?' and len(ch) >= 3:
            chunks.append(ch); ch = []
    if ch: chunks.append(ch)
    show = chunks[-1]
    for ch in chunks:
        if T < ch[-1][2]:
            show = ch; break
    d = ImageDraw.Draw(im)
    f = f1(50, 850)
    sp = d.textlength(' ', font=f)
    tw = sum(d.textlength(w[0], font=f) for w in show) + sp * (len(show) - 1)
    x = 960 - tw / 2; y = 975
    for w, a, b in show:
        col = (255, 214, 40) if a <= T < b + 0.05 else (255, 255, 255)
        d.text((x, y), w, font=f, fill=col, anchor='lm', stroke_width=7, stroke_fill=(20, 20, 20))
        x += d.textlength(w, font=f) + sp

def logo(im):
    d = ImageDraw.Draw(im)
    f = f1(28, 900); s = "ҚиялLab"; w = d.textlength(s, font=f) + 30
    d.rounded_rectangle((36, 30, 36 + w, 72), 16, fill=(225, 70, 70), outline=(43, 43, 43), width=3)
    d.text((36 + w / 2, 51), s, font=f, fill=(255, 255, 255), anchor='mm')

def pill(im, text, x, y, fill=(30, 30, 40), col=(255, 255, 255), size=34, anchor='lm'):
    d = ImageDraw.Draw(im); f = f1(size, 900)
    w = d.textlength(text, font=f) + 40; h = size * 1.6
    x0 = x if anchor == 'lm' else x - w if anchor == 'rm' else x - w / 2
    d.rounded_rectangle((x0, y - h / 2, x0 + w, y + h / 2), h / 2, fill=fill, outline=(43, 43, 43), width=4)
    d.text((x0 + w / 2, y), text, font=f, fill=col, anchor='mm')

TIMERS = []   # (start, end, text)
def timer(im, T):
    for a, b, s in TIMERS:
        if a <= T < b:
            pill(im, s, 960, 51, fill=(200, 40, 40), size=30, anchor='mm')

HUDS = []   # dict(name, pts=[(t, value)], on=[(a, b)], y, fill): live air-balance pills, top-right
def fmt(v):
    return f"{int(round(v)):,}".replace(',', ' ')
def hud_val(h, T):
    pts = h['pts']; j = max([k for k, (t, _) in enumerate(pts) if t <= T] or [0])
    v1 = pts[j][1]; v0 = pts[j - 1][1] if j > 0 else v1; k = clamp((T - pts[j][0]) / 0.5) if T >= pts[j][0] else 1.0
    return v0 + (v1 - v0) * ease(k), v0, v1, pts[j][0], j
# air balance of every other character (₸)
BAL = {"mama": 860, "aje": 640, "dauren": 1240, "erlan": 310, "ata": 520, "agai": 600, "teacher": 730, "adman": 5400,
       "seller": 910, "bai": 999000, "bai2": 750000, "expert": 2600, "phone": 1500}
def _bal(role, k, T):
    if role in BAL: base = BAL[role]
    else:
        import zlib
        base = 150 + (zlib.crc32(f"{role}{k}".encode()) % 140) * 10   # 150 … 1540, fixed per extra
    return base
def _tag(c, x, top, s, T, v, fill, dv=0, du=0.0, side=False, low=False):
    size = 44 * max(0.55, min(1.1, s * 1.2))
    txt = f"{fmt(v)} ₸"; w = c.tw(txt, size, FB) + size * 1.3; hh = size * 1.55
    if side:   # beside the head, on the side away from the nearest other character
        import world as _w
        others = [hx for hx, _, _, _ in _w.HEADS if abs(hx - x) > 1]
        near = min(others, key=lambda o: abs(o - x)) if others else (0 if x > 960 else 1920)
        d = 1 if near < x else -1
        lo_, hi_ = _w.VWIN if _w.VWIN else (0, 1920)
        if not (lo_ + 20 < x + d * (150 * s + w) < hi_ - 20): d = -d
        cx, cy = x + d * (150 * s + w / 2), top + 120 * s
    else:
        cx, cy = x, max(40 + hh / 2, top - 30 * s - hh / 2)
    import world as _w
    lo, hi = _w.VWIN if _w.VWIN else (0, 1920)
    cx = clamp(cx, lo + w / 2 + 20, hi - w / 2 - 20)
    if low and int(T * 3) % 2 == 0: fill = (200, 40, 40)
    c.rect(cx - w / 2, cy - hh / 2, cx + w / 2, cy + hh / 2, fill, 4 * max(0.6, min(1, s * 1.2)), r=hh / 2)
    c.text(cx, cy, txt, size, fill=(255, 255, 255), path=FB)
    if not side: c.poly([(cx - 10 * size / 44, cy + hh / 2 - 2), (cx + 10 * size / 44, cy + hh / 2 - 2), (cx, cy + hh / 2 + 12 * size / 44)], fill, 3)
    if dv and 0 <= du < 1.3:
        u = du / 1.3
        c.text(cx + w / 2 + 20 + c.tw(fmt(abs(dv)), size * 1.2, FB) / 2 + 10, cy - 30 * u, ('+' if dv > 0 else '−') + fmt(abs(dv)), size * 1.2,
               fill=(90, 230, 120) if dv > 0 else (255, 80, 80), stroke=5, path=FB)
def draw_tags(c, T):
    """an air-balance tag right above the head of EVERY character in the frame (world coordinates, before the camera)."""
    import world
    hudby = {h.get('role'): h for h in HUDS if h.get('role')}
    done, seen = set(), {}
    for x, top, s, r in world.HEADS:
        k = seen.get(r, 0); seen[r] = k + 1
        if world.VWIN and not (world.VWIN[0] - 20 < x < world.VWIN[1] + 20): continue   # not in the 9:16 window
        if world.VWIN and s < 0.5: continue   # tiny background crowd in 9:16: too cluttered
        side = False   # the cloud is lifted above the tag instead
        if any(abs(fx - x) < 40 for fx in world.FROZEN):       # frozen = the balance ran out
            _tag(c, x, top, s, T, 0, (200, 40, 40), side=side); continue
        if r in hudby:
            h = hudby[r]; v, v0, v1, tj, j = hud_val(h, T)
            _tag(c, x, top, s, T, v, h.get('fill', (30, 120, 70)), dv=(v1 - v0) if j > 0 else 0, du=T - tj, side=side, low=v1 <= 50)
            done.add(r)
        elif r in world.OVR:
            _tag(c, x, top, s, T, world.OVR[r], (30, 120, 70), side=side, low=world.OVR[r] <= 50)
        else:
            _tag(c, x, top, s, T, _bal(r, k, T), (60, 110, 150), side=side)
    return done
def hud(im, T, skip=()):
    d = ImageDraw.Draw(im); row = 0
    for h in HUDS:
        if not any(a <= T < b for a, b in h['on']) or h.get('role') in skip: continue
        v, v0, v1, tj, j = hud_val(h, T); pts = h['pts']
        y = 51 + row * 78; row += 1
        low = v1 <= 50
        fill = (200, 40, 40) if low and int(T * 3) % 2 == 0 else h.get('fill', (30, 120, 70))
        pill(im, f"{h['name']}  {fmt(v)} ₸", 1884, y, fill=fill, size=32, anchor='rm')
        if j > 0 and 0 <= T - pts[j][0] < 1.3 and v1 != v0:
            u = (T - pts[j][0]) / 1.3; dv = v1 - v0
            txt = ('+' if dv > 0 else '−') + fmt(abs(dv))
            col = (90, 230, 120) if dv > 0 else (255, 80, 80)
            f = f1(46, 900)
            d.text((1840, y + 70 - 40 * u), txt, font=f, fill=col, anchor='rm', stroke_width=6, stroke_fill=(20, 20, 20))


# --- transitions --------------------------------------------------------------
def frame(shots, T):
    set_state(T)
    i = 0
    for k, s in enumerate(shots):
        if s.start <= T: i = k
    s = shots[i]
    im = s.render(T)
    tagged = getattr(s, '_tagged', set())
    tt = T - s.start
    if i > 0 and s.trans != 'cut' and tt < s.tdur:
        p = shots[i - 1]
        k = ease(tt / s.tdur)
        if s.trans == 'fade':
            im = Image.blend(p.render(T), im, k)
        elif s.trans == 'flash':
            a = 1 - tt / s.tdur
            im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), clamp(a) * 0.9)
        elif s.trans == 'whip':
            prev = p.render(T)
            off = int(W * k)
            out = Image.new('RGB', (W, H))
            out.paste(prev.filter(ImageFilter.BoxBlur(18)), (-off, 0))
            out.paste(im.filter(ImageFilter.BoxBlur(int(18 * (1 - k)))) if k < 1 else im, (W - off, 0))
            im = out
        elif s.trans == 'zoom':
            z = lerp(1.35, 1.0, k)
            w, h = W / z, H / z
            im2 = im.resize((W, H), Image.BICUBIC, box=((W - w) / 2, (H - h) / 2, (W + w) / 2, (H + h) / 2))
            im = Image.blend(p.render(T), im2, k)
        elif s.trans == 'dip':   # dip to black
            if tt < s.tdur / 2:
                im = Image.blend(p.render(T), Image.new('RGB', im.size), tt / (s.tdur / 2))
            else:
                im = Image.blend(Image.new('RGB', im.size), im, (tt - s.tdur / 2) / (s.tdur / 2))
    logo(im)
    timer(im, T)
    hud(im, T, tagged)
    if s.subs:
        subtitle(im, T)
    return im


def render(shots, t0, t1, out, workers=4):
    """Render [t0, t1) with `workers` processes, concat to `out` (video only)."""
    n = int(round((t1 - t0) * FPS))
    parts = []
    per = math.ceil(n / workers)
    procs = []
    for w in range(workers):
        a, b = w * per, min(n, (w + 1) * per)
        if a >= b: break
        p = f'{out}.part{w}.mp4'; parts.append(p)
        procs.append(subprocess.Popen([sys.executable, D + 'engine.py', '--chunk', D + 'all.py', str(t0), str(a), str(b), p]))
    for p in procs:
        if p.wait() != 0: raise SystemExit('chunk failed')
    lst = out + '.txt'
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)
    for p in parts: os.remove(p)
    os.remove(lst)


def _chunk(module_path, t0, a, b, out):
    import importlib.util
    spec = importlib.util.spec_from_file_location('mod', module_path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    shots = m.SHOTS
    import engine as E
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out],
                          stdin=subprocess.PIPE)
    for i in range(a, b):
        ff.stdin.write(E.frame(shots, t0 + i / FPS).tobytes())
    ff.stdin.close(); ff.wait()


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == '--chunk':
    _chunk(sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
