"""Voice: cut every TTS take into lines by its word times and real pauses, pitch-shift the other speakers (free) -> timeline + mouth + out/artqa-voice.wav"""
import json, os, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; ROOT = os.path.abspath(D + '../..') + '/'
A = ROOT + 'public/audio/artqa/'; OUT = ROOT + 'out/'; os.makedirs(OUT, exist_ok=True); SR = 44100; GAP = 0.95
ROLE = {'Диктор': None, 'Айбек': 'aibek', 'Айбектер': 'all', 'Анасы': 'mama', 'Бөтен ана': 'mama2', 'Мұғалім': 'teacher', 'Ерлан': 'erlan', 'Екілік': 'ekilik', 'Ұялшақ': 'uyal', 'Мүлт': 'mult', 'Тәтті': 'tatti', 'Ашушаң': 'ashu', 'Үнсіз': 'unsiz', 'Көрші': 'korshi', 'Жүргізуші': 'driver', 'Директор': 'director'}
# (semitones, tempo): all Aibeks are the same voice, each a shade different
V = {'aibek': (1.6, 1.02), 'erlan': (3.6, 1.04), 'teacher': (-2.2, 1.0), 'director': (-3.6, 1.02), 'driver': (-4.2, 1.0), 'korshi': (-1.4, 1.05), 'ekilik': (.8, .97), 'uyal': (2.5, 1.0), 'mult': (1.2, 1.05), 'tatti': (2.9, 1.05), 'ashu': (.4, 1.07), 'unsiz': (.5, .95)}
TAKES = ['aru'] + [f'n{k}' for k in range(11)]
L = json.load(open(D + 'lines.json'))
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def ff(x, af): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32)
def shift(x, st, t): return ff(x, f'rubberband=pitch={2 ** (st / 12):.5f}:tempo={t}:pitchq=quality:transients=smooth:formant=shifted,aresample={SR}')
def pauses(x):
    h = SR // 100; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, 'same')[::h]) + 1e-6); q = list(e < np.percentile(e, 90) - 28) + [False]; out = []; a = None
    for k, v in enumerate(q):
        if v and a is None: a = k
        if not v and a is not None:
            if k - a >= 4: out.append((a / 100, k / 100))
            a = None
    return out
# silence after a line (s): room for a gag, a press of the button or a feeling; everything else gets DEF
DEF = .34
EX = {(1, 1): .75, (1, 2): 1.6, (1, 3): .7, (1, 4): .55, (1, 5): .5, (2, 1): .55, (2, 2): .45, (2, 3): .9, (2, 4): .8, (3, 1): .3, (3, 2): .9, (3, 3): .6, (3, 4): .5, (3, 5): .4, (3, 6): 2.3, (3, 7): .45, (3, 8): .8, (3, 9): .6, (4, 1): .5, (4, 2): 1.4, (4, 3): .4, (4, 4): .7, (4, 5): 1.0, (4, 6): 1.3, (4, 7): .5, (4, 8): .7, (4, 9): .7, (4, 10): .5,
      (5, 1): .7, (5, 2): 1.0, (5, 3): .8, (5, 4): 1.5, (5, 5): .5, (5, 6): .6, (5, 7): .8, (5, 8): 1.7, (6, 1): .5, (6, 2): .5, (6, 3): .9, (6, 4): .5, (6, 5): .9, (7, 1): .7, (7, 2): .4, (7, 3): .4, (7, 4): .5, (7, 5): .7, (7, 6): .9, (7, 7): .6, (7, 8): .9, (7, 9): 1.3, (7, 10): .9, (8, 1): .6, (8, 2): .8, (8, 3): .7, (8, 4): .9, (8, 5): .8, (8, 6): .8,
      (9, 1): .6, (9, 2): .7, (9, 3): .9, (9, 4): .8, (9, 5): .4, (9, 6): .4, (9, 7): 1.0, (9, 8): 2.6, (10, 1): .45, (10, 2): .4, (10, 3): 1.5, (10, 4): .15, (10, 5): 1.1, (10, 6): .5, (10, 7): .6, (10, 8): .7, (10, 9): .5, (10, 10): .5, (10, 11): .8, (10, 12): .3, (10, 13): .6, (10, 14): .9, (10, 15): .4, (10, 16): 1.0,
      (11, 1): .9, (11, 2): .5, (11, 3): 1.6, (11, 4): 1.3, (11, 5): 1.2, (12, 1): 1.0, (12, 2): .7, (12, 3): .9, (12, 4): .8, (12, 5): .8, (12, 6): .8, (12, 7): .8, (12, 8): .8, (12, 9): .8, (13, 1): .7, (13, 2): .9, (13, 3): .8, (13, 4): 1.4, (13, 5): .9, (13, 6): .9, (13, 7): .8, (13, 8): 1.4, (13, 9): .9, (13, 10): .8, (14, 1): .5, (14, 2): .8, (14, 3): .5, (14, 4): .9, (14, 5): .8, (14, 6): 1.0, (14, 7): .8, (14, 8): .5, (14, 9): .7,
      (14, 10): .5, (14, 11): .7, (14, 12): .5, (14, 13): .7, (14, 14): .5, (14, 15): .5, (14, 16): .3, (14, 17): .5, (14, 18): .7, (14, 19): .8, (14, 20): 1.0, (14, 21): .8, (14, 22): .5, (15, 1): .8, (15, 2): .6, (15, 3): .8, (15, 4): .9, (15, 5): .8, (15, 6): .8, (15, 7): 2.2, (15, 8): .9, (15, 9): 1.1}
# silence put inside a long line after its n-th word (0-based, -1 = nothing): beats for the picture
INS = {(1, 1): {5: 0.35, 10: 0.15, 13: 0.15}, (1, 2): {3: 0.3, 7: 0.5}, (1, 3): {1: 0.5, 5: 0.9}, (2, 2): {5: 0.2, 9: 0.4, 11: 0.3}, (2, 4): {6: 0.3, 7: 0.3, 8: 0.3, 11: 0.3, 15: 0.4}, (2, 5): {3: 0.5, 8: 0.4}, (3, 3): {0: 0.7, 4: 0.4}, (3, 5): {2: 0.4, 6: 0.4}, (3, 9): {2: 0.3, 5: 0.2, 7: 0.4}, (3, 10): {2: 0.5, 8: 0.6, 12: 0.4}, (4, 1): {6: 0.6, 10: 0.3}, (4, 5): {1: 0.3, 5: 0.6}, (4, 8): {2: 0.5, 3: 0.5, 5: 0.3}, (4, 9): {2: 0.3, 4: 0.4, 6: 0.6, 9: 0.2, 11: 0.4, 12: 0.6, 14: 0.4}, (4, 11): {3: 0.3, 6: 0.4, 10: 0.5}, (5, 3): {1: 0.3, 4: 0.4}, (5, 4): {4: 0.3, 9: 0.3}, (5, 8): {0: 0.4, 3: 0.3, 6: 0.5, 12: 0.6}, (6, 4): {1: 0.3, 6: 0.5, 12: 0.4}, (6, 6): {2: 0.4, 4: 0.4, 10: 0.3}, (7, 7): {2: 0.4, 5: 0.4, 11: 0.3}, (7, 9): {2: 0.4, 8: 0.4, 13: 0.4}, (8, 2): {1: 0.3, 5: 0.3, 8: 0.3, 12: 0.3}, (8, 3): {2: 0.5, 7: 0.3, 9: 0.6, 13: 0.7, 20: 0.5}, (8, 5): {6: 0.5}, (9, 4): {2: 0.5}, (9, 8): {3: 0.4, 6: 0.4}, (9, 9): {3: 0.4, 5: 0.4, 8: 0.5, 14: 0.5}, (10, 7): {0: 0.5, 2: 0.5, 6: 0.4, 11: 0.4}, (10, 8): {5: 0.4, 6: 0.3, 7: 0.3, 8: 0.5, 10: 0.4, 12: 0.4}, (10, 11): {4: 0.4, 7: 0.4}, (10, 15): {3: 0.3, 6: 0.5}, (10, 17): {4: 0.6, 8: 0.6}, (11, 1): {0: 0.5, 4: 0.4}, (11, 2): {2: 0.3, 5: 0.3, 8: 0.4}, (11, 5): {2: 0.5, 5: 0.5, 9: 0.6}, (11, 6): {5: 0.6, 12: 0.7}, (12, 3): {2: 0.4, 6: 0.5}, (12, 5): {1: 0.3, 4: 0.3, 8: 0.5}, (12, 7): {1: 0.4, 4: 0.4, 9: 0.4, 15: 0.4}, (12, 8): {3: 0.4, 11: 0.4, 14: 0.4}, (12, 10): {4: 0.3, 8: 0.4, 12: 0.7}, (13, 1): {3: 0.5, 8: 0.4, 9: 0.4, 14: 0.5}, (13, 2): {6: 0.5, 15: 0.4, 19: 0.4}, (13, 5): {3: 0.8}, (13, 6): {1: 0.4, 6: 0.3, 8: 0.4}, (13, 8): {1: 0.5}, (13, 11): {5: 0.7}, (14, 3): {3: 0.3}, (14, 6): {5: 0.4, 10: 0.5}, (14, 7): {4: 0.3, 7: 0.3, 13: 0.6, 15: 0.5}, (14, 10): {6: 0.3, 9: 0.4}, (14, 14): {2: 0.3, 8: 0.5}, (14, 19): {2: 0.3, 6: 0.3, 11: 0.3, 14: 0.4}, (14, 21): {0: 0.7, 4: 0.4}, (14, 23): {2: 0.4, 7: 0.4, 16: 0.4, 19: 0.4}, (15, 1): {5: 0.4, 6: 0.4, 7: 0.25, 8: 0.25, 9: 0.25, 10: 0.3, 11: 0.6}, (15, 3): {2: 0.4, 10: 0.5}, (15, 6): {1: 0.6}, (15, 8): {3: 0.6, 8: 0.4}, (15, 9): {0: 0.4, 2: 0.3}, (15, 10): {5: 0.5, 12: 0.4, 21: 0.4, 25: 0.5}}
wz = lambda s: s.strip().split()
def take(k, ls):
    """cut a take into its lines -> {(scene, idx): (sound, [(a, b) of words, from the start of the sound])}"""
    x = load(A + k + '.mp3'); T = len(x) / SR; ws = [w for w in json.load(open(D + f'words/{k}.json'))['words'] if not w['text'].startswith('[')]; P = [(0, 0)] + pauses(x) + [(T, T)]; q = 0; sp = []
    for l in ls:
        t = wz(l.get('say', l['text'])); g = ws[q:q + len(t)]; assert [a['text'] for a in g] == t, (k, l['scene'], l['idx'], t, [a['text'] for a in g]); q += len(t); sp.append([[a['start'], min(a['end'], T)] for a in g])
    assert q == len(ws), (k, q, len(ws)); cut = [0.0]
    for a, b in zip(sp, sp[1:]):
        s0 = b[0][0]; c = [r for r in P if a[-1][0] + .1 < r[1] and s0 - .55 < r[1] < s0 + .3 and r[1] < b[0][1] + .2]
        if not c: print('no pause', k, s0); cut.append(s0 - .03); continue
        r0, r1 = max(c, key=lambda r: min(r[1] - r[0], .3) - abs(r[1] - s0)); cut.append(max(r1 - .07, (r0 + r1) / 2)); b[0][0] = r1; b[0][1] = max(b[0][1], r1 + .1); a[-1][1] = max(a[-1][0] + .15, min(a[-1][1], r0 + .05))
    cut.append(T); out = {}
    for l, w, c0, c1 in zip(ls, sp, cut, cut[1:]): out[(l['scene'], l['idx'])] = (x[int(c0 * SR):int(c1 * SR)].copy(), [(max(0, a - c0), b - c0) for a, b in w])
    return out
clip = {}
for k in TAKES:
    if not os.path.exists(A + k + '.mp3'): print('NO TAKE', k); clip.update({(l['scene'], l['idx']): (np.random.default_rng(1).normal(0, .1, int((len(l['text']) / 14 + .3) * SR)).astype(np.float32), [(j * .3, j * .3 + .25) for j in range(len(wz(l['text'])))]) for l in L if l.get('take') == k}); continue
    clip.update(take(k, [l for l in L if l.get('take') == k]))
for l in L:      # repeated words use the sound that is already there
    if 'same' in l: x, w = clip[tuple(l['same'])]; n = len(wz(l['text'])); clip[(l['scene'], l['idx'])] = (x if n == len(w) else x[:int((w[n - 1][1] + min(.1, (w[n][0] - w[n - 1][1]) / 2 + .02)) * SR)].copy(), w[:n])
def beats(seg, w, ins):
    """silence inside a line, at the quietest point between two words"""
    for k in sorted(ins, reverse=True):
        if k + 1 >= len(w): print('no such word', k, w[-1]); continue
        a, b = int(max(w[k][0] + .1, w[k][1] - .16) * SR), int((w[k + 1][0] + .03) * SR); e = np.convolve(seg[a:b] ** 2, np.ones(441) / 441, 'same'); p = a + int(np.argmin(e)); f = int(.012 * SR); q = seg[:p].copy(); r = seg[p:].copy(); q[-f:] *= np.linspace(1, 0, f); r[:f] *= np.linspace(0, 1, f); d = ins[k]
        seg = np.concatenate([q, np.zeros(int(d * SR), np.float32), r]); c = p / SR; w = [(s, min(z, c)) if j <= k else (max(s, c + .01) + d, z + d) for j, (s, z) in enumerate(w)]
    return seg, w
tl, scenes, allx, off, lv0 = [], [None], [], 0.0, {}
for i in range(1, 16):
    ls = [l for l in L if l['scene'] == i]; t0 = 0.0; parts = []
    for n, l in enumerate(ls):
        key = (i, l['idx']); role = ROLE[l['role']]; seg, w = clip[key]; r = 1.0
        if key == (10, 13):      # one «Мен!» becomes four pupils
            y = np.zeros(int(2.3 * SR), np.float32); w4 = []
            for j, (st, sp) in enumerate(((1.4, 1.0), (2.8, 1.04), (.3, .98), (2.1, 1.02))): z = shift(seg, st, sp); a = int(j * .46 * SR); y[a:a + len(z)] += z[:len(y) - a]; w4.append((j * .46 + w[0][0], j * .46 + .4))
            seg, w = y, w4
        elif role == 'all':      # a choir of Aibeks
            y = np.zeros(int(len(seg) * 1.12), np.float32)
            for j, (st, sp) in enumerate(((1.6, 1.0), (2.8, 1.02), (.3, .97), (3.4, .99), (-.4, 1.01))): z = shift(seg, st, sp); a = int((0, .03, .05, .02, .07)[j] * SR); m = min(len(z), len(y) - a); y[a:a + m] += z[:m] * (1 if j == 0 else .7)
            seg = y
        elif role in V: seg = shift(seg, *V[role]); r = 1 / V[role][1]; w = [(a * r, b * r) for a, b in w]
        if key in INS: seg, w = beats(np.array(seg, np.float32), w, INS[key])
        if role == 'mama2': seg = ff(seg, 'aecho=0.8:0.5:60|120:0.25|0.14,lowpass=f=5200,apad=pad_dur=0.3')
        r = 1.0
        h = SR // 50; f = seg[:len(seg) // h * h].reshape(-1, h).std(1); lv = 20 * np.log10(np.sqrt(np.mean(f[f > .12 * np.percentile(f, 95)] ** 2))); lv0[key] = lv; seg = seg * min(10 ** (float(np.clip(-17.5 - lv, -9, 11)) / 20), .95 / np.abs(seg).max()); seg = np.array(seg, np.float32); fd = int(.006 * SR); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        W = [[round(off + t0 + a * r, 3), round(off + t0 + b * r, 3)] for a, b in w]; tl.append(dict(scene=i, idx=l['idx'], who=l['who'], role=role, text=' '.join(wz(l['text'])), start=W[0][0], end=W[-1][1], words=W, bubble=bool(role))); parts.append(seg); t0 += len(seg) / SR
        if n < len(ls) - 1: g = np.zeros(int(EX.get(key, DEF) * SR), np.float32); parts.append(g); t0 += len(g) / SR
    y = np.concatenate(parts); scenes.append(dict(start=round(off, 3), dur=round(len(y) / SR, 3))); allx += [y, np.zeros(int(GAP * SR), np.float32)]; off += len(y) / SR + int(GAP * SR) / SR
v = np.clip(np.concatenate(allx[:-1]), -1, 1); total = len(v) / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', OUT + 'artqa-voice.wav'], input=v.astype(np.float32).tobytes(), check=True)
hop = SR // 30; rms = np.array([np.sqrt(np.mean(v[k * hop:(k + 1) * hop] ** 2) + 1e-12) for k in range(int(total * 30))]); rms = rms / (np.percentile(rms, 95) + 1e-9)
json.dump([round(float(min(1.5, r)), 3) for r in rms], open(D + 'mouth.json', 'w')); json.dump(dict(lines=tl, scenes=scenes, total=round(total, 3)), open(D + 'timeline.json', 'w'), ensure_ascii=False, indent=0)
print('total %.2f = %d:%02d' % (total, total // 60, total % 60), [s['dur'] for s in scenes[1:]])
for l in tl:
    d = sum(len(z) for z in l['text'].split()) / (l['end'] - l['start'])
    if not 5 < d < 19: print('odd rate', l['scene'], l['idx'], round(d, 1), l['text'][:40])
