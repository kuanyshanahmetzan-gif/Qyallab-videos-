"""Global timeline of every spoken line: (scene, idx, start, end, speaker, text)."""
import json, re, os, subprocess
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/home/user/Qyallab-videos-/public/audio/eger-sen-ote-akyldy-bolsan/'
GAP = 0.7
def dur(f):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def lines(i):
    return [re.sub(r'\[\w+\]\s*','',l) for l in open(D+f'tts/n{i}.txt',encoding='utf-8').read().strip().split('\n')]
def build():
    fx = json.load(open(D+'line_spans.json'))
    W = json.load(open(D+'words_1_8.json'))
    out, off = [], 0.0
    scene_start = []
    for i in range(9):
        L = lines(i); T = dur(A+f'{i}.mp3'); scene_start.append(off)
        if i == 0:   # from ElevenLabs word timings of scene 0
            st=[0.0,2.827,7.08,9.733,16.2,26.827,30.56]; en=[2.8,7.04,9.68,16.16,26.8,30.48,34.56]
            sp=[(st[k],en[k],'nur') for k in range(7)]
        elif str(i) in fx:
            sp = [(a, b, who) for a, b, who in fx[str(i)]]
        elif i == 8:
            ws = [x for x in W['8'] if x['type']=='word' and not re.fullmatch(r'\[\w+\]',x['text'])]
            sp=[];k=0
            for l in L:
                n=len(l.split()); sp.append((ws[k]['start'], ws[k+n-1]['end'], 'nur')); k+=n
        else:
            import sys; sys.path.insert(0, D)
            from seg2 import boundaries2
            _, _, res = boundaries2(i, 8, 2)
            st=[0]+[b[1] for b in res]; en=[b[0] for b in res]+[T]
            sp=[(st[k],en[k],'nur') for k in range(len(L))]
        for k,(a,b,who) in enumerate(sp):
            out.append(dict(scene=i, idx=k+1, start=round(off+a,3), end=round(off+b,3), who=who, text=L[k]))
        off += T + GAP
    return out, scene_start, off - GAP
if __name__ == '__main__':
    tl, ss, total = build()
    json.dump(dict(lines=tl, scene_start=ss, total=total), open(D+'timeline.json','w'), ensure_ascii=False, indent=0)
    print('total %.2f' % total, [round(x,2) for x in ss])
