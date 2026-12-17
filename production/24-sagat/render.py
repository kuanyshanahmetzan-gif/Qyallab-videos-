"""Timeline, audio mix and parallel render for «24 сағат» (16:9)."""
import sys, os, json, math, re, subprocess, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw
import importlib
SH = importlib.import_module(os.environ.get('SHOTS', 'shots'))
from world import *
E = ease

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
SR = 44100
LINES = {l['id']: l for l in json.load(open(os.path.join(HERE, os.environ.get('LINES_FILE', 'lines.json'))))}
CLIPS = os.path.join(HERE, os.environ.get('CLIPS', os.path.join('audio', 'lines')))

def resolve(i):
    """line id -> (clip/LINES key, echo?). 'rNN' replays line NN as an echo; 'src' reuses another clip."""
    echo = isinstance(i, str) and i.startswith('r')
    k = int(i[1:]) if echo else i
    return LINES[k].get('src', k), echo, LINES[k]

# ------------------------------------------------------------------ line durations / words
def clip_path(i):
    return os.path.join(CLIPS, f'{i}.wav')

def line_info(i):
    """returns (duration, words[(text,start,end)] relative to clip start)."""
    src, _, l = resolve(i)
    wj = os.path.join(CLIPS, f'{src}.json')
    if os.path.exists(wj):
        d = json.load(open(wj))
        return d['dur'], [tuple(w) for w in d['words']]
    text = l['text']
    words = text.split()
    dur = 0.35 + len(text) / (13.5 if l['voice'] == 'nur' else 12.5)
    tot = sum(len(w) + 1 for w in words)
    out, acc = [], 0.15
    for w in words:
        d = (len(w) + 1) / tot * (dur - 0.3)
        out.append((w, acc, acc + d)); acc += d
    return dur, out

class ShotCtx:
    def __init__(self, sh):
        self.sh = sh
        t = sh['pre']
        self.lines = {}
        for i in sh['lines']:
            d, w = line_info(i)
            self.lines[i] = (t, t + d, w)
            t += d + sh['gap']
        end = (t - sh['gap'] if sh['lines'] else t) + sh['post']
        self.T = max(end, sh['dur'] or 0)
        self._alt = None
    def L(self, i):
        a, b, _ = self.lines[i]; return a, b
    def sp(self, i):
        if i not in self.lines: return False
        a, b, w = self.lines[i]
        t = self.t
        return any(a + ws - 0.05 <= t <= a + we + 0.05 for _, ws, we in w)
    def alt_bg(self):
        if self._alt is None:
            c = new_canvas(); self.sh['alt'](c); self._alt = c.img
        return self._alt
    def rt(self, v):
        """resolve sfx time spec."""
        if isinstance(v, (int, float)): return v
        m = re.match(r'L(\d+)([+-][\d.]+)?$', v)
        a = self.L(int(m.group(1)))[0]
        return a + (float(m.group(2)) if m.group(2) else 0)

def build():
    tl, g = [], 0.0
    for sh in SH.SHOTS:
        S = ShotCtx(sh)
        tl.append((g, S)); g += S.T
    return tl, g

# ------------------------------------------------------------------ audio
def synth_sfx(kind, dur):
    n = max(1, int(dur * SR)); t = np.arange(n) / SR
    rnd = np.random.default_rng(abs(hash(kind)) % 1000)
    env = lambda a, d: np.minimum(1, t / max(a, 1e-3)) * np.exp(-t / d)
    if kind in ('tick',):
        y = np.zeros(n)
        for k in np.arange(0, dur, 0.5):
            i = int(k * SR); m = min(n - i, 1500)
            y[i:i + m] += np.sin(2 * np.pi * (2400 if int(k * 2) % 2 else 1800) * t[:m]) * np.exp(-t[:m] / 0.008)
        return y * 0.35
    if kind == 'heartbeat':
        y = np.zeros(n)
        for k in np.arange(0, dur, 0.8):
            for off, a in ((0, 1), (0.18, 0.7)):
                i = int((k + off) * SR); m = min(n - i, 6000)
                if m > 0:
                    y[i:i + m] += np.sin(2 * np.pi * 55 * t[:m]) * np.exp(-t[:m] / 0.06) * a
        return y * 0.9
    if kind in ('boom', 'stamp', 'freeze'):
        f = 50 if kind == 'boom' else 90
        y = np.sin(2 * np.pi * f * t * (1 - t * 0.3)) * np.exp(-t / (0.6 if kind == 'boom' else 0.15))
        y += rnd.normal(0, 1, n) * np.exp(-t / 0.05) * 0.4
        if kind == 'freeze':
            y = y * 0.4 + np.sin(2 * np.pi * 3000 * t) * np.exp(-t / 0.4) * 0.15 + np.sin(2 * np.pi * 4500 * t) * np.exp(-t / 0.5) * 0.1
        return y * 0.8
    if kind in ('pop', 'ding', 'obey', 'magic', 'bell'):
        if kind == 'pop':
            return np.sin(2 * np.pi * (500 + 900 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.05) * 0.5
        if kind == 'ding':
            return (np.sin(2 * np.pi * 1320 * t) + 0.5 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t / 0.35) * 0.3
        if kind == 'bell':
            return sum(np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, d in ((440, 1.6), (1108, 0.9), (1660, 0.5))) * 0.25
        notes = [880, 1108, 1318, 1760] if kind == 'magic' else [1318, 1760]
        y = np.zeros(n)
        for k, f in enumerate(notes):
            i = int(k * 0.07 * SR)
            if i < n: y[i:] += np.sin(2 * np.pi * f * t[:n - i]) * np.exp(-t[:n - i] / 0.5)
        return y * 0.18
    if kind in ('whoosh', 'rewind', 'whoop', 'whip'):
        y = rnd.normal(0, 1, n)
        k = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
        y = np.convolve(y, np.ones(30) / 30, mode='same') * k
        if kind in ('rewind', 'whoop'):
            y += np.sin(2 * np.pi * np.cumsum(300 + 900 * (t / dur if kind == 'whoop' else 1 - t / dur)) / SR) * k * 0.3
        return y * 0.6
    if kind in ('rain', 'wind', 'crowd', 'murmur', 'applause', 'cheer', 'cars', 'engine', 'rise'):
        y = rnd.normal(0, 1, n)
        w = {'rain': 3, 'wind': 200, 'crowd': 60, 'murmur': 90, 'applause': 2, 'cheer': 20, 'cars': 120, 'engine': 300, 'rise': 40}[kind]
        y = np.convolve(y, np.ones(w) / w, mode='same') * math.sqrt(w)
        if kind == 'applause':
            y *= (rnd.random(n) < 0.02).astype(float) * 4 + 0.3
        if kind == 'wind':
            y *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t)
        if kind == 'engine':
            y = y * 0.3 + np.sin(2 * np.pi * 45 * t) * 0.3
        if kind == 'rise':
            y = y * 0.2 + np.sin(2 * np.pi * np.cumsum(200 + 400 * t / dur) / SR) * 0.3
        fade = np.minimum(1, np.minimum(t / 0.3, (dur - t) / 0.4 + 1e-3))
        return y * np.clip(fade, 0, 1) * {'rain': 0.25, 'wind': 0.25, 'crowd': 0.3, 'murmur': 0.2, 'applause': 0.3, 'cheer': 0.35,
                                         'cars': 0.25, 'engine': 0.18, 'rise': 0.5}[kind]
    if kind in ('alarm', 'schoolbell', 'ring'):
        f = {'alarm': 2000, 'schoolbell': 900, 'ring': 1200}[kind]
        y = np.sin(2 * np.pi * f * t) * (np.sin(2 * np.pi * (16 if kind != 'ring' else 20) * t) > 0)
        if kind == 'ring':
            y *= (t % 1.2) < 0.6
        return y * 0.18
    if kind in ('siren', 'siren_pass'):
        f = 700 + 250 * np.sin(2 * np.pi * 0.7 * t)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR)
        if kind == 'siren_pass':
            y *= np.clip(1 - t / dur, 0, 1) * 1.2
        return y * 0.2
    if kind in ('honk', 'bus'):
        y = np.sign(np.sin(2 * np.pi * 330 * t)) * 0.3 + np.sin(2 * np.pi * 415 * t) * 0.4
        return y * (t < 0.45) * 0.3 if kind == 'honk' else synth_sfx('engine', dur)
    if kind in ('goal', 'goal_slow'):
        y = sum(np.sin(2 * np.pi * f * t) for f in (523, 659, 784)) * np.exp(-t / 0.3) / 3
        if kind == 'goal_slow':
            y = np.sin(2 * np.pi * 300 * t * (1 - t * 0.3)) * np.exp(-t / 0.6)
        return y * 0.3
    if kind in ('wahwah',):
        y = np.zeros(n)
        for k, f in enumerate((392, 370, 349, 330)):
            i = int(k * 0.35 * SR); m = min(n - i, int(0.4 * SR))
            if m > 0: y[i:i + m] += np.sign(np.sin(2 * np.pi * f * t[:m])) * 0.25 * np.exp(-t[:m] / 0.4)
        return y * 0.5
    if kind in ('knock', 'doorbell', 'coins', 'steps', 'stop', 'meow', 'news', 'flash', 'laugh', 'flashback', 'speedup', 'whistle',
                'choir', 'choir_dark', 'dance', 'dombra', 'music_up'):
        if kind == 'knock':
            y = np.zeros(n)
            for k in (0, 0.25, 0.5):
                i = int(k * SR); m = min(n - i, 3000)
                if m > 0: y[i:i + m] += np.sin(2 * np.pi * 180 * t[:m]) * np.exp(-t[:m] / 0.03)
            return y * 0.8
        if kind == 'doorbell':
            return synth_sfx('ding', dur) + np.roll(synth_sfx('ding', dur) * 0.8, int(0.25 * SR))
        if kind == 'coins':
            y = np.zeros(n)
            for k in range(8):
                i = int(rnd.uniform(0, 0.6) * SR); m = min(n - i, 4000)
                if m > 0: y[i:i + m] += np.sin(2 * np.pi * rnd.uniform(3000, 5000) * t[:m]) * np.exp(-t[:m] / 0.04)
            return y * 0.2
        if kind == 'steps':
            y = np.zeros(n)
            for k in np.arange(0, dur, 0.28):
                i = int(k * SR); m = min(n - i, 2500)
                if m > 0: y[i:i + m] += rnd.normal(0, 1, m) * np.exp(-t[:m] / 0.02)
            return y * 0.3
        if kind == 'stop':
            return rnd.normal(0, 1, n) * np.exp(-t / 0.2) * 0.3
        if kind == 'meow':
            f = 600 + 300 * np.sin(np.pi * np.clip(t / 0.6, 0, 1))
            return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t < 0.6) * np.sin(np.pi * np.clip(t / 0.6, 0, 1)) * 0.3
        if kind in ('news',):
            return sum(np.sin(2 * np.pi * f * t) * ((t > d) & (t < d + 0.2)) for f, d in ((784, 0), (988, 0.2), (1175, 0.4))) * 0.2
        if kind == 'flash':
            y = np.zeros(n)
            for k in np.arange(0, dur, 0.37):
                i = int(k * SR); m = min(n - i, 1500)
                if m > 0: y[i:i + m] += rnd.normal(0, 1, m) * np.exp(-t[:m] / 0.01)
            return y * 0.25
        if kind == 'laugh':
            return np.sin(2 * np.pi * 300 * t) * (np.sin(2 * np.pi * 6 * t) > 0.3) * np.exp(-t / 1.0) * 0.12
        if kind == 'flashback':
            return synth_sfx('whoosh', 0.8)[:n] if n <= int(0.8 * SR) else np.pad(synth_sfx('whoosh', 0.8), (0, n - int(0.8 * SR)))
        if kind == 'speedup':
            return np.sin(2 * np.pi * np.cumsum(400 + 200 * np.sin(2 * np.pi * 8 * t)) / SR) * 0.08
        if kind == 'whistle':
            return np.sin(2 * np.pi * 2800 * t) * (1 + 0.3 * np.sin(2 * np.pi * 40 * t)) * (t < 0.5) * 0.15
        if kind in ('choir', 'choir_dark'):
            fs = (262, 330, 392, 523) if kind == 'choir' else (110, 131, 156, 98)
            y = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 5 * t) * 0.3) for f in fs) / len(fs)
            return y * np.minimum(1, t / 0.5) * np.clip((dur - t) / 0.5, 0, 1) * 0.25
        if kind in ('dance', 'dombra', 'music_up'):
            return music_bed({'dance': 'playful', 'dombra': 'warm', 'music_up': 'upbeat'}[kind], dur) * 1.6
    return np.zeros(n)

def ks_pluck(f, dur, bright=0.5, seed=0):
    n = int(dur * SR); N = max(2, int(SR / f))
    rnd = np.random.default_rng(seed)
    buf = rnd.uniform(-1, 1, N)
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % N]
        buf[i % N] = 0.996 * (bright * buf[i % N] + (1 - bright) * buf[(i + 1) % N])
    return out

_pl = {}
def pluck(f, dur=1.2):
    k = (round(f, 1), dur)
    if k not in _pl: _pl[k] = ks_pluck(f, dur, 0.5, int(f))
    return _pl[k]

def music_bed(mood, dur):
    n = int(dur * SR); y = np.zeros(n + SR * 2)
    bpm = {'playful': 132, 'warm': 84, 'upbeat': 140, 'tension': 70}[mood]
    beat = 60 / bpm
    scale = {'playful': [293.7, 329.6, 370, 440, 493.9, 587.3], 'warm': [220, 246.9, 293.7, 329.6, 370, 440],
             'upbeat': [329.6, 370, 440, 493.9, 554.4, 659.3], 'tension': [110, 116.5, 146.8]}[mood]
    rnd = random.Random(mood)
    pat = [rnd.randint(0, len(scale) - 1) for _ in range(16)]
    i = 0; tt = 0.0
    while tt < dur:
        f = scale[pat[i % 16]]
        if mood == 'warm' and i % 2 == 1: f = None
        if f:
            p = pluck(f, 1.0 if mood != 'warm' else 1.6)
            s = int(tt * SR); y[s:s + len(p)] += p[:len(y) - s] * 0.5
        if i % 4 == 0:
            p = pluck(scale[0] / 2, 1.5); s = int(tt * SR); y[s:s + len(p)] += p[:len(y) - s] * 0.6
        tt += beat / (2 if mood in ('playful', 'upbeat') else 1); i += 1
    y = y[:n]
    t = np.arange(n) / SR
    return y * np.minimum(1, t / 0.4) * np.clip((dur - t) / 0.8, 0, 1) * 0.25

MOODS_OLD = {'1': 'tension', '2': 'warm', '3': 'playful', '4': 'playful', '5': 'playful', '6': 'playful', '7': 'playful',
         '8': 'tension', '9': 'warm', '10': 'warm', '11': 'upbeat', '12': 'tension', '13': 'warm', 'CTA': 'upbeat'}
SILENT_OLD = {'5.3', '5.4', '6.4', '7.3', '8.4', '8.5', '9.1', '9.2', '9.3', '12.3', '12.5', '12.6'}

MOODS = getattr(SH, 'MOODS', MOODS_OLD)
SILENT = getattr(SH, 'SILENT', SILENT_OLD)

def load_wav(p):
    import wave
    w = wave.open(p); d = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: d = d.reshape(-1, 2).mean(1)
    return d

def mix_audio(tl, total, out):
    n = int((total + 1) * SR)
    voice = np.zeros(n); fx = np.zeros(n); mus = np.zeros(n)
    for g, S in tl:
        sh = S.sh
        for i, (a, b, w) in S.lines.items():
            src, echo, l = resolve(i)
            if l['voice'] == 'crowd':
                ps = [os.path.join(CLIPS, f'crowd_{v}.wav') for v in ('azh', 'bibi', 'erk', 'yer', 'myr', 'adi')]
            else:
                ps = [clip_path(src)]
            for k, p in enumerate(ps):
                if not os.path.exists(p): continue
                d = load_wav(p) * (0.55 if len(ps) > 1 else 1.0)
                if echo:
                    d = np.convolve(d, np.ones(6) / 6, mode='same') * 0.8
                    e = np.zeros(len(d) + int(0.7 * SR))
                    for dl, g_ in ((0, 1.0), (0.22, 0.45), (0.44, 0.22)):
                        o = int(dl * SR); e[o:o + len(d)] += d * g_
                    d = e
                s = int((g + a + k * 0.03) * SR)
                voice[s:s + len(d)] += d[:n - s]
        for spec in sh['sfx']:
            kind, st, du = spec
            st = S.rt(st)
            du = S.rt(du) - st if isinstance(du, str) else du
            y = synth_sfx(kind, max(0.05, du))
            s = int((g + st) * SR)
            if s < 0: continue
            fx[s:s + len(y)] += y[:n - s]
    # music beds per scene
    cur, start = None, 0.0
    segs = []
    for g, S in tl:
        sc = S.sh['id'].split('.')[0]
        m = None if S.sh['id'] in SILENT else MOODS.get(sc)
        if m != cur:
            if cur: segs.append((cur, start, g))
            cur, start = m, g
    segs.append((cur, start, total))
    for m, a, b in segs:
        if not m or b - a < 0.5: continue
        y = music_bed(m, b - a)
        s = int(a * SR); mus[s:s + len(y)] += y[:n - s]
    # duck music under voice
    env = np.convolve(np.abs(voice), np.ones(4410) / 4410, mode='same')
    duck = 1 / (1 + env * 25)
    mix = voice * 1.0 + fx * 0.5 + mus * 0.35 * duck
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.92
    import wave
    w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()

# ------------------------------------------------------------------ video frames
_bg = {}
_hud = {}
def bg_for(S, t=0.0):
    sh = S.sh
    idx = sh['bgsel'](t, S.T) if sh.get('bgs') else -1
    k = (sh['id'], idx)
    if k not in _bg:
        if len(_bg) > 8: _bg.pop(next(iter(_bg)))
        c = new_canvas((255, 255, 255))
        fn = sh['bgs'][idx] if idx >= 0 else sh['bg']
        if fn: fn(c)
        _bg[k] = c.img
    return _bg[k]

def sub_state(S, t):
    for i, (a, b, w) in S.lines.items():
        if a - 0.05 <= t <= b + 0.25:
            words = [x[0] for x in w]
            act = -1
            for j, (_, ws, we) in enumerate(w):
                if a + ws - 0.05 <= t: act = j
            # chunk of up to 6 words containing act
            k0 = (max(0, act) // 6) * 6
            return tuple(words[k0:k0 + 6]), act - k0
    return None

def hud_overlay(key, S, t):
    if key in _hud: return _hud[key]
    if len(_hud) > 400: _hud.clear()
    tag_s, clock_s, cnt_v, sub, logo_on = key
    c = Canvas((0, 0, 0, 0), size=(W, H), mode="RGBA")
    if logo_on: logo(c)
    if tag_s: tag(c, tag_s)
    if clock_s: timer_hud(c, clock_s, alarm=clock_s.startswith("00:00"))
    if cnt_v is not None: counter_hud(c, cnt_v, y=170 if tag_s else 112)
    if sub: subtitle(c, list(sub[0]), sub[1])
    im = c.img.resize((W, H), Image.LANCZOS)
    _hud[key] = im
    return im

def frame(tl, gi):
    tg = gi / FPS
    for idx in range(len(tl) - 1, -1, -1):
        if tl[idx][0] <= tg: break
    g, S = tl[idx]
    t = tg - g; T = S.T
    S.t = t; SH.S_CUR = S
    sh = S.sh
    c = Canvas((0, 0, 0), size=(W, H))
    c.img.paste(bg_for(S, t), (0, 0)); c.d = ImageDraw.Draw(c.img)
    if sh['fg']: sh['fg'](c, t, T, S)
    z, cx, cy = sh['cam'](t, T) if sh['cam'] else (1.0 + 0.04 * E(t / T), W / 2, H / 2)
    if sh['trans'] == 'zoom' and t < 0.35: z *= 1 + 0.3 * (1 - E(t / 0.35))
    shake = 0
    big = c.img
    BW, BH = big.size
    cw, ch = BW / z, BH / z
    x0 = min(max(cx * SSv - cw / 2, 0), BW - cw); y0 = min(max(cy * SSv - ch / 2, 0), BH - ch)
    im = big.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    look = sh['look']
    if look == 'bw':
        im = ImageOps.grayscale(im).convert('RGB')
        im = Image.blend(im, Image.new('RGB', (W, H), (110, 90, 60)), 0.12)
    elif look == 'sepia':
        im = ImageOps.grayscale(im).convert('RGB')
        im = Image.blend(im, Image.new('RGB', (W, H), (160, 110, 60)), 0.28)
    elif look == 'desat':
        g_ = ImageOps.grayscale(im).convert('RGB')
        im = Image.blend(im, g_, 0.75)
        im = Image.blend(im, Image.new('RGB', (W, H), (90, 85, 100)), 0.12)
    elif look == 'warm':
        im = Image.blend(im, Image.new('RGB', (W, H), (255, 170, 80)), 0.07)
    elif look == 'cold':
        im = Image.blend(im, Image.new('RGB', (W, H), (40, 60, 140)), 0.14)
    im = vignette_fast(im)
    # HUD
    if sh['hud']:
        clock_s = sh['clock'](t) if callable(sh['clock']) else sh['clock']
        cnt_v = sh['cnt'](t) if callable(sh['cnt']) else sh['cnt']
        tag_s = sh['tag'] if t < 4.0 else None
        sub = sub_state(S, t) if sh['sub'] else None
        key = (tag_s, clock_s, cnt_v, sub, True)
        ov = hud_overlay(key, S, t)
        im.paste(ov, (0, 0), ov)
    elif sh['sub']:
        sub = sub_state(S, t)
        if sub:
            ov = hud_overlay((None, None, None, sub, False), S, t); im.paste(ov, (0, 0), ov)
    # transitions
    tr = sh['trans']
    if tr == 'flash' and t < 0.3:
        im = Image.blend(im, Image.new('RGB', (W, H), (255, 255, 255)), 1 - t / 0.3)
    elif tr == 'fade' and t < 0.4:
        im = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), im, t / 0.4)
    elif tr == 'whip' and t < 0.25:
        k = 1 - E(t / 0.25)
        im = im.filter(ImageFilter.BoxBlur(int(30 * k) + 1))
        im2 = Image.new('RGB', (W, H)); im2.paste(im, (int(W * 0.25 * k), 0)); im = im2
    if T - t < 1 / FPS * 1.5 and idx == len(tl) - 1:
        pass
    return im

_vig = None
def vignette_fast(im):
    global _vig
    if _vig is None:
        y, x = np.mgrid[0:H, 0:W]
        d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
        _vig = np.clip(1 - (d - 0.75) * 0.35, 0.72, 1)[..., None].astype(np.float32)
    a = np.asarray(im).astype(np.float32) * _vig
    return Image.fromarray(a.astype(np.uint8))

def render_range(args):
    a, b, out = args
    if os.path.exists(out): return out
    tl, total = build()
    final, out = out, out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for gi in range(a, b):
        p.stdin.write(frame(tl, gi).tobytes())
    p.stdin.close(); p.wait()
    os.rename(out, final)
    return final

if __name__ == '__main__':
    import multiprocessing as mp
    mode = sys.argv[1]
    tl, total = build()
    if mode == 'info':
        for g, S in tl:
            print(f"{S.sh['id']:6s} {g:7.2f} {S.T:5.2f}")
        print('TOTAL', total)
    elif mode == 'still':
        os.makedirs(os.path.join(HERE, 'test'), exist_ok=True)
        for sid in sys.argv[2:]:
            name, _, frac = sid.partition('@')
            for g, S in tl:
                if S.sh['id'] == name:
                    tt = g + S.T * float(frac or 0.5)
                    try:
                        frame(tl, int(tt * FPS)).save(os.path.join(HERE, 'test', f'{name}_{frac or "0.5"}.png'))
                    except Exception as e:
                        import traceback; tb = traceback.extract_tb(e.__traceback__)
                        print('ERR', name, type(e).__name__, e, [f'{x.name}:{x.lineno}' for x in tb[-3:]])
    elif mode == 'audio':
        mix_audio(tl, total, os.path.join(HERE, 'out_audio.wav'))
    elif mode == 'video':
        nf = int(total * FPS)
        start = int(float(sys.argv[2]) * FPS) if len(sys.argv) > 2 else 0
        end = min(nf, int(float(sys.argv[3]) * FPS)) if len(sys.argv) > 3 else nf
        nch = 32
        os.makedirs(os.path.join(HERE, 'parts'), exist_ok=True)
        step = math.ceil((end - start) / nch)
        jobs = [(start + i * step, min(end, start + (i + 1) * step), os.path.join(HERE, 'parts', f'p{i:02d}.mp4')) for i in range(nch)
                if start + i * step < end]
        with mp.Pool(4) as pool:
            outs = pool.map(render_range, jobs, chunksize=1)
        with open(os.path.join(HERE, 'parts', 'list.txt'), 'w') as f:
            for o in outs: f.write(f"file '{o}'\n")
        mix_audio(tl, total, os.path.join(HERE, 'out_audio.wav'))
        a0 = start / FPS
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(HERE, 'parts', 'list.txt'),
                        '-ss', str(a0), '-i', os.path.join(HERE, 'out_audio.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-shortest', sys.argv[4] if len(sys.argv) > 4 else os.path.join(HERE, 'out.mp4')], check=True)
