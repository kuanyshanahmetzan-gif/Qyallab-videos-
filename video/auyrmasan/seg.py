import subprocess,re,json,sys
S='/home/user/Qyallab-videos-/video/eger-sen/'
A='/home/user/Qyallab-videos-/public/audio/eger-sen-ote-akyldy-bolsan/'
def pauses(f,db=-38,d=0.18):
    e=subprocess.run(['ffmpeg','-i',f,'-af',f'silencedetect=n={db}dB:d={d}','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)]
    en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
    return list(zip(st,en))
def dur(f):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def lines(i):
    return [re.sub(r'\[\w+\]\s*','',l) for l in open(S+f'tts/n{i}.txt',encoding='utf-8').read().strip().split('\n')]
def weight(l):  # rough spoken length: chars + pause for "..."
    return len(l)+8*l.count('...')+4*l.count('—')+3*len(re.findall(r'[.,!?:]',l))
def boundaries(i):
    f=A+f'{i}.mp3'; P=pauses(f); T=dur(f); L=lines(i)
    P=[p for p in P if p[0]>0.2 and p[1]<T-0.1]
    w=[weight(l) for l in L]; tot=sum(w)
    # speech start/end
    s0=0.0; e0=T
    cum=0; pred=[]
    for x in w[:-1]:
        cum+=x; pred.append(s0+(e0-s0)*cum/tot)
    n=len(pred); m=len(P)
    import math
    NEG=-1e9
    # dp[k][j]: best score placing boundary k at pause j
    def sc(k,j):
        mid=(P[j][0]+P[j][1])/2; d=P[j][1]-P[j][0]
        return 3*d - abs(mid-pred[k])/max(1.5,0.12*(e0-s0)/ (n+1)*3)
    dp=[[NEG]*m for _ in range(n)]; bk=[[-1]*m for _ in range(n)]
    for j in range(m): dp[0][j]=sc(0,j)
    for k in range(1,n):
        best=NEG;bj=-1
        for j in range(m):
            if j>0 and dp[k-1][j-1]>best: best=dp[k-1][j-1]; bj=j-1
            if best>NEG: dp[k][j]=best+sc(k,j); bk[k][j]=bj
    j=max(range(m),key=lambda j:dp[n-1][j]); res=[]
    for k in range(n-1,-1,-1): res.append(P[j]); j=bk[k][j]
    res=res[::-1]
    return T,L,res
if __name__=='__main__':
    W=json.load(open(S+'words_1_8.json'))
    for i in map(int,sys.argv[1:]):
        T,L,res=boundaries(i)
        truth=[]
        if W.get(str(i)):
            ws=[x for x in W[str(i)] if x['type']=='word']; k=0
            for l in L[:-1]:
                k+=len(re.sub(r'\[\w+\]\s*','',l).split())
                # tags are separate words in ws
                truth.append(None)
            # compute properly: walk words skipping tags
            toks=[x for x in ws if not re.fullmatch(r'\[\w+\]',x['text'])]; k=0; truth=[]
            for l in L[:-1]:
                k+=len(l.split()); truth.append((toks[k-1]['end'],toks[k]['start']))
        for n,b in enumerate(res):
            print(i,n+1,'det %.2f-%.2f'%b, ('true %.2f-%.2f'%truth[n]) if truth else '', L[n+1][:30])
