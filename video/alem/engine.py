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
        z, cx, cy = self.cam(t, self) if self.cam else (1.0, 960, 540); z = max(z, 1.0)
        vx, vy = clamp(cx - W / z / 2, 0, W - W / z), clamp(cy - H / z / 2, 0, H - H / z)
        world.VIEW[:] = [vx, vy, vx + W / z, vy + H / z]
        world.BUSY[:] = [(0, 0, 210, 90), (0, 925, 1920, 1080)] + ([(1370, 0, 1920, 150)] if any(a <= T < b for a, b in COUNT_ON) else []) + ([(760, 0, 1160, 85)] if any(a <= T < b for a, b, _ in TIMERS) else [])
        world.draw_bubbles(c)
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

# --- «who knows you» counter + 12 height marks (one disappears every hour) ------------------------------
COUNT = []   # (t, value) steps; the number rolls to the new value
COUNT_ON = []   # (start, end) when the counter is visible
MARKS = []   # (t, marks left)
MARKS_ON = []
DOG = [1e9]  # moment the dog starts to count
def fmt(v):
    return f"{int(round(v)):,}".replace(',', ' ')
def step(pts, T, d=0.5):
    """rolling value, last change moment"""
    v = v0 = pts[0][1]; t0 = -9.0
    for t, x in pts:
        if t <= T: v0, v, t0 = v, x, t
    k = ease(clamp((T - t0) / d)) if abs(v - v0) > 1.5 else 1.0   # 0 -> 1 at once
    return v0 + (v - v0) * k, v0, v, t0
def hud(im, T):
    d = ImageDraw.Draw(im); y = 54
    if any(a <= T < b for a, b in COUNT_ON):
        v, v0, v1, t0 = step(COUNT, T)
        u = clamp((T - t0) / 0.45); size = 36 + int(12 * math.sin(math.pi * u)) if 0 < u < 1 else 36
        fill = (30, 130, 75) if v1 > 0 else (200, 40, 40)
        pill(im, f"Сені білетін адам: {fmt(v)}", 1884, y, fill=fill, size=size, anchor='rm'); y += 66
        if T >= DOG[0]:
            pill(im, "Ит: 1", 1884, y, fill=(30, 130, 75), size=30, anchor='rm')
    if any(a <= T < b for a, b in MARKS_ON):
        v, v0, v1, t0 = step(MARKS, T, 0.01); u = T - t0
        x1 = 1884 if T < DOG[0] else 1740; w = 12 * 24 + 26; x0 = x1 - w
        d.rounded_rectangle((x0, y - 25, x1, y + 25), 14, fill=(196, 140, 92), outline=(43, 43, 43), width=4)
        for k in range(12):
            x = x0 + 25 + k * 24
            if k < v1: d.line((x, y - 14, x, y + 14), fill=(40, 30, 25), width=7)
            elif k < v0 and u < 1.2 and int(u * 8) % 2 == 0: d.line((x, y - 14, x, y + 14), fill=(230, 40, 40), width=9)
            else: d.line((x, y - 3, x, y + 3), fill=(165, 115, 75), width=5)


# --- transitions --------------------------------------------------------------
def frame(shots, T):
    set_state(T)
    i = 0
    for k, s in enumerate(shots):
        if s.start <= T: i = k
    s = shots[i]
    im = s.render(T)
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
    hud(im, T)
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
