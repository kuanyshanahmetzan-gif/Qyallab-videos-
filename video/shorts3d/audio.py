"""3D Shorts дыбысы: ескі видеолардың дауысынан қиып алады (кредитсіз), эффектілерді осы жерде синтездейді.
Қолдану: python3 audio.py <OLD>   (OLD = ескі видеолардың қалтасы: public/audio, video/*/timeline.json, out/*-voice.wav)
Шығады: data/<short>.json (сөз уақыттары, ауыз қимылы, оқиғалар) және ../../out/shorts3d/<short>.m4a"""
import sys, os, json, re, subprocess, numpy as np
OLD = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, '../../out/shorts3d'); os.makedirs(OUT, exist_ok=True)
SR = 44100; rng = np.random.default_rng(3)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
A = OLD + '/public/audio/eger-sen-ote-akyldy-bolsan/'
_c = {}
def src(k):
    if k not in _c: _c[k] = load(k)
    return _c[k]
TL = {n: json.load(open(f'{OLD}/video/{n}/timeline.json')) for n in ('eger-sen', 'auyrmasan', 'zatqa')}
def clip(n, i, w0=0):
    """i-ші репликаның дыбысы + сөз уақыттары (сөз уақыты жоқ болса, дыбыс қуатына қарап бөледі)"""
    l = TL[n]['lines'][i]; s, e = l['start'], l['end']; words = l['text'].split()
    if w0: words = words[w0:]; s = l['words'][w0][0]
    if n == 'eger-sen': x = src(A + f"{l['scene']}.mp3"); o = TL[n]['scene_start'][l['scene']]
    else: x = src(f'{OLD}/out/{n}-voice.wav'); o = 0
    a = max(0, s - o - .04); y = x[int(a * SR):int((e - o + .08) * SR)].copy()
    h = SR // 100; r = np.sqrt(np.convolve(y ** 2, np.ones(882) / 882, 'same')[::h]); act = r > .06 * np.percentile(r, 97); idx = np.where(act)[0]
    y = y[max(0, idx[0] - 4) * h:(idx[-1] + 9) * h]; act = act[max(0, idx[0] - 4):idx[-1] + 9]
    y[:300] *= np.linspace(0, 1, 300); y[-1200:] *= np.linspace(1, 0, 1200)
    if 'words' in l: sh = s - (a + o) - max(0, idx[0] - 4) / 100; ws = [[p - s + sh, q - s + sh] for p, q in l['words'][w0:]]
    else:
        c = np.cumsum(act) / act.sum(); W = np.cumsum([0] + [len(re.sub(r'\W', '', w)) + 1.2 for w in words]); W = W / W[-1]
        t = [float(np.searchsorted(c, min(v, .9999)) / 100) for v in W]; ws = [[t[k], t[k + 1]] for k in range(len(words))]
    y = y * (.16 / np.sqrt(np.mean(y[np.abs(y) > .01] ** 2)))
    return dict(who=l.get('role') or l['who'], text=' '.join(words)), y, ws
# ---------- эффектілер
tt = lambda d: np.arange(int(d * SR)) / SR
nz = lambda d: rng.standard_normal(int(d * SR))
def band(x, lo, hi): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
def fade(x, a=.02, b=.1): x = x.copy(); i, j = max(1, int(a * SR)), max(1, int(b * SR)); x[:i] *= np.linspace(0, 1, i); x[-j:] *= np.linspace(1, 0, j); return x
def bell(f=1320, d=1.2): t = tt(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 3), (2.01, .5, 5), (2.98, .3, 8)))
def pop(f=300): t = tt(.13); return np.sin(2 * np.pi * (f + 3800 * t) * t) * np.exp(-t / .035)
def thud(f=70, d=.4): t = tt(d); return np.sin(2 * np.pi * f * t * (1 + .6 * np.exp(-t / .03))) * np.exp(-t / .09) + band(nz(d), 100, 900) * np.exp(-t / .02) * .5
def whoosh(d=.45, lo=400, hi=3500): return band(nz(d), lo, hi) * np.sin(np.pi * np.linspace(0, 1, int(d * SR))) ** 2
def sparkle(d=1.2):
    x = np.zeros(int(d * SR))
    for k in range(14): a = int(k * d * .05 * SR); b = bell([1760, 2093, 2637, 3136, 3520][k % 5], .35) * (.5 + .5 * (k % 3) / 2); b = b[:len(x) - a]; x[a:a + len(b)] += b
    return fade(x, .005, .3)
def boing(f=170): t = tt(.55); return np.sin(2 * np.pi * np.cumsum(f * (1 + .55 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 5) + .8 * t)) / SR) * np.exp(-t * 6)
def tick(f=2100): t = tt(.05); return np.sin(2 * np.pi * f * t) * np.exp(-t / .005) + band(nz(.05), 1500, 7000) * np.exp(-t / .003) * .4
def shutter(): x = np.zeros(int(.16 * SR)); k = tick(1500); x[:len(k)] += k; x[3200:3200 + len(k)] += k * .7; return x + band(nz(.16), 2000, 6000) * .12 * np.exp(-tt(.16) / .05)
def crowd(d, a=.4): n = int(d * SR); m = np.interp(np.arange(n), np.linspace(0, n, 24), rng.uniform(.6, 1, 24)); return fade(sum(band(nz(d), f, f * 1.7) * g for f, g in ((420, 1), (800, .8), (1500, .4)))* m, a, min(d * .5, 1.2))
def whistle(d=.8): t = tt(d); return fade(np.sin(2 * np.pi * 2900 * t + 5 * np.sin(2 * np.pi * 38 * t)) + .3 * band(nz(d), 2500, 4500), .01, .06)
def pages(d): x = np.zeros(int(d * SR)); 
def scribble(d): t = tt(d); return fade(band(nz(d), 1800, 6000) * np.clip(np.sin(2 * np.pi * 9 * t), 0, 1) ** 1.5, .02, .05)
def gasp(d=.6): t = tt(d); return fade(band(nz(d), 700, 3200) * (t / d) ** 1.4, .02, .08)
def birds(d):
    x = np.zeros(int(d * SR))
    for _ in range(int(d * 2)): t = tt(.1); b = np.sin(2 * np.pi * (rng.uniform(2800, 4200) * t + 3000 * t ** 2)) * np.sin(np.pi * t / .1); a = int(rng.uniform(0, d - .2) * SR); x[a:a + len(b)] += b
    return x
def leaves(d=.7): return fade(band(nz(d), 1500, 7000) * (.4 + .6 * np.abs(np.sin(np.arange(int(d * SR)) / 700))), .01, .4)
class Mix:
    def __init__(s, name): s.name, s.t, s.v, s.fx, s.lines, s.ev = name, .12, [], [], [], {}
    def say(s, n, i, gap=.12, w0=0, key=None):
        l, y, w = clip(n, i, w0); s.v.append((s.t, y)); l.update(start=round(s.t, 3), end=round(s.t + len(y) / SR, 3), words=[[round(s.t + a, 3), round(s.t + b, 3)] for a, b in w]); s.lines.append(l)
        s.t += len(y) / SR + gap; return l
    def fxat(s, t, x, db): x = x / (np.sqrt(np.mean(x[np.abs(x) > 1e-3 * np.abs(x).max()] ** 2)) + 1e-9) * .16 * 10 ** (db / 20); s.fx.append((t, x))
    def save(s, tail=.5):
        T = round(s.t + tail, 2); N = int(T * SR); v = np.zeros(N); f = np.zeros(N)
        for buf, L in ((v, s.v), (f, s.fx)):
            for t, x in L: a = max(0, int(t * SR)); x = x[:N - a]; buf[a:a + len(x)] += x
        h = SR // 30; r = np.array([np.sqrt(np.mean(v[k * h:(k + 1) * h] ** 2) + 1e-12) for k in range(int(T * 30))]); r = np.clip(r / np.percentile(r, 95), 0, 1.2)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'alimiter=limit=0.9,loudnorm=I=-14:TP=-1.2:LRA=11', '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '192k', f'{OUT}/{s.name}.m4a'], input=(v + f).astype(np.float32).tobytes(), check=True)
        json.dump(dict(dur=T, lines=s.lines, ev=s.ev, mouth=[round(float(q), 2) for q in r]), open(f'{D}/data/{s.name}.json', 'w'), ensure_ascii=False)
        print(s.name, T); [print('  ', l['start'], l['end'], l['who'], l['text'][:70]) for l in s.lines]; print('  ', s.ev)
W = lambda l, k: l['words'][k][0]
# ================= 1. IQ 300
m = Mix('iq300'); E = 'eger-sen'
a = m.say(E, 0, .3); m.ev['iq'] = W(a, 5); m.fxat(m.ev['iq'], sparkle(), -9); m.fxat(m.ev['iq'], thud(60), -4); m.fxat(m.t - .3, whoosh(), -10)
a = m.say(E, 23, .1); [m.fxat(a['start'] + k * .5, tick(1900 - 300 * (k % 2)), -13) for k in range(6)]
a = m.say(E, 24, .15); m.ev['write'] = a['start'] + .9; m.fxat(m.ev['write'], scribble(1.5), -13); m.ev['close'] = a['end'] - .35; m.fxat(m.ev['close'], thud(120, .25), -7)
a = m.say(E, 25, .15); m.fxat(a['start'], bell(1568, .9), -14)
a = m.say(E, 26, .15); m.ev['stamp'] = W(a, len(a['words']) - 1); m.fxat(m.ev['stamp'], thud(55, .5), 0); m.fxat(m.ev['stamp'] - .3, whoosh(.3), -10)
a = m.say(E, 27, .15); m.fxat(a['start'] - .15, whoosh(.3), -10)
a = m.say(E, 28, .1); m.ev['pen'] = m.t + .1; m.fxat(m.t + .1, scribble(.6), -10); m.fxat(m.t + .85, boing(110), -9); m.fxat(m.t + 1.35, scribble(.35), -14); m.t += 2.0
m.ev['shock'] = m.ev['pen'] + 1.0
a = m.say(E, 29, .1); [m.fxat(a['start'] + .5 + k * .45, shutter(), -7) for k in range(6)]; m.ev['cams'] = a['start']
a = m.say(E, 30, .2); m.ev['score'] = W(a, 3); m.fxat(m.ev['score'], bell(1320), -8); m.fxat(m.ev['score'] + .1, sparkle(), -13)
a = m.say(E, 63, .1); m.ev['cta'] = a['start']; m.fxat(a['start'] - .2, whoosh(), -11)
a = m.say(E, 64, .2); m.ev['sub'] = a['end'] - 1.0; m.fxat(m.ev['sub'], pop(), -7); m.fxat(m.ev['sub'] + .35, bell(1760, .9), -11)
m.save(.7)
# ================= 2. Екпе
m = Mix('ekpe'); E = 'auyrmasan'
a = m.say(E, 0, .2); m.ev['h1'] = W(a, 5); m.ev['h2'] = W(a, 7); m.ev['h3'] = W(a, 9); [m.fxat(m.ev[k], x, -8) for k, x in (('h1', boing(260)), ('h2', whoosh(.5, 1500, 6000)), ('h3', thud(65)))]
a = m.say(E, 21, .1); m.ev['s1'] = a['start']; m.fxat(a['start'] - .25, whoosh(), -11)
a = m.say(E, 22, .1)
a = m.say(E, 23, .3); m.ev['erlan'] = a['start']; m.fxat(a['start'] - .1, thud(80), -8)
m.ev['inj'] = m.t + .35; m.fxat(m.t, whoosh(.35), -10); m.fxat(m.ev['inj'], boing(240), -7); m.t += .9
a = m.say(E, 24, .15)
m.ev['inj2'] = m.t + .1; [m.fxat(m.t + .1 + k * .28, boing(240 + 40 * k), -8) for k in range(4)]; m.t += 1.25
a = m.say(E, 25, .15); m.ev['gul'] = a['start']; m.fxat(a['start'] - .05, gasp(), -10)
a = m.say(E, 26, .1); m.ev['tagy'] = a['start']; [m.fxat(a['start'] + .15 + k * .13, boing(260 + 30 * k), -10) for k in range(6)]; m.t += .35
a = m.say(E, 27, .1); m.ev['er2'] = a['start']; m.ev['fall'] = m.t + .15; m.fxat(m.t, whoosh(.5), -9); m.fxat(m.ev['fall'] + .45, thud(50, .6), 1); m.t += 1.35
a = m.say(E, 32, .1); m.ev['cta'] = a['start']; m.fxat(a['start'] - .2, whoosh(), -11)
a = m.say(E, 33, .1); m.ev['sub'] = a['start'] + .75; m.fxat(m.ev['sub'], pop(), -6); m.fxat(m.ev['sub'] + .3, bell(1760, .9), -11)
a = m.say(E, 34, .2); m.save(.6)
# ================= 3. Доп
m = Mix('dop'); E = 'zatqa'
a = m.say(E, 0, .25); m.ev['morph0'] = W(a, 4); m.fxat(m.ev['morph0'], sparkle(), -8); m.fxat(m.ev['morph0'], pop(), -6)
a = m.say(E, 21, .1); m.ev['match'] = W(a, 8); m.fxat(m.ev['match'] - .1, crowd(7.5), -20); m.fxat(m.ev['match'] + .1, whistle(.6), -16)
a = m.say(E, 22, .1); m.ev['asks'] = a['start']
a = m.say(E, 23, .1); m.ev['deal'] = a['start']; m.ev['morph'] = m.t + .15; m.fxat(m.t, sparkle(), -8); m.fxat(m.t + .15, pop(), -5); m.t += 1.3
a = m.say(E, 24, .1); print([(k, w, a['words'][k][0]) for k, w in enumerate(a['text'].split())])
T = a['text'].split(); g = [k for k, w in enumerate(T) if w.startswith('Гол')]; m.ev['kick'] = W(a, 1); m.ev['goal1'] = W(a, g[0]); m.ev['kick2'] = W(a, g[0] + 1); m.ev['goal2'] = W(a, g[1]); m.ev['third'] = W(a, g[1] + 1); m.ev['end24'] = a['end']; m.txt = a['text']
[(m.fxat(m.ev[k], thud(95, .3), -2), m.fxat(m.ev[k] + .03, whoosh(.6), -9)) for k in ('kick', 'kick2')]; [(m.fxat(m.ev[k], crowd(2.4, .06), -13)) for k in ('goal1', 'goal2')]
m.fxat(W(a, g[1] + 3), whoosh(.6), -9)
a = m.say(E, 25, .1); m.ev['sorry'] = a['start']; m.fxat(a['end'] - .5, crowd(2.6, .06), -11)
a = m.say(E, 26, .15); m.ev['win'] = a['start']; m.fxat(a['start'], crowd(a['end'] - a['start'], .1), -17); m.ev['up'] = a['end'] - .55; m.fxat(m.ev['up'], thud(90, .35), 0); m.fxat(m.ev['up'] + .05, whoosh(1.2), -7)
a = m.say(E, 27, .1); m.ev['sky'] = a['start']; m.fxat(a['start'] - .1, whoosh(2.4, 200, 1200), -15); m.fxat(a['start'] + .2, birds(1.6), -20); m.ev['tree'] = a['end'] + .25; m.fxat(a['end'] - .1, whoosh(.45), -8); m.fxat(m.ev['tree'], leaves(), -7); m.fxat(m.ev['tree'], thud(75), -3); m.t += 1.0
a = m.say(E, 28, .1); m.ev['tus'] = a['start']; m.fxat(a['start'], birds(2.0), -24)
a = m.say(E, 29, .35); m.ev['q'] = a['start']; m.fxat(a['end'] - .1, boing(130), -9)
a = m.say(E, 111, .2, w0=len(TL[E]['lines'][111]['text'].split()) - 3); m.ev['sub'] = a['start'] + .2; m.fxat(m.ev['sub'], pop(), -6); m.fxat(m.ev['sub'] + .35, bell(1760, .9), -11)
m.save(.7)
