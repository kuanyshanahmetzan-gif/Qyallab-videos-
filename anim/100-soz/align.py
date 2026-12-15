"""Estimate word timings for each chapter from the audio's pauses (no credits).
Writes words.json: {chapter: {"dur": d, "words": [[start, end, word, speaker, counted], ...]}}"""
import json, re, subprocess, sys
from lines import CH, NO_COUNT

AUD = "/home/user/Qyallab-videos-/public/audio/100-soz/{}.mp3"
END = re.compile(r"[.!?…»]+$")


def duration(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p]).decode())


def silences(p, noise=-35, d=0.10):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", f"silencedetect=noise={noise}dB:d={d}",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(st, en))


def tokens(ch):
    toks = []
    for li, (spk, text) in enumerate(CH[ch]):
        ws = text.split()
        for wi, w in enumerate(ws):
            counted = (spk == "A" or spk == "Nc") and ch not in NO_COUNT
            sent_end = wi == len(ws) - 1 or bool(END.search(w.rstrip("»")) or w.endswith("…") or w.endswith("?") or w.endswith("!"))
            toks.append({"w": w, "spk": spk, "counted": counted, "end": sent_end, "line": li})
    return toks


def weight(w):
    core = re.sub(r"[^\w-]", "", w)
    return len(core) + 2.5


def spread(toks, t0, t1, sil):
    """Place tokens proportionally in [t0, t1], skipping silences inside."""
    segs, cur = [], t0
    for a, b in sil:
        if a >= t1 or b <= t0: continue
        if a > cur: segs.append((cur, min(a, t1)))
        cur = max(cur, b)
    if cur < t1: segs.append((cur, t1))
    if not segs: segs = [(t0, t1)]
    speech = sum(b - a for a, b in segs)
    W = sum(weight(t["w"]) for t in toks)

    def to_real(x):  # x in [0, speech]
        for a, b in segs:
            if x <= b - a + 1e-9: return a + x
            x -= b - a
        return segs[-1][1]
    acc = 0.0
    for t in toks:
        wv = weight(t["w"])
        t["s"] = to_real(acc / W * speech)
        acc += wv
        t["e"] = to_real(acc / W * speech - 0.02 * speech / W)


def align(ch):
    from anchors import A
    p = AUD.format(ch)
    dur = duration(p)
    sil = silences(p)
    toks = tokens(ch)
    assert len(A[ch]) == len(CH[ch]), ch
    for li, (a, b) in enumerate(A[ch]):
        grp = [t for t in toks if t["line"] == li]
        spread(grp, a, b, [(x, y) for x, y in sil if x > a + 0.05 and y < b - 0.05])
    return {"dur": dur, "words": [[round(t["s"], 3), round(t["e"], 3), t["w"], t["spk"], t["counted"]] for t in toks]}


if __name__ == "__main__":
    res = {ch: align(ch) for ch in sorted(CH)}
    json.dump(res, open("words.json", "w"), ensure_ascii=False, indent=0)
    n = sum(1 for ch in ["01", "02", "05", "06", "07", "08", "09", "10", "12", "13"]
            for w in res[ch]["words"] if w[4])
    print("counted words:", n, "(+1 typed in ch02 = ", n + 1, ")")
    if len(sys.argv) > 1:
        for w in res[sys.argv[1]]["words"]:
            print(f"{w[0]:6.2f} {w[1]:6.2f} {w[3]} {w[2]}")
