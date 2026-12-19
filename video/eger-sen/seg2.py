from seg import *
import math
def boundaries2(i,alpha=4.0,beta=2.0):
    f=A+f'{i}.mp3'; T=dur(f); L=lines(i)
    P=[p for p in pauses(f) if p[0]>0.2 and p[1]<T-0.1]
    w=[weight(l) for l in L]; rate=T/sum(w)
    n=len(L); m=len(P)
    # node 0 = start (time 0), nodes 1..m = pauses, node m+1 = end
    pos=[(0,0)]+P+[(T,T)]
    def lc(k,a,b):  # line k spans from end of pause a to start of pause b
        d=pos[b][0]-pos[a][1]
        if d<=0.15: return 1e9
        e=w[k]*rate
        return alpha*math.log((d+0.6)/(e+0.6))**2
    INF=1e18
    dp=[[INF]*(m+2) for _ in range(n+1)]; bk=[[None]*(m+2) for _ in range(n+1)]
    dp[0][0]=0
    for k in range(n):
        for a in range(m+2):
            if dp[k][a]>=INF: continue
            targets=range(a+1,m+1) if k<n-1 else [m+1]
            for b in targets:
                c=dp[k][a]+lc(k,a,b)-(beta*(pos[b][1]-pos[b][0]) if k<n-1 else 0)
                if c<dp[k+1][b]: dp[k+1][b]=c; bk[k+1][b]=a
    b=m+1; res=[]
    for k in range(n,0,-1):
        a=bk[k][b]
        if k<n: res.append(pos[b])
        b=a
    return T,L,res[::-1]
