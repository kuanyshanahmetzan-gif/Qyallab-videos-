"""Vertical 9:16 cut-downs (TikTok parts, Shorts) from the same timeline: QL_VERT=1 python shorts.py <name>"""
import os, sys, subprocess
os.environ["QL_VERT"] = "1"
import numpy as np
from PIL import ImageDraw
import engine as E
import story as S
import render as R

G = S.STARTS
CUTS = {
    "tiktok-1": [(0, 7.51), (G["01"] + 9, G["01"] + 34.6), (G["02"] + 4, G["02"] + 23.5), (G["05"] + 8.5, G["05"] + 45.0)],
    "tiktok-2": [(G["10"] + 8.5, G["10"] + 36.5), (G["11"] + 7, G["11"] + 27.0), (G["13"] + 5, G["13"] + 28.5),
                 (G["14"] + 24.5, G["14"] + 41.9)],
    "shorts": [(0, 7.51), (G["10"] + 9.0, G["10"] + 36.0), (G["14"] + 24.5, G["14"] + 41.9)],
}
TAGS = {"tiktok-1": "1-БӨЛІМ", "tiktok-2": "2-БӨЛІМ", "shorts": None}
FPS = E.FPS
SCR = "/tmp/claude-0/s/835742266545/scratchpad/vert"


def frames(name):
    out = []
    for a, b in CUTS[name]:
        n = int(round((b - a) * FPS))
        out += [a + i / FPS for i in range(n)]
    return out


def deco(img, name, k, total):
    d = ImageDraw.Draw(img)
    t = k / FPS
    tag = TAGS[name]
    if tag and t < 3.0:
        E.pill(d, E.OW / 2, 210, tag, 44, (225, 70, 70), anchor_left=False)
    if name == "tiktok-1" and t > total / FPS - 3.2:
        E.pill(d, E.OW / 2, 1210, "Жалғасы 2-бөлімде →", 50, (20, 20, 25), anchor_left=False)
    return img


def worker(args):
    name, i, ts, k0, total, path = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{E.OW}x{E.OH}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for j, t in enumerate(ts):
        im = deco(R.render(t), name, k0 + j, total)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    return path


def audio(name, out):
    parts, flt = [], []
    for i, (a, b) in enumerate(CUTS[name]):
        d = b - a
        flt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st={d - 0.12:.3f}:d=0.12[a{i}]")
        parts.append(f"[a{i}]")
    fc = ";".join(flt) + ";" + "".join(parts) + f"concat=n={len(parts)}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "../../out/100-soz-mix.wav", "-filter_complex", fc,
                    "-map", "[out]", out], check=True)


if __name__ == "__main__":
    import multiprocessing as mp
    name = sys.argv[1]
    os.makedirs(SCR, exist_ok=True)
    ts = frames(name)
    total = len(ts)
    nseg = 8
    jobs = []
    for i in range(nseg):
        a, b = total * i // nseg, total * (i + 1) // nseg
        jobs.append((name, i, ts[a:b], a, total, f"{SCR}/{name}-{i}.mp4"))
    with mp.Pool(4) as pool:
        paths = pool.map(worker, jobs, chunksize=1)
    lst = f"{SCR}/{name}.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in paths))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{SCR}/{name}-v.mp4"], check=True)
    audio(name, f"{SCR}/{name}-a.wav")
    out = f"../../out/100-soz-{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{SCR}/{name}-v.mp4", "-i", f"{SCR}/{name}-a.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    print("done", out, total / FPS)
