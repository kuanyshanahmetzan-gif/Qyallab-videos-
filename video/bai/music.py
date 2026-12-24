"""Own score for the video: each scene gets a cue that fits what happens. Notes are written here, FluidSynth plays them with the free FluidR3 soundfont (MIT licence). -> out/bai-music.wav
needs: apt-get install fluidsynth fluid-soundfont-gm; pip install mido"""
import os, json, random, subprocess, tempfile, numpy as np, mido
from multiprocessing.pool import ThreadPool
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/home/user/Qyallab-videos-/out/'; SR = 44100; SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
TL = json.load(open(os.path.join(D, 'timeline.json'))); LN = {(l['scene'], l['idx']): l for l in TL['lines']}; TOTAL = TL['total'] + 3.2
S = lambda a, b: LN[(a, b)]['start']
E = lambda a, b: LN[(a, b)]['end']
def W(sc, i, word, occ=0):
    f = lambda q: q.strip('«»!?.,:;—…').lower()
    return [LN[(sc, i)]['words'][k][0] for k, x in enumerate(LN[(sc, i)]['text'].split()) if f(x).startswith(f(word))][occ]
PIANO, HARPSI, CEL, GLOCK, MBOX, VIBE, MAR, XYL, DULC, GTR, BASS, TREM, PIZZ, HARP, TIMP, STR, SLOW, CHOIR, TPT, TBN, HORN, BRASS, BSN, CLAR, FLUTE, DOMBRA, CELLO, DRUM = 0, 6, 8, 9, 10, 11, 12, 13, 15, 24, 32, 44, 45, 46, 47, 48, 49, 52, 56, 57, 60, 61, 70, 71, 73, 106, 42, -1
MAJ, MIN = (0, 4, 7), (0, 3, 7)
class Cue:
    def __init__(s, bpm): s.b = 60 / bpm; s.n = []; s.r = random.Random(4)
    def __call__(s, inst, beat, pitch, dur, vel=80):
        for p in (pitch if isinstance(pitch, (tuple, list)) else (pitch,)): s.n.append((max(0, beat * s.b + s.r.uniform(-.006, .006)), dur * s.b, inst, int(p), max(1, min(127, int(vel + s.r.uniform(-5, 5))))))
def render(c, d, tail=1.6):
    m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr); insts = sorted({n[2] for n in c.n}); free = [x for x in range(16) if x != 9]; ch = {i: 9 if i == DRUM else free.pop(0) for i in insts}; ev = []
    pan = {PIANO: 60, STR: 50, SLOW: 56, PIZZ: 80, HORN: 44, TPT: 78, GTR: 40, MAR: 86, GLOCK: 90, CLAR: 50, FLUTE: 76, HARP: 88, DOMBRA: 48, BSN: 74}
    for i, k in ch.items():
        if k != 9: tr.append(mido.Message('program_change', channel=k, program=i))
        tr += [mido.Message('control_change', channel=k, control=91, value=30 if i in (DRUM, BASS) else 62), mido.Message('control_change', channel=k, control=10, value=pan.get(i, 64))]
    for t, l, i, p, v in c.n: ev += [(t, 1, ch[i], p, v), (t + max(.05, l), 0, ch[i], p, 0)]
    now = 0
    for t, o, k, p, v in sorted(ev): q = int(t * 960); tr.append(mido.Message('note_on' if o else 'note_off', channel=k, note=p, velocity=v, time=q - now)); now = q
    with tempfile.TemporaryDirectory() as td:
        m.save(td + '/a.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.5', '-r', str(SR), '-T', 'wav', '-F', td + '/a.wav', SF, td + '/a.mid'], check=True, capture_output=True)
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', td + '/a.wav', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    n = int((d + tail) * SR); y = np.zeros((n, 2), np.float32); y[:min(n, len(x))] = x[:n]; e = np.ones(n); k = int(tail * SR); e[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 2; return y * e[:, None]
# «Father's theme»: returns tender, small and triumphant through the whole story
THEME = [[(7, 1), (12, 1), (14, .5), (16, 1.5)], [(16, 1.5), (14, .5), (12, 2)], [(9, 1), (12, 1), (14, .5), (12, 1.5)], [(14, 3), (7, 1)], [(7, 1), (12, 1), (14, .5), (16, 1.5)], [(19, 1.5), (16, .5), (14, 1), (12, 1)], [(9, 1), (12, .5), (14, .5), (16, 1), (14, 1)], [(14, 1.5), (11, .5), (12, 2)]]
CH = [(0, MAJ), (9, MIN), (5, MAJ), (7, MAJ), (0, MAJ), (9, MIN), (5, MAJ), (7, MAJ)]
def tri(k, ch, base=0): r = ch[0] - (12 if ch[0] > 6 else 0); return [k + base + r + x for x in ch[1]]
def dr(c, b, p, v): c(DRUM, b, p, .2, v)
def theme(c, bars, k, lead, vel, o=12, start=0):
    for j in range(start, bars):
        b = j * 4
        for p, l in THEME[j % 8]:
            for q in lead: c(q, b, k + o + p, l * .97, vel)
            b += l
def tender(c, bars, k=60, lead=(PIANO,), pad=SLOW, v=66, start=0):
    for j in range(bars):
        t = tri(k, CH[j % 8]); a = [t[0] - 12, t[2] - 12, t[0], t[1], t[2], t[1], t[0], t[2] - 12]
        for q in range(8): c(PIANO, j * 4 + q * .5, a[q], 1, v - 22)
        pad is not None and c(pad, j * 4, t, 4.1, v - 18)
    theme(c, bars, k, lead, v, start=start)
def sad(c, bars, k=57, v=62):
    P = [(0, MIN), (8, MAJ), (3, MAJ), (7, MIN)]; M = [[(12, 2), (15, 1), (14, 1)], [(12, 3), (8, 1)], [(10, 2), (7, 1), (10, 1)], [(7, 4)]]
    for j in range(bars):
        t = tri(k, P[j % 4]); c(SLOW, j * 4, t, 4.1, v - 16); c(CELLO, j * 4, t[0] - 12, 4, v - 12); b = j * 4; [c(PIANO, b + q, t[q % 3] + (12 if q == 3 else 0), 1.5, v - 20) for q in range(4)]
        for p, l in M[j % 4]: c(PIANO, b, k + 12 + p, l, v); b += l
def lonely(c, bars, k=57, v=62):
    M = [(12, 19), (15, 14), (8, 15), (7, 14)]; P = [(0, MIN), (3, MAJ), (8, MAJ), (7, MIN)]
    for j in range(bars): c(SLOW, j * 4, tri(k, P[j % 4])[::2], 4, v - 24); c(CEL, j * 4, k + 12 + M[j % 4][0], 2, v); c(CEL, j * 4 + 1.5, k + 12 + M[j % 4][1], 2.5, v - 8)
def playful(c, bars, k=60, v=74, lead=CLAR):
    P = [0, 7, 0, 5, 0, 7, 5, 0]; M = [[0, 4, 7, 4, 9, 7, 4, None], [7, 5, 2, 5, 7, None, 2, None], [0, 4, 7, 12, 9, 7, 4, None], [5, 9, 12, 9, 7, None, 5, None]]
    for j in range(bars):
        t = tri(k, (P[j % 8], MAJ))
        for q in (0, 2): c(PIZZ, j * 4 + q, t[0] - 12 - (5 if q else 0), .5, v); c(PIZZ, j * 4 + q + 1, t[1:] + [t[0] + 12], .4, v - 14)
        [c(lead, j * 4 + q * .5, k + 12 + p, .38, v - 4) for q, p in enumerate(M[j % 4]) if p is not None]; j % 2 and [c(GLOCK, j * 4 + 2.5 + q * .5, k + 24 + p, .5, v - 20) for q, p in enumerate((7, 12, 16))]
        [dr(c, j * 4 + q, 76 if q % 2 else 77, 46) for q in range(4)]
def waltz(c, bars, k=62, v=72):
    P = [(0, MAJ), (7, MAJ), (9, MIN), (4, MIN), (5, MAJ), (0, MAJ), (5, MAJ), (7, MAJ)]; M = [(16, 14, 12), (14, 11, 7), (12, 14, 16), (16, 19, 16), (17, 16, 14), (16, 12, 7), (9, 12, 17), (14, 16, 14)]
    for j in range(bars):
        t = tri(k, P[j % 8]); c(CELLO, j * 3, t[0] - 12, 1, v); [c(HARPSI, j * 3 + q, t, .6, v - 14) for q in (1, 2)]; c(SLOW, j * 3, t, 3, v - 26)
        for q, p in enumerate(M[j % 8]): c(HARPSI, j * 3 + q, k + 12 + p, .5, v); c(HARPSI, j * 3 + q + .5, k + 12 + p + (3 if (p - 12) % 12 in (4, 9, 11) else 4 if (p - 12) % 12 in (0, 5, 7) else 3), .4, v - 14); c(FLUTE, j * 3 + q, k + 12 + p, 1, v - 14)
def funk(c, bars, k=60, v=80, big=True):
    P = [0, 0, 5, 7, 9, 5, 0, 7]; H = [[7, 9, 12, None, 9, 12, 14, None], [16, None, 14, 12, None, 9, 12, None], [9, 12, 14, None, 12, 9, 7, None], [14, None, 11, 14, None, 7, 9, 11]]
    for j in range(bars):
        r = P[j % 8]; t = tri(k, (r, MIN if r == 9 else MAJ)); b = j * 4
        [c(BASS, b + q, t[0] - 24 + p, .45, v) for q, p in ((0, 0), (.75, 0), (1.5, 7), (2, 12), (2.75, 7), (3.5, 7))]; [c(GTR, b + q + .5, t, .25, v - 12) for q in range(4)]
        [c(MAR, b + q * .5, k + 12 + p, .4, v) for q, p in enumerate(H[j % 4]) if p is not None]
        [dr(c, b + q, 36, 84) for q in (0, 1.5, 2)]; [dr(c, b + q, 39, 74) for q in (1, 3)]; [dr(c, b + q * .5, 42, 48 if q % 2 else 60) for q in range(8)]
        big and j % 4 == 3 and [c(BRASS, b + q, [x + 12 for x in t], .3, v - 6) for q in (2, 2.5, 3.25)]
def kui(c, bars, k=50, v=86, drums=True, lift=0, brass=True):
    """galloping dombra tune (like a Kazakh kui) for the giraffe chase"""
    P = [0, 0, 8, 10, 0, 3, 10, 0]; M = [[12, 15, 14, 12, 10, 12, 7, 7], [12, 15, 17, 15, 14, 12, 10, 12], [15, 15, 14, 12, 15, 14, 12, 8], [17, 17, 15, 14, 17, 15, 14, 10]]
    for j in range(bars):
        r = P[j % 8]; b = j * 4; kk = k + (lift if j >= bars // 2 else 0); t = tri(kk, (r, MIN if r == 0 else MAJ))
        for q in range(4): [c(DOMBRA, b + q + z, [kk + 12, kk + 12 + M[j % 4][q * 2 + (z > 0)]], .2, v if z == 0 else v - 16) for z in (0, .5, .75)]; [c(STR, b + q + z, [t[0], t[0] + 12], .18, v - 22) for z in (0, .5, .75)]; c(CELLO, b + q, t[0] - 12, .4, v - 6)
        if drums: [dr(c, b + q, 36, 88) for q in (0, 2)]; [dr(c, b + q + z, 38 if q % 2 else 45, 66 if z == 0 else 42) for q in range(4) for z in (0, .5, .75)]
        if brass and j % 4 == 3: c(BRASS, b + 2, t, .4, v); c(BRASS, b + 3, [x + 2 for x in t], .5, v)
def tension(c, bars, k=48, v=62, rise=True, tick=True):
    for j in range(bars):
        kk = k + (j // 2 if rise else 0); w = v + min(24, j * 3); c(TREM, j * 4, [kk, kk + 7 if j % 2 else kk + 6, kk + 12], 4.1, w - 10); [c(CELLO, j * 4 + q * .5, kk - 12 + (1 if q == 7 else 0), .35, w) for q in range(8)]; [c(TIMP, j * 4 + q, kk - 12, .8, w) for q in (0, 2.5)]
        if tick: [dr(c, j * 4 + q * .5, 76 if q % 2 else 77, 56) for q in range(8)]
def dark(c, bars, k=45, v=64):
    for j in range(bars): p = (0, 1, 0, -2)[j % 4]; c(CHOIR, j * 4, [k + 12 + p, k + 15 + p, k + 19 + p], 4.2, v - 14); c(TREM, j * 4, [k + p, k + 7 + p], 4.2, v - 10); c(TIMP, j * 4, k - 9 + 5, 2, v); c(PIANO, j * 4 + 2, [k - 12 + p, k + p], 2, v); c(CEL, j * 4 + 3, k + 36 + (6 if j % 2 else 3), 1, v - 16)
def sneak(c, bars, k=52, v=74, lead=BSN):
    B = [0, None, 3, None, 6, 5, 3, None]; M = [[12, None, 11, 12, None, 15, None, None], [None, None, 14, 12, 11, None, 7, None]]
    for j in range(bars): s = (0, 0, 5, -1)[j % 4]; [c(PIZZ, j * 4 + q * .5, k + s + p, .3, v) for q, p in enumerate(B) if p is not None]; [c(lead, j * 4 + q * .5, k + s + p, .3, v - 4) for q, p in enumerate(M[j % 2]) if p is not None]; [dr(c, j * 4 + q, 77, 40) for q in (1, 3)]; j % 2 and c(XYL, j * 4 + 3.5, k + s + 24, .2, v - 10)
def night(c, bars, k=57, v=58):
    P = [(0, MIN), (5, MIN), (8, MAJ), (7, MAJ)]
    for j in range(bars): t = tri(k, P[j % 4]); c(SLOW, j * 4, t, 4.1, v - 16); [c(VIBE, j * 4 + q * .5, (t + [t[0] + 12])[(0, 2, 1, 3, 2, 1, 3, 2)[q]] + 12, 1, v - (0 if q % 4 == 0 else 14)) for q in range(8)]
def moon(c, bars, k=62, v=60):
    for j in range(bars): t = tri(k, ((0, MAJ), (2, MAJ))[j % 2]); c(CHOIR, j * 4, t, 4.1, v - 6); c(SLOW, j * 4, t, 4.1, v - 14); [c(HARP, j * 4 + q * .5, t[q % 3] + 12 * (q // 3), 1, v) for q in range(8)]
def march(c, bars, k=58, v=90):
    """the triumphant version of the theme"""
    for j in range(bars):
        t = tri(k, CH[j % 8]); b = j * 4; c(STR, b, t + [t[0] + 12], 4, v - 14); [c(BASS, b + q, t[0] - 24, .8, v - 6) for q in range(4)]; c(TIMP, b, t[0] - 12, 1, v); [c(STR, b + q * .5, t[q % 3] + 12, .3, v - 24) for q in range(8)]
        [dr(c, b + q, p, w) for q, p, w in ((0, 36, 96), (2, 36, 92), (1, 38, 84), (3, 38, 84), (3.5, 38, 60), (3.75, 38, 66))]; j % 4 == 0 and dr(c, b, 49, 88)
    theme(c, bars, k, (TPT, HORN), v, 12)
def build(c, bars, k=50, v=60):
    for j in range(bars): w = v + 34 * j / max(1, bars - 1); r = (0, 0, 8, 10)[j % 4]; [c(STR, j * 4 + q * .5, k + 12 + r + (0, 7, 3, 7)[q % 4] + (1 if r and q % 4 == 2 else 0), .3, w) for q in range(8)]; c(CELLO, j * 4, k + r - 12, 4, w); [dr(c, j * 4 + q, 45, w) for q in range(4)]; c(TREM, j * 4, [k + 12 + r, k + 19 + r], 4, w - 16); j >= bars - 1 and [dr(c, j * 4 + q * .25, 38, 40 + q * 4) for q in range(16)]
CUES = []
def cue(a, b, fn, bpm, db=0, beats=4, tail=1.2, **kw):
    """fn plays from a to b; tempo is nudged so that a whole number of bars fits"""
    bars = max(1, round((b - a) * bpm / 60 / beats)); q = bars * beats * 60 / (b - a); c = Cue(q); fn(c, bars, **kw); CUES.append((a, b - a, tail, db, c))
def hit(t, notes, db=0, tail=2.0, d=2.0): c = Cue(60); [c(*n) for n in notes]; CUES.append((t, d, tail, db, c))
def gliss(t, up=True, k=60, db=-3): hit(t, [(HARP, j * .045, k + 12 * (j // 5) + (0, 2, 4, 7, 9)[j % 5], .6, 70) for j in (range(18) if up else range(17, -1, -1))] if up else [(HARP, j * .045, k + 12 * ((17 - j) // 5) + (0, 2, 4, 7, 9)[(17 - j) % 5], .6, 70) for j in range(18)], db, 1.5, 1.2)
def wah(t, db=-2): hit(t, [(TBN, j * .32, p, .3 if j < 3 else 1.0, 92) for j, p in enumerate((58, 57, 56, 55))], db, .8, 2.2)
def boom(t, k=36, db=0): hit(t, [(TIMP, 0, k, 2, 115), (PIANO, 0, [k - 12, k], 3, 100), (DRUM, 0, 35, .2, 110), (CELLO, 0, k, 2.5, 90)], db, 2.0, 1.5)
def fanfare(t, db=0): hit(t, [(BRASS, q, p, l, 104) for q, p, l in ((0, [60, 64, 67], .12), (.15, [60, 64, 67], .12), (.3, [65, 69, 72], .8))] + [(DRUM, .3, 49, .3, 96), (TIMP, .3, 41, 1, 100)], db, 1.0, 1.2)
def roll(t, d, k=43, db=-2): hit(t, [(TIMP, j * .07, k, .1, 34 + 70 * j * .07 / d) for j in range(int(d / .07))], db, .5, d)

# 0: hook
cue(0, W(0, 2, "Сен") - .3, waltz, 168, 0, 3, .4); cue(W(0, 2, "Сен") - .2, S(0, 3) - .1, kui, 150, 1, tail=.5); cue(S(0, 3), S(0, 4) - .1, tension, 120, 0, tail=.4); cue(S(0, 4) - .1, S(0, 5) - .2, kui, 160, 1, tail=.4, k=52); cue(W(0, 5, "Бәрі") - .2, S(1, 1) - .2, moon, 90, -1, k=60)
# 1: the boot
cue(S(1, 1) - .1, S(1, 6) - .1, playful, 116, 0); wah(W(1, 1, "қалды") + .1); cue(S(1, 6), W(1, 6, "Сен") - .1, sneak, 130, -1, tail=.6); cue(W(1, 6, "Сен"), S(1, 7) - .1, lonely, 84, 0, tail=.3)
boom(E(1, 7) + .1, 33, -3); cue(S(1, 8), S(1, 9) - .3, sad, 66, 1, tail=1.5); cue(S(1, 9) - .1, W(1, 9, "Оқымай") - .1, night, 88, 0); cue(W(1, 9, "Оқымай"), W(1, 9, "басасың") + .1, tension, 130, -1, tail=.3); boom(W(1, 9, "басасың") + .25, 38, -1)
# 2: the palace
cue(S(2, 1) - .3, S(2, 5) - .3, waltz, 150, 0, 3); cue(S(2, 5) - .1, S(2, 7) - .1, lonely, 80, 1); cue(S(2, 7), S(2, 10) - .2, sad, 64, 0); cue(S(2, 10), W(2, 10, "Дзынь") - .1, moon, 100, 0, tail=.4); fanfare(W(2, 10, "Дзынь") + .1, -1); cue(W(2, 10, "Дзынь") + 1.1, S(2, 11) - .3, funk, 116, 0, tail=.5); cue(S(2, 11), S(3, 1) - .3, dark, 76, 1, tail=.6)
# 3: dzing!
cue(S(3, 1), S(3, 3) - .2, funk, 112, 1, tail=.5); wah(W(3, 2, "екен") + .3, -4); cue(S(3, 3), S(3, 6) - .2, sneak, 112, 0, tail=.6); fanfare(W(3, 5, "алты") + .1, -4); cue(S(3, 6), W(3, 8, "Бір") - .1, funk, 116, 1, tail=.6, k=62); cue(W(3, 8, "Бір"), S(3, 9) - .1, lonely, 90, 0, tail=.6); cue(S(3, 9), W(3, 10, "Дзынь") - .1, sneak, 116, 0, tail=.4)
[fanfare(W(3, 10, "Дзынь", k) + .1, -4) for k in range(3)]; cue(W(3, 10, "Жираф"), W(3, 10, "Дзынь", 2) - .1, funk, 120, 0, tail=.3, k=63); cue(W(3, 10, "Айдан"), S(3, 11) - .2, moon, 84, 1); cue(S(3, 11), W(3, 12, "Жираф") - .1, tender, 84, -1, k=57, tail=.8); cue(W(3, 12, "Жираф"), E(3, 12) + 1.3, sneak, 84, 0, tail=.6)
# 4: alone, and the price
cue(S(4, 1) - .2, S(4, 2) - .3, lonely, 76, 1); cue(S(4, 2), W(4, 2, "Бұл") - .1, tender, 76, 0, k=57); cue(W(4, 2, "Бұл"), S(4, 3) - .3, lonely, 76, 0); cue(S(4, 3), S(4, 5) - .1, sneak, 96, 0, k=50); cue(S(4, 5), W(4, 5, "Карта") - .1, funk, 112, -1, tail=.3); cue(W(4, 5, "Карта"), W(4, 6, "сатылмайды") - .05, tension, 126, 1, tail=.2); boom(W(4, 6, "сатылмайды"), 34, 0)
cue(S(4, 7), S(4, 8) - .1, tension, 100, -1, k=46); [boom(W(4, 8, w) + .2, 40 - 2 * k, -5) for k, w in enumerate(("Тікұшақ", "Футбол", "Айдағы", "Жираф", "Балмұздақ"))]; cue(S(4, 8), W(4, 9, "нөл") - .35, dark, 88, 0, tail=.3); boom(W(4, 9, "нөл"), 31, 2); cue(S(4, 10), S(4, 11) - .3, dark, 72, 0, tail=.8, k=43); cue(S(4, 11), S(4, 12) - .1, sad, 60, 2); cue(S(4, 12), W(4, 12, "Сізде") - .1, night, 84, 0, tail=.4); cue(W(4, 12, "Сізде"), S(5, 1) - .2, tension, 120, 0, tail=.3)
# 5: giving back, the chase
cue(S(5, 1), S(5, 2) - .1, build, 138, 1, tail=.6, v=74); cue(S(5, 2), S(5, 3) - .3, moon, 92, 0, k=58); cue(S(5, 3), S(5, 6) - .2, sneak, 112, 0); roll(W(5, 6, "Сосын"), W(5, 6, "ракета") - W(5, 6, "Сосын") - .05); cue(S(5, 6), W(5, 6, "Сосын") - .05, sneak, 120, 0, tail=.3, k=54); cue(W(5, 6, "ракета"), W(5, 9, "Қызыл") - .1, kui, 158, 2, tail=.25, lift=2); cue(W(5, 9, "Қызыл"), S(5, 10) - .4, sneak, 100, 0, tail=.5)
cue(S(5, 10), W(5, 11, "Ап") - .1, sneak, 100, 0, tail=.3, k=50); roll(W(5, 11, "Ап"), W(5, 11, "АПШУ") - W(5, 11, "Ап") - .05, 45); boom(W(5, 11, "АПШУ") + .05, 38, -1); wah(E(5, 11) - .2, -3); cue(S(5, 12), S(6, 1) - .3, playful, 126, 0)
# 6: the door
cue(S(6, 1), S(6, 2) - .2, tension, 108, 0); cue(S(6, 2), S(6, 3) - .2, dark, 80, 0); cue(S(6, 3), W(6, 3, "Сосын") - .15, tension, 126, 1, tail=.3, k=50); cue(W(6, 3, "түсінесің") - .1, S(6, 9) - .4, tender, 66, 1, pad=SLOW, k=57, v=64); cue(S(6, 9), S(6, 10) - .3, moon, 70, 0, k=57); cue(S(6, 10), S(6, 11) - .1, sad, 62, 1); cue(S(6, 11), W(6, 11, "Дзынь") - .1, tender, 72, 4, k=62, lead=(SLOW, FLUTE), v=84, tail=1.6); gliss(W(6, 11, "Дзынь"), True, 62, -2)
# 7: twelve minutes
cue(S(7, 1), W(7, 1, "Гараждан") - .1, tender, 92, 0, lead=(FLUTE,), k=60, tail=.6); cue(W(7, 1, "Гараждан"), S(7, 2) - .2, playful, 112, 0); cue(S(7, 2) - .1, S(7, 3) - .1, tender, 84, 0, k=60, tail=.6); cue(S(7, 3), S(7, 5) - .5, funk, 108, 0, k=60, big=False); cue(S(7, 5) - .1, S(7, 8) - .4, tender, 72, 1, k=60, lead=(PIANO,)); 
cue(S(7, 8), W(7, 8, "Соңғы") - .1, playful, 120, 0, tail=.4); cue(W(7, 8, "Соңғы"), W(7, 8, "тебесің") - .05, build, 132, 2, tail=.3); roll(W(7, 8, "тебесің") + .1, W(7, 8, "Қақпашы") - W(7, 8, "тебесің") - .1, 45, 0); wah(W(7, 8, "Қақпашы") + .1, -4); roll(W(7, 8, "Ал"), S(7, 9) - W(7, 8, "Ал") - .1, 43, 0); cue(S(7, 9), W(7, 10, "Кешке") - .3, march, 116, 3, tail=1.2)
cue(W(7, 10, "Кешке"), S(7, 11) - .2, sneak, 100, 0, tail=.4); fanfare(S(7, 11) - .12, -6); cue(S(7, 12), S(7, 13) - .2, sneak, 126, 0, tail=.4); cue(S(7, 13), TOTAL - .9, funk, 112, 1, k=60, tail=.8)
if __name__ == '__main__':
    bus = np.zeros((int((TOTAL + 3) * SR), 2), np.float32)
    with ThreadPool(4) as p: xs = p.map(lambda q: render(q[4], q[1], q[2]), CUES, chunksize=1)
    for (a, d, tail, db, c), x in zip(CUES, xs):
        b = int(max(0, a) * SR); m = np.abs(x).max(1); r = np.sqrt(np.mean(x[m > .05 * m.max()] ** 2)); x = x / r * .1 * 10 ** (db / 20); x = np.tanh(x / .6) * .6; f = int(.03 * SR); n = min(len(x), len(bus) - b); bus[b:b + n] += x[:n]
    bus = bus[:int(TOTAL * SR)]; e = int(.7 * SR); bus[-e:] *= np.linspace(1, 0, e)[:, None]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', OUT + 'bai-music.wav'], input=bus.tobytes(), check=True)
    iv = sorted((a, a + d) for a, d, *_ in CUES); g = []; q = 0
    for a, b in iv: a > q + .5 and g.append((round(q, 1), round(a, 1))); q = max(q, b)
    print('cues', len(CUES), 'bad length', [round(a, 1) for a, d, *_ in CUES if d < .3], 'without music', g)
