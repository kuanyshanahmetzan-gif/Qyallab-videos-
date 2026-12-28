"""TikTok parts (1080x1920, full screen) cut from «Егер сен кез келген затқа айнала алсаң ше?».

The 16:9 world is re-framed, not letterboxed: every frame shows the full height of the scene
(heads and feet stay in), and the 9:16 window follows the speaker. Shots with no characters
(title cards) are shown whole, and their own background pattern is continued above and below.

    python3 vertical.py analyse <part>   # cheap pass: where is the action in every frame
    python3 vertical.py render <part>    # full-quality render + audio -> out/zatqa-tiktok-<part>.mp4
"""
import json, math, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
MODE = sys.argv[1] if len(sys.argv) > 1 else 'render'
if MODE in ('analyse', 'ana_chunk'):
    os.environ['QLAB_SS'] = '0.5'
elif 'QLAB_SS' not in os.environ:
    os.environ['QLAB_SS'] = '2.0'
sys.path.insert(0, D)
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
import qlab as Q
import engine as E
import world
import all as A
import scenes, story, kit

VW, VH, FPS = 1080, 1920, 30
ROOT = os.path.abspath(D + '../..') + '/'
OUT = ROOT + 'out/'

# segs: pieces (from, to) of the long video joined one after another; all joins stand on word borders
W_, LS, LE = kit.WF, kit.LS, kit.LE
PARTS = {
    1: dict(segs=[(0.0, LS(1, 1) - .15), (W_(4, 1, "Сабақтан") - .08, LE(4, 9) + .55)], cta="Толық видео — YouTube-та!"),
    2: dict(segs=[(LS(7, 5) - .3, W_(7, 5, "Болды!") - .06), (0.0, LS(1, 1) - .15), (LS(7, 1) - .2, W_(7, 1, "Дәл") - .08), (W_(7, 1, "Той!") - .08, W_(7, 3, "Залда") - .06), (W_(7, 3, "Айбекті") - .08, LE(7, 9) + .6)], cta="Толық видео — YouTube-та!"),
}
def times(part):
    """long-video time of every frame, and the index of its piece."""
    return [(a + i / FPS, k) for k, (a, b) in enumerate(PARTS[part]['segs']) for i in range(int(round((b - a) * FPS)))]
def ramp(T, a, b, x, y): return Q.lerp(x, y, Q.ease(Q.clamp((T - a) / (b - a))))
# framing chosen by hand: scene function -> (world x, world width), or a function of the time
FN = dict(h0=(960, 760), f2=(890, 900), f3=(960, 900), f4=(960, 760), f5=(1035, 1010), f6=(960, 900), f11=(960, 1120), f12=(860, 900), f14=(960, 900), f15=(1010, 1080), f16=(960, 820),
    f7=lambda T: (ramp(T, W_(4, 4, "тепті"), W_(4, 4, "тепті") + .6, 820, 1330), 900),
    f8=lambda T: (ramp(T, W_(4, 4, "бұрылып"), W_(4, 4, "Гол!") - .2, ramp(T, W_(4, 4, "сыртқа") - .3, W_(4, 4, "бұрылып") - .1, 640, 1430), 1190), 980),
    f9=lambda T: (ramp(T, W_(4, 4, "соққы"), W_(4, 4, "айналып"), 760, 1130), 980), f10=(1070, 1080),
    f13=lambda T: (ramp(T, LS(4, 7) - .4, LS(4, 7) + .4, 900, 1120), ramp(T, LS(4, 7) - .4, LS(4, 7) + .4, 700, 1020)),
    w1=(1000, 900), w2=(880, 1110), w3=(690, 800), w4=(930, 900), w6=(1000, 1020), w7=lambda T: (ramp(T, W_(7, 3, "ұстап") - .5, W_(7, 3, "ұстап"), 650, 1030), ramp(T, W_(7, 3, "ұстап") - .5, W_(7, 3, "ұстап"), 800, 1290)), w8=(960, 800), w9=(1000, 900), w10=(960, 860), w11=(960, 1000), w12=(960, 920), w13=(960, 950), w14=(950, 860))
WHOLE = {'h0', 'f4', 'f5', 'f10', 'f15', 'w1', 'w3', 'w7', 'w12'}      # people cut by the lower edge in 16:9 are drawn smaller, head at the same height, so that their feet show
FN['<lambda>'] = FN['w10']; RAYFN = {'h0', 'f3', 'w7', 'w10', '<lambda>'}
def name(s):
    f = s.fn      # long lines are split in two shots by a small wrapper: look inside it
    if f.__name__ == 'fn': f = next((x for x in [q.cell_contents for q in f.__closure__ or ()] + list(f.__defaults__ or ()) if callable(x) and getattr(x, '__name__', '') != 'fn'), f)
    return f.__name__
def by_hand(s, chars):
    v = FN.get(name(s)); return v(Q.STATE['T']) if callable(v) else v
CUR = [0]
WV = 1080 * 9 / 16   # width of the 9:16 window at full scene height (world units)
FIT_W = 1250         # world width shown for character-less cards


def shot_at(T):
    i = 0
    for k, s in enumerate(A.SHOTS):
        if s.start <= T: i = k
    return i


PLACE = [1.0, 0.0]
def _fit(fn, tw):
    """captions drawn inside the scene: moved and shrunk so that they stay inside the narrow window, clear of the subtitles."""
    def g(c, x, y, txt, size=34, *a, **k):
        if txt != "0" and world.VWIN is not None and c.img.size[0] == int(1920 * Q.SS):
            x0, x1 = world.VWIN; room = (x1 - x0 - 50) * 0.88; w = c.tw(txt, size, kit.FB) + tw(size)
            if w > room: size = size * room / w; w = room
            x = Q.clamp(x, x0 + 20 + w / 2, x1 - 20 - w / 2)
            z, top = PLACE; Y = top + y * z; hh = size * 0.8 * z   # keep clear of the subtitles (1230-1350) and the counter
            if Y + hh > 1210 and Y - hh < 1400: y = (1200 - hh - top) / z
            if Y - hh < 240: y = (240 + hh - top) / z
        return fn(c, x, y, txt, size, *a, **k)
    return g
world_big = world.big_text; world_label = world.label; world_score = scenes.score
def big_(c, x, y, txt, *a, **k):
    if txt == "ГОЛ!" and y == 700: x, y = sum(world.VWIN or (430, 430)) / 2, 880; a = (150,) + a[1:]
    if txt in ("ХА-ХА-ХА!", "А-А-А-А!", "ЛЯ-ЛЯ-ЛЯ!"): x, y = 960, 110
    return world_big(c, x, y, txt, *a, **k)
_bt, _lb = _fit(big_, lambda s: 30), _fit(world_label, lambda s: s * 2.4)
def score_(c, x, y, tx, k=1.0): x = sum(world.VWIN) / 2 if world.VWIN else x; world_score(c, x, 110, tx, k * .8)
for m in (scenes, story, kit):
    m.big_text = _bt; m.label = _lb
scenes.score = score_


def whole(fn):
    def g(c, x, y, s, *a, **k):
        if NOW[0] in WHOLE and y > 1062: top = y - 845 * s; s *= (1062 - top) / (y - top); y = 1062
        return fn(c, x, y, s, *a, **k)
    return g
NOW = ['']
for q in ('aibek', 'friend', 'nurbol', 'serik', 'aje', 'relative'): setattr(scenes, q, whole(getattr(scenes, q)))
def draw_world(s, T):
    """Draw shot s at time T on a fresh canvas (no camera). Returns canvas, characters, x of the character who speaks."""
    c = Q.Canvas((0, 0, 0))
    Q.STATE['T'] = T
    world.FRAME_CHARS.clear(); world.BUBBLES.clear()
    world.HEADS.clear(); world.FROZEN.clear(); world.OVR.clear()
    NOW[0] = name(s); s.fn(c, T - s.start, s)
    chars = list(world.FRAME_CHARS); say = [b[0] for b in world.BUBBLES]
    world.BUBBLES.clear()   # the subtitles carry the words; clouds would cover faces in 9:16
    return c, chars, say


def target(s, T, chars, say):
    """world x and width of the window."""
    h = by_hand(s, chars)
    if h: return h
    if not chars: return 960, FIT_W
    ab = [c for c in chars if c[3] == 'aibek'] or chars
    a = min(chars, key=lambda c: abs(c[0] - say[0])) if say else ab[0]
    lo, hi = a[0] - 190 * a[2], a[0] + 190 * a[2]
    for c in sorted(chars, key=lambda c: abs(c[0] - a[0])):
        l, h = min(lo, c[0] - 170 * c[2]), max(hi, c[0] + 170 * c[2])
        if h - l > 1150: break
        lo, hi = l, h
    lo, hi = max(lo, 0), min(hi, 1920)
    return (lo + hi) / 2, max(WV, hi - lo)


# ---------------------------------------------------------------- analysis
def analyse(part):
    P = PARTS[part]
    n = len(times(part))
    workers = 4; per = math.ceil(n / workers); procs = []; outs = []
    for w in range(workers):
        a, b = w * per, min(n, (w + 1) * per)
        o = f'{OUT}zvt{part}_ana{w}.json'; outs.append(o)
        procs.append(subprocess.Popen([sys.executable, D + 'vertical.py', 'ana_chunk', str(part), str(a), str(b), o]))
    for p in procs:
        if p.wait(): raise SystemExit('analysis failed')
    rows = []
    for o in outs:
        rows += json.load(open(o)); os.remove(o)
    # per shot: fit if most frames have no characters; else smooth the x track
    track = []
    i = 0
    while i < len(rows):
        j = i
        while j < len(rows) and (rows[j]['shot'], rows[j]['seg']) == (rows[i]['shot'], rows[i]['seg']): j += 1
        seg = rows[i:j]
        x, w = seg[0]['x'], seg[0]['w']
        for r in seg:
            e = 1 - math.exp(-1 / (FPS * 0.28)); x += (r['x'] - x) * e; w += (r['w'] - w) * e   # smooth follow, ~0.3 s
            track.append({'x': x, 'w': w})
        i = j
    json.dump(track, open(f'{OUT}zvt{part}_track.json', 'w'))
    print('analysed', part, len(track))


def ana_chunk(part, a, b, out):
    rows = []; tm = times(part)
    CUR[0] = part
    for i in range(a, b):
        T, sg = tm[i]
        E.set_state(T)
        k = shot_at(T); s = A.SHOTS[k]
        _, chars, bubbles = draw_world(s, T)
        x, w = target(s, T, chars, bubbles)
        rows.append({'shot': k, 'seg': sg, 'x': x, 'w': w})
    json.dump(rows, open(out, 'w'))


# ---------------------------------------------------------------- frame
def two_colours(im):
    small = im.resize((48, 27)).convert('P', palette=Image.ADAPTIVE, colors=4).convert('RGB')
    cols = sorted(small.getcolors(64), reverse=True)
    c1 = cols[0][1]; c2 = cols[1][1] if len(cols) > 1 else c1
    return c1, c2


def window(x, w):
    x0 = Q.clamp(x - w / 2, 0, 1920 - w); return x0, x0 + w


def place(w):
    """scale and top of the picture inside the tall frame."""
    k = VW / w; return k, max(0, (VH - 1080 * k) * 0.30)


import cast, night, props, places
PLATE = [None]; _use = scenes.use
def _use_plate(c, im): PLATE[0] = im; return _use(c, im)      # remember the empty place behind the characters
for m in (scenes, cast, night, props, places):
    if hasattr(m, 'use'): m.use = _use_plate
KEEP = set()
def edge(im, box, y0, y1, h, up, keep):
    """h rows that continue the scene above / below the picture: taken from the empty place (no characters, shadows, stars), melting into one calm colour."""
    keep = keep and (not up or keep == 'paper'); SS = Q.SS; cut = lambda q, a, b: np.asarray(q.convert('RGB').crop((round(box[0] * SS), round(a * SS), round(box[1] * SS), round(b * SS))).resize((270, 24), Image.BOX)).astype(np.float32)
    pic = cut(im, *((0, 170) if up and keep else (y0, y1))); row = np.median(pic, axis=0); pl = PLATE[0]
    if pl is not None and not keep: q = np.median(cut(pl, y0, y1), axis=0); g = np.median((row + 4) / (q + 4), axis=0); row = np.clip(q * np.clip(g, g.mean() * .8, g.mean() * 1.25), 0, 255)      # same light as the picture
    w = 9 if keep else 24; p = np.pad(row, ((w, w), (0, 0)), 'edge'); row = np.median(np.lib.stride_tricks.sliding_window_view(p, 2 * w + 1, axis=0), axis=-1); flat = np.median(row, axis=0)
    odd = np.abs(row - flat).max(axis=-1, keepdims=True); odd = np.lib.stride_tricks.sliding_window_view(np.pad(odd[:, 0], (7, 7), 'edge'), 15).max(-1)[:, None]; row = row + (flat - row) * np.clip((odd - 45) / 50, 0, 1) * (0 if keep else 1)      # no stripes from a curtain or a lamp
    d = np.arange(h, dtype=np.float32); d = d[::-1] if up else d; k = np.zeros(h, np.float32) if keep else np.clip(d / 260, 0, 1); k = (k * k * (3 - 2 * k))[:, None, None]
    soft = np.stack([np.convolve(np.pad(row[:, q], (45, 45), 'edge'), np.hanning(93)[1:-1] / np.hanning(93)[1:-1].sum(), 'valid') for q in range(3)], axis=1)
    m = np.zeros(h, np.float32) if keep else np.clip(d / 70, 0, 1); m = m[:, None, None]; a = row[None] * (1 - m) + soft[None] * m      # building edges melt first, then everything becomes one colour
    return Image.fromarray((a * (1 - k) + flat * k).astype(np.uint8)).resize((VW, h), Image.BILINEAR)


def wide_frame(c, x, w, rays, keep=False):
    """show w world units across; the scene's own wall / sky and floor continue above and below."""
    SS = Q.SS; x0, x1 = window(x, w); k, top = place(w); h = round(1080 * k); top = round(top)
    pic = c.img.resize((VW, h), Image.LANCZOS, box=(x0 * SS, 0, x1 * SS, 1080 * SS))
    if top <= 0 and h >= VH: return pic.crop((0, 0, VW, VH))
    if rays:
        c1, c2 = two_colours(pic); bg = Image.new('RGB', (VW, VH), c1); d = ImageDraw.Draw(bg); n = 20
        for i in range(n):
            a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n; cx, cy = VW / 2, top + h / 2
            d.polygon([(cx, cy), (cx + math.cos(a0) * 3000, cy + math.sin(a0) * 3000), (cx + math.cos(a1) * 3000, cy + math.sin(a1) * 3000)], fill=c2)
        m = Image.new('L', (VW, h), 255); md = ImageDraw.Draw(m)
        for i in range(60):
            v = int(255 * i / 60); md.line([(0, i), (VW, i)], fill=v); md.line([(0, h - 1 - i), (VW, h - 1 - i)], fill=v)
        bg.paste(pic, (0, top), m); return bg
    bg = Image.new('RGB', (VW, VH))
    u = 150 if top > 4 else 2; bg.paste(edge(c.img, (x0, x1), 2, 40, top + u, True, keep), (0, 0)); bg.paste(edge(c.img, (x0, x1), 1040, 1078, VH - top - h + 42, False, keep), (0, top + h - 42))
    m = np.full(h, 255, np.float32); q = min(150, top + 1); m[:q] = np.linspace(0, 255, q) if top > 4 else 255; m[-40:] = np.linspace(255, 0, 40)      # soft joins
    bg.paste(pic, (0, top), Image.fromarray(np.repeat(m[:, None], VW, 1).astype(np.uint8))); return bg


def draw_tag(c, T, w):
    E.draw_tags(c, T)
def render_shot(k, T, tr):
    s = A.SHOTS[k]
    world.VWIN = window(tr['x'], tr['w']); PLACE[:] = place(tr['w'])
    PLATE[0] = None; c, chars, say = draw_world(s, T)
    world.VIEW[:] = [world.VWIN[0], 0, world.VWIN[1], 1080]; world.TAGR.clear(); draw_tag(c, T, tr['w'])
    return wide_frame(c, tr['x'], tr['w'], name(s) in RAYFN)


def subtitle(im, T, seg):
    cur = None
    for l in E.LINES:
        if l['start'] - 0.05 <= T < l['end'] + 0.1:
            cur = l
    if not cur: return
    words = [w for w in E.words_of(cur) if seg[0] - .06 <= (w[1] + w[2]) / 2 <= seg[1]]      # only what is heard in this piece
    if not words: return
    chunks, ch = [], []
    for w in words:
        if ch and (len(ch) >= 5 or sum(len(x[0]) + 1 for x in ch) + len(w[0]) > 26):
            chunks.append(ch); ch = []
        ch.append(w)
        if w[0][-1] in '.!?' and len(ch) >= 2:
            chunks.append(ch); ch = []
    if ch: chunks.append(ch)
    show = chunks[-1]
    for ch in chunks:
        if T < ch[-1][2]:
            show = ch; break
    d = ImageDraw.Draw(im); f = E.f1(66, 880); sp = d.textlength(' ', font=f)
    # wrap into up to 2 lines of <= 940 px
    lines, cur_l = [], []
    for w in show:
        trial = cur_l + [w]
        if cur_l and sum(d.textlength(x[0], font=f) for x in trial) + sp * (len(trial) - 1) > 940:
            lines.append(cur_l); cur_l = [w]
        else:
            cur_l = trial
    if cur_l: lines.append(cur_l)
    y = 1340 - (len(lines) - 1) * 88
    for ln in lines:
        tw = sum(d.textlength(w[0], font=f) for w in ln) + sp * (len(ln) - 1)
        x = VW / 2 - tw / 2
        for w, a, b in ln:
            col = (255, 214, 40) if a <= T < b + 0.05 else (255, 255, 255)
            d.text((x, y), w, font=f, fill=col, anchor='lm', stroke_width=8, stroke_fill=(20, 20, 20))
            x += d.textlength(w, font=f) + sp
        y += 88


def overlays(im, T, part, t):
    P = PARTS[part]; dur = len(times(part)) / FPS
    E.logo(im)
    d = ImageDraw.Draw(im)
    for a, b, s in E.TIMERS:
        if a <= T < b and t >= 2.6:
            E.pill(im, s, 36, 130, fill=(200, 40, 40), size=38, anchor='lm')
    # call to action (last 2.8 s)
    if t > dur - 2.8:
        txt = P["cta"]
        f = E.f1(54, 900); w = d.textlength(txt, font=f) + 70
        d.rounded_rectangle((VW / 2 - w / 2, 245, VW / 2 + w / 2, 345), 50, fill=(225, 70, 70), outline=(43, 43, 43), width=5)
        d.text((VW / 2, 295), txt, font=f, fill=(255, 255, 255), anchor='mm')


def frame(part, track, i):
    tm = times(part); T, sg = tm[i]; t = i / FPS
    E.set_state(T)
    k = shot_at(T); s = A.SHOTS[k]
    im = render_shot(k, T, track[i])
    tt = T - s.start
    j = i - int(round(tt * FPS)) - 1   # track entry of the previous shot's last frame
    if s.trans != 'cut' and tt < s.tdur and k > 0 and j >= 0 and tm[j][1] == sg:
        ease = Q.ease(tt / s.tdur)
        prev = render_shot(k - 1, T, track[j])
        if s.trans in ('fade', 'zoom'):
            im = Image.blend(prev, im, ease)
        elif s.trans == 'flash':
            im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), Q.clamp(1 - tt / s.tdur) * 0.9)
        elif s.trans == 'whip':   # clean slide (no blur)
            off = int(VW * ease)
            out = Image.new('RGB', (VW, VH)); out.paste(prev, (-off, 0)); out.paste(im, (VW - off, 0)); im = out
        elif s.trans == 'dip':
            if tt < s.tdur / 2:
                im = Image.blend(prev, Image.new('RGB', im.size), tt / (s.tdur / 2))
            else:
                im = Image.blend(Image.new('RGB', im.size), im, (tt - s.tdur / 2) / (s.tdur / 2))
    im = ImageEnhance.Color(im).enhance(1.1)
    if s.subs:
        subtitle(im, T, PARTS[part]['segs'][sg])
    overlays(im, T, part, t)
    return im


def chunk(part, a, b, out):
    CUR[0] = part
    track = json.load(open(f'{OUT}zvt{part}_track.json'))
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out],
                          stdin=subprocess.PIPE)
    for i in range(a, b):
        ff.stdin.write(frame(part, track, i).tobytes())
    ff.stdin.close(); ff.wait()


def render(part):
    P = PARTS[part]
    n = len(json.load(open(f'{OUT}zvt{part}_track.json')))
    workers = 4; per = math.ceil(n / workers); procs = []; parts = []
    for w in range(workers):
        a, b = w * per, min(n, (w + 1) * per)
        o = f'{OUT}zvt{part}_p{w}.mp4'; parts.append(o)
        procs.append(subprocess.Popen([sys.executable, D + 'vertical.py', 'chunk', str(part), str(a), str(b), o]))
    for p in procs:
        if p.wait(): raise SystemExit('render failed')
    lst = f'{OUT}zvt{part}.txt'
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    vid = f'{OUT}zvt{part}_video.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
    dur = n / FPS
    final = OUT + P.get('out', f'zatqa-tiktok-{part}') + '.mp4'
    segs = P['segs']   # every piece gets tiny fades, so the joins do not click
    fc = ''.join(f"[1:a]atrim={a:.4f}:{a + round((b - a) * FPS) / FPS:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b - a - 0.08:.3f}:d=0.08[s{k}];" for k, (a, b) in enumerate(segs))
    fc += ''.join(f'[s{k}]' for k in range(len(segs))) + f'concat=n={len(segs)}:v=0:a=1,afade=t=out:st={dur - 0.5:.3f}:d=0.5[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', OUT + 'zatqa-audio.m4a', '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', final], check=True)
    for p in parts + [lst, vid]: os.remove(p)
    print('done', final)


if __name__ == '__main__':
    if MODE == 'analyse':
        analyse(int(sys.argv[2]))
    elif MODE == 'ana_chunk':
        ana_chunk(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif MODE == 'chunk':
        chunk(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif MODE == 'render':
        render(int(sys.argv[2]))
    elif MODE == 'sheet':   # sheet <part> <png>: a small picture every 1.5 s
        from multiprocessing import Pool
        part = int(sys.argv[2]); CUR[0] = part; track = json.load(open(f'{OUT}zvt{part}_track.json')); tm = times(part); ii = list(range(20, len(track), 45))
        def one(i):
            im = frame(part, track, i).resize((216, 384)); ImageDraw.Draw(im).text((3, 370), f'{tm[i][0]:.1f}', fill=(255, 0, 255)); return im
        with Pool(4) as p: ims = p.map(one, ii)
        S = Image.new('RGB', (216 * 10, 384 * math.ceil(len(ims) / 10))); [S.paste(m, (216 * (k % 10), 384 * (k // 10))) for k, m in enumerate(ims)]; S.save(sys.argv[3])
    elif MODE == 'still':   # still <part> <seconds into part> <png>
        part = int(sys.argv[2]); i = int(float(sys.argv[3]) * FPS)
        CUR[0] = part
        track = json.load(open(f'{OUT}zvt{part}_track.json'))
        frame(part, track, i).save(sys.argv[4])
