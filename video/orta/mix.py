"""Voice + effects + music -> out/orta-audio.m4a. The instruments and effects are the ones written for «Байдың баласы» (video/bai/mix.py, music.py)."""
import json, os, re, subprocess, sys, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; B = os.path.abspath(D + '../bai') + '/'; OUT = os.path.abspath(D + '../../out') + '/'; SR = 44100
sys.path.insert(0, B); import music as M
from multiprocessing.pool import ThreadPool
TL = json.load(open(D + 'timeline.json')); L = TL['lines']; N = int(TL['total'] * SR); rng = np.random.default_rng(7)
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', OUT + 'orta-voice.wav', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N]
sfx = np.zeros(N, np.float32); VR = float(np.sqrt(np.mean(voice[np.abs(voice) > 1e-3] ** 2)))
src = open(B + 'mix.py').read(); exec(src[src.index('def add('):src.index('S = lambda')]); exec(src[src.index('def cough()'):src.index('def dz(')])      # effect generators only
s = lambda i: L[i]['start']; e = lambda i: L[i]['end']
def w(i, word):      # same split of a line into words as the subtitles
    ws = L[i]['text'].split(); word = word.lower()
    if L[i].get('words'): return next(t[0] for x, t in zip(ws, L[i]['words']) if x.lower().startswith(word))
    wt = [len(x) + 2 + (2 if x[-1] in '.,!?:' else 0) for x in ws]; k = next(k for k, x in enumerate(ws) if x.lower().startswith(word.lower())); return s(i) + (e(i) - s(i)) * .97 * sum(wt[:k]) / sum(wt)
def amb(a, b, fn, db): add(a, fn(b - a), db)
def ticks(a, b, db=-15, step=1.0): [add(a + k * step, tick(2100 if k % 2 else 1700), db) for k in range(int((b - a) / step) + 1)]
_add = add
def add(t, x, db):
    x = np.asarray(x, np.float32); assert np.isfinite(x).all() and np.abs(x).max() > 0, ('bad effect', t, len(x), db); _add(t, x, db)
add(0, whoosh(.4), -13); add(.2, sparkle(1.0), -17); add(w(0, 'Керек') - .02, thud(70, .4), -6); add(s(1) - .25, vanish(), -14); add(w(1, 'отыз'), pop(), -12); add(w(1, 'бірінші'), pop(200), -11); add(s(2) - .1, tick(1500), -11)
add(s(3) - .15, whoosh(.5), -11); amb(s(3) - .1, s(5) - .2, rotor, -20); add(w(4, 'көшенің'), pop(), -13); add(w(4, 'арғы'), pop(200), -12); add(s(5) - .15, whoosh(.5), -11); add(s(5), sparkle(1.3), -16); ding(s(5) + .2, -14)
[add(s(6) - .05 + k * .45, scrub(.4), -20) for k in range(3)]; add(s(7) - .15, whoosh(.5), -11); add(s(7) + .1, creak(.4), -17); ticks(e(8) + .02, s(9) - .1, -10, .27); add(s(9), thud(80, .4), -6); add(s(9) + .45, vanish(), -14)
add(s(10) - .1, pop(180), -12); amb(s(11) - .1, w(11, 'Кешке'), scrub, -19); ding(s(11), -13); ding(w(11, 'Кешке'), -13, 1560); [ding(w(11, 'Болды') + k * .18, -13, 1760 + 300 * k, .5) for k in range(2)]
t = s(12) - .1
while t < e(13): add(t, heart_(), -18); t += 1.1
add(w(12, 'Сосын') - .3, click(), -12); amb(s(14) - .1, e(14) + 1.0, scrub, -23); add(s(14) - .1, sparkle(1.3), -14); add(e(14) + .2, claps(.9, 30), -18)
q = e(14) + 1.1; add(q, fade(birds(4.0)[int(.2 * SR):int(1.2 * SR)] + 1e-4 * noise(1.0), .1, .2), -24); [add(q + .3 + k * .28, thud(170, .16), -3) for k in range(3)]; amb(s(15) - .15, s(16) - .2, crowd_, -18); add(s(15) - .1, claps(1.9, 80), -19)
add(s(16) - .25, whoosh(.5), -11); add(s(16) + .05, pop(), -12); add(s(16) + .25, pop(420), -12); ding(w(16, 'шексіз'), -13); ding(w(16, 'орташа'), -13, 1560); add(w(16, 'Комментке') - .05, pop(), -10); ding(w(16, 'Комментке') + .1, -12, 1760)
# music: cheeky while he refuses, silence for the helper, tender, then a party
M.CUES.clear(); M.TOTAL = TL['total']; C = M.cue
M.hit(.02, [(M.HARP, j * .04, 60 + 12 * (j // 5) + (0, 2, 4, 7, 9)[j % 5], .6, 74) for j in range(15)], -3, 1.0, .8); M.boom(w(0, 'Керек'), 36, -3); C(s(1) - .1, s(3) - .2, M.sneak, 104, 0, tail=.4)
C(s(3) - .1, e(8) - .1, M.playful, 118, 0, tail=.3); C(e(8), s(9) - .05, M.tension, 120, -2, tail=.2); M.wah(s(9) + .3, -6); C(s(10) - .1, s(11) - .15, M.sneak, 100, -1, tail=.3); C(s(11) - .1, e(11) + .2, M.tender, 96, 0, tail=.8)
C(s(12) + .1, s(14) - .4, M.sad, 72, -1, tail=.9); C(s(14) - .15, e(14) + 1.05, M.playful, 126, 1, k=62, tail=.3); C(e(14) + 1.8, s(15) - .15, M.tension, 120, -4, tail=.2); M.fanfare(s(15) - .12, -3); C(s(15) + .7, TL['total'] - .3, M.funk, 112, 0, k=60, tail=.3)
bus = np.zeros((N + 4 * SR, 2), np.float32)
with ThreadPool(4) as p: xs = p.map(lambda q: M.render(q[4], q[1], q[2]), M.CUES, chunksize=1)
print('silent cues', [(round(q[0], 2), sorted({n[2] for n in q[4].n})) for q, x in zip(M.CUES, xs) if np.abs(x).max() == 0], 'bad sfx', int(np.isnan(sfx).sum()))
for (a, d, tail, db, c), x in zip(M.CUES, xs): m = np.abs(x).max(1); x = x / np.sqrt(np.mean(x[m > .05 * m.max()] ** 2)) * .1 * 10 ** (db / 20); x = np.tanh(x / .6) * .6; b = int(a * SR); n = min(len(x), len(bus) - b); bus[b:b + n] += x[:n]
mus = bus[:N].copy(); H = SR // 100; act = np.sqrt(np.convolve(voice ** 2, np.ones(H * 5) / (H * 5), 'same')[::H]) > VR * .06; g = np.zeros(len(act)); y = 0.
for k in range(len(act)): up = act[k:k + 12].any(); y += (float(up) - y) * (.25 if up else .03); g[k] = y
duck = np.interp(np.arange(N), np.arange(len(g)) * H, g); mus *= (VR / .1 * 10 ** ((-10 - 9 * duck) / 20))[:, None].astype(np.float32); sfx *= (10 ** (-3.5 * duck / 20)).astype(np.float32)
pan = np.stack([voice + sfx] * 2, 1) + mus; pan[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))[:, None]; pan *= .8 / np.abs(pan).max()
def loud(af, *o): return subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', af, *o], input=pan.astype(np.float32).tobytes(), capture_output=True, check=True).stderr.decode()
t = loud('loudnorm=print_format=json', '-f', 'null', '-'); I = float(json.loads(t[t.rindex('{'):])['input_i']); loud(f'volume={-14.5 - I:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled', '-c:a', 'aac', '-b:a', '192k', OUT + 'orta-audio.m4a')
act2 = np.abs(voice) > VR * .1; lv = lambda x: 20 * np.log10(np.sqrt(np.mean(x[act2] ** 2))); print('voice over music %.1f dB, over effects %.1f dB' % (lv(voice) - lv(mus.mean(1)), lv(voice) - lv(sfx)), 'gain', round(-14.5 - I, 1))
