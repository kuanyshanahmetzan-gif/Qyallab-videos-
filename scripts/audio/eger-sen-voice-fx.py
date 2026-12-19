import json,re,subprocess,numpy as np,sys
sys.path.insert(0,'.')
from seg import S,A,lines,dur
SR=44100
V={ # name: (semitones, tempo, extra filter)
 'mama':(4,1.0,''), 'aje':(3,0.93,''), 'dauren':(3,1.05,''),
 'fr1':(2,1.05,''),'fr2':(4,1.04,''),'fr3':(3,1.05,''),'girl':(5,1.0,''),'fr4':(2.5,1.04,''),
 'kom':(-3,1.0,''),'dir':(-4,0.97,''),'saule':(4,1.0,''),
 'apai':(4,1.0,''),'agai':(-3,1.0,''),'zhenge':(4.5,1.02,''),'nagashy':(-4,0.98,''),'apa':(3,0.93,''),
 'asaba':(-2,1.04,'aecho=0.8:0.6:45:0.22'),
 'prof1':(-4,0.95,''),'prof2':(-3,0.97,''),'prof3':(-5,0.96,''),
 'sci':(-3,1.0,'highpass=f=300,lowpass=f=3400'),
 'ury1':(-5,0.96,''),'ury2':(-6,0.95,''),
}
CAST={1:{2:'mama',4:'mama',6:'aje'},
 2:{3:'dauren',9:'kom',14:'fr1',16:'fr2',18:'fr3',20:'girl',21:'fr4',23:'dir',24:'dir',26:'saule',27:'saule'},
 3:{3:'apai',4:'agai',5:'zhenge',6:'nagashy',7:'apa',12:'asaba',14:'asaba'},
 4:{4:'prof1',8:'prof2',11:'prof3',24:'ury1',25:'ury2'},
 5:{2:'dauren',6:'dauren',7:'mama',9:'mama',13:'aje',15:'aje'},
 6:{1:'sci',2:'sci',3:'sci',5:'sci'},
 7:{7:'mama'}}
def spans(i):
    if i<=5: return json.load(open('spans_1_5.json'))[str(i)]
    W=json.load(open(S+'words_1_8.json'))[str(i)]
    ws=[x for x in W if x['type']=='word' and not re.fullmatch(r'\[\w+\]',x['text'])]
    out=[];k=0
    for l in lines(i):
        n=len(l.split()); out.append([ws[k]['start'],ws[k+n-1]['end']]); k+=n
    return out
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
def proc(x,name):
    st,t,ex=V[name]
    p=2**(st/12)
    # clean resample pitch shift (no phase-vocoder buzz), then restore the speed with atempo
    af=f'asetrate={int(SR*p)},aresample={SR},atempo={t/p:.5f}'+(','+ex if ex else '')
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
log={}
for i,cast in CAST.items():
    src=f'/home/user/Qyallab-videos-/public/audio/eger-sen-ote-akyldy-bolsan/{i}.mp3'
    x=load(src); sp=spans(i); n=len(sp)
    cuts=[0]+[ (sp[k][1]+sp[k+1][0])/2 for k in range(n-1)]+[len(x)/SR]
    parts=[];newspans=[];t0=0
    for k in range(n):
        a,b=int(cuts[k]*SR),int(cuts[k+1]*SR); seg=x[a:b]
        if (k+1) in cast:
            seg=proc(seg,cast[k+1])
            # 5 ms fades to avoid clicks
            f=int(0.005*SR); seg=seg.copy(); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
        parts.append(seg); newspans.append([t0,t0+len(seg)/SR, cast.get(k+1,'nur')]); t0+=len(seg)/SR
    y=np.clip(np.nan_to_num(np.concatenate(parts)),-1,1)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','128k',src],input=y.astype(np.float32).tobytes(),check=True)
    log[i]=newspans
    print(i,'%.2f -> %.2f'%(len(x)/SR,len(y)/SR))
json.dump(log,open('line_spans_after_fx.json','w'),ensure_ascii=False)
