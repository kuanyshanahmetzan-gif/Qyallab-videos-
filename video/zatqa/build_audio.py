"""Voice: cut every TTS take into lines by its word times and real pauses, pitch-shift the other speakers (free) -> timeline + mouth + out/zatqa-voice.wav"""
import json, os, subprocess, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'; ROOT = os.path.abspath(D + '../..') + '/'
A = ROOT + 'public/audio/zatqa/'; OUT = ROOT + 'out/'; os.makedirs(OUT, exist_ok=True); SR = 44100; GAP = 0.62
ROLE = {'Диктор': None, 'Айбек': 'aibek', 'Анасы': 'mama', 'Мұғалім': 'teacher', 'Ерлан': 'erlan', 'Әже': 'aje', 'Серік ағай': 'serik', 'Жүргізуші': 'driver', 'Қоян': 'rabbit', 'Қыз': 'kyz', 'Сатушы': 'satushy', 'Шәйнек': 'kettle', 'Қолшатыр': 'umbrella'}
V = {'aibek': (1.6, 1.02), 'erlan': (3.6, 1.04), 'serik': (-2.5, .97), 'driver': (-3.8, 1.0), 'rabbit': (2.4, .95), 'satushy': (-1.4, 1.05), 'kettle': (6, 1.05), 'umbrella': (-4.5, .92), 'teacher': (-.8, 1.0), 'aje': (-2.6, .94), 'kyz': (3.6, 1.04)}
CH = {'n0': (1, 2), 'n1': (3,), 'n2': (4,), 'n3': (5, 6), 'n4': (7, 8), 'n5': (9, 10), 'n6': (11,), 'n7': (12, 13), 'n8': (14, 15)}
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
# extra silence after a line (s): room for a gag, a transformation or a feeling
EX = {(1, 0): .9, (1, 1): 1.3, (1, 2): .3, (1, 3): .5, (2, 1): .4, (2, 2): 1.1, (2, 3): .4, (2, 4): .3, (2, 5): 1.1, (3, 1): .3, (3, 2): 1.1, (3, 3): .5, (3, 4): .4, (3, 5): .3, (3, 6): .4, (3, 7): 1.2, (3, 8): .6, (3, 9): .6, (4, 1): .2, (4, 2): .1, (4, 3): 1.1, (4, 4): .3, (4, 5): .7, (4, 6): 1.2, (4, 7): 1.3, (4, 8): .3, (4, 9): .8,
      (5, 1): 3.4, (5, 2): .5, (5, 3): .8, (5, 4): 1.1, (5, 5): .7, (5, 6): .7, (5, 7): .5, (6, 1): .3, (6, 2): 1.2, (6, 3): .3, (6, 4): .4, (6, 5): .4, (6, 6): 1.2, (6, 7): 1.3, (6, 8): .8, (7, 1): .3, (7, 2): 1.2, (7, 3): .4, (7, 4): 1.0, (7, 5): .5, (7, 6): .3, (7, 7): .4, (7, 8): 1.5, (7, 9): .8, (8, 1): .7, (8, 2): .8, (8, 3): 1.3, (8, 4): .9, (8, 5): .8,
      (9, 1): .5, (9, 2): 1.3, (9, 3): .5, (9, 4): .9, (9, 5): .4, (9, 6): .5, (9, 7): .4, (9, 8): 1.3, (9, 9): 1.1, (10, 1): .4, (10, 2): .8, (10, 3): .6, (10, 4): .4, (10, 5): .5, (10, 6): .6, (11, 1): .9, (11, 2): .8, (11, 3): .7, (11, 4): .5, (11, 5): .5, (11, 6): .7, (11, 7): .7, (11, 8): 1.6, (12, 1): .4, (12, 7): .5,
      (13, 1): .3, (13, 2): .6, (13, 3): .4, (13, 4): .6, (13, 5): .7, (13, 6): 1.8, (13, 7): 1.3, (13, 8): .7, (13, 9): .5, (14, 1): .4, (14, 2): .4, (14, 3): .4, (14, 4): .6, (14, 5): .3, (14, 6): .5, (14, 7): .3, (14, 8): .9, (14, 9): 1.6, (15, 1): 1.0}
wz = lambda s: s.strip().split()
def take(k, ls):
    """cut a take into its lines -> {(scene, idx): (sound, [(a, b) of words, from the start of the sound])}"""
    x = load(A + k + '.mp3'); T = len(x) / SR; ws = [w for w in json.load(open(D + f'words/{k}.json'))['words'] if not w['text'].startswith('[')]; P = [(0, 0)] + pauses(x) + [(T, T)]; q = 0; sp = []
    for l in ls:
        t = wz(l['text']); g = ws[q:q + len(t)]; assert [a['text'] for a in g] == t, (k, l['scene'], l['idx'], t, [a['text'] for a in g]); q += len(t); sp.append([[a['start'], min(a['end'], T)] for a in g])
    assert q == len(ws), (k, q, len(ws)); cut = [0.0]
    for a, b in zip(sp, sp[1:]):
        s0 = b[0][0]; c = [r for r in P if a[-1][0] + .1 < r[1] and s0 - .55 < r[1] < s0 + .3 and r[1] < b[0][1] + .2]
        if not c: print('no pause', k, s0); cut.append(s0 - .03); continue
        r0, r1 = max(c, key=lambda r: min(r[1] - r[0], .3) - abs(r[1] - s0)); cut.append(max(r1 - .07, (r0 + r1) / 2)); b[0][0] = r1; b[0][1] = max(b[0][1], r1 + .1); a[-1][1] = max(a[-1][0] + .15, min(a[-1][1], r0 + .05))
    cut.append(T); out = {}
    for l, w, c0, c1 in zip(ls, sp, cut, cut[1:]): out[(l['scene'], l['idx'])] = (x[int(c0 * SR):int(c1 * SR)].copy(), [(max(0, a - c0), b - c0) for a, b in w])
    return out
# lines re-voiced later keep their first text in 'old'; the new sound comes from the takes x0 (nur) and x1 (aru)
L0 = [dict(l, text=l.get('old', l['text'])) for l in L if (l['scene'], l['idx']) != (1, 0)]
clip = take('aru', [l for l in L0 if l['who'] == 'aru'])
for k, scs in CH.items(): clip.update(take(k, [l for l in L0 if l['who'] != 'aru' and l['scene'] in scs]))
for k, w in (('x0', 'nur'), ('x1', 'aru')): clip.update(take(k, [l for l in L if l['who'] == w and ('old' in l or (l['scene'], l['idx']) == (1, 0))]))
tl, scenes, allx, off, lv0 = [], [None], [], 0.0, {}
for i in range(1, 16):
    ls = [l for l in L if l['scene'] == i]; t0 = 0.0; parts = []
    for n, l in enumerate(ls):
        key = (i, l['idx']); role = ROLE[l['role']]; seg, w = clip[key]; r = 1.0
        if role in V: seg = shift(seg, *V[role]); r = 1 / V[role][1]
        if role == 'umbrella': seg = ff(seg, 'aecho=0.8:0.6:70|140:0.28|0.16,apad=pad_dur=0.3')
        h = SR // 50; f = seg[:len(seg) // h * h].reshape(-1, h).std(1); lv = 20 * np.log10(np.sqrt(np.mean(f[f > .12 * np.percentile(f, 95)] ** 2))); lv0[key] = lv; seg = seg * min(10 ** (float(np.clip(-17.5 - lv, -9, 11)) / 20), .95 / np.abs(seg).max()); seg = np.array(seg, np.float32); fd = int(.006 * SR); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        W = [[round(off + t0 + a * r, 3), round(off + t0 + b * r, 3)] for a, b in w]; tl.append(dict(scene=i, idx=l['idx'], who=l['who'], role=role, text=' '.join(wz(l['text'])), start=W[0][0], end=W[-1][1], words=W, bubble=bool(role))); parts.append(seg); t0 += len(seg) / SR
        if n < len(ls) - 1: g = np.zeros(int((.2 + EX.get(key, .15) * .58) * SR), np.float32); parts.append(g); t0 += len(g) / SR
    y = np.concatenate(parts); scenes.append(dict(start=round(off, 3), dur=round(len(y) / SR, 3))); allx += [y, np.zeros(int(GAP * SR), np.float32)]; off += len(y) / SR + int(GAP * SR) / SR
v = np.clip(np.concatenate(allx[:-1]), -1, 1); total = len(v) / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', OUT + 'zatqa-voice.wav'], input=v.astype(np.float32).tobytes(), check=True)
hop = SR // 30; rms = np.array([np.sqrt(np.mean(v[k * hop:(k + 1) * hop] ** 2) + 1e-12) for k in range(int(total * 30))]); rms = rms / (np.percentile(rms, 95) + 1e-9)
json.dump([round(float(min(1.5, r)), 3) for r in rms], open(D + 'mouth.json', 'w')); json.dump(dict(lines=tl, scenes=scenes, total=round(total, 3)), open(D + 'timeline.json', 'w'), ensure_ascii=False, indent=0)
print('total %.2f = %d:%02d' % (total, total // 60, total % 60), [s['dur'] for s in scenes[1:]])
for l in tl:
    d = sum(len(z) for z in l['text'].split()) / (l['end'] - l['start'])
    if not 6 < d < 19: print('odd rate', l['scene'], l['idx'], round(d, 1), l['text'][:40])
