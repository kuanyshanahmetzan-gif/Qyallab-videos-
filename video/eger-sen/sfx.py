import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E, all as A
SR = 44100
r = subprocess.run(['ffmpeg','-v','error','-i','/home/user/Qyallab-videos-/out/eger-sen-tolyk-dauys-v2.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True)
voice = np.frombuffer(r.stdout, dtype=np.float32).copy()
total = int((E.TL['total'] + 2.0) * SR)
out = np.zeros(total, np.float32); out[:len(voice)] = voice[:total]
rng = np.random.default_rng(1)
def whoosh(d=0.35):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32)
    k = np.linspace(0, 1, n); env = np.sin(np.pi * k) ** 2
    # crude band sweep: moving average with changing width
    y = np.convolve(x, np.ones(12) / 12, 'same') * env
    return y * 0.25
def boom(d=0.8):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-tt * 5) * 0.5).astype(np.float32)
def pop_(d=0.12):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * (500 + 2500 * tt) * tt) * np.exp(-tt * 30) * 0.25).astype(np.float32)
def put(t, s):
    a = int(t * SR); b = min(total, a + len(s)); out[a:b] += s[:b - a]
for s in A.SHOTS:
    if s.trans == 'whip': put(s.start - 0.12, whoosh())
    elif s.trans in ('flash',): put(s.start, boom())
    elif s.trans == 'zoom': put(s.start - 0.1, whoosh(0.3) * 0.7)
    elif s.trans == 'cut': put(s.start, pop_() * 0.5)
out = np.clip(out, -1, 1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','192k','/home/user/Qyallab-videos-/out/eger-sen-audio.m4a'],input=out.tobytes(),check=True)
print('ok', len(out) / SR)
