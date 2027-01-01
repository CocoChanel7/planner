# Spricht jeden Satz einzeln, laesst Spracherkennung gegenhoeren und nimmt die beste Aufnahme.
import json,os,pickle,re,sys,numpy as np,sherpa_onnx as so,soundfile as sf
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__));DICT=json.load(open(H+'/aussprache.json'))
ZAHL={'fünfundzwanzig':'25','neunzehnhundertneunundfünfzig':'1959','zweitausendeinundzwanzig':'2021','eineinhalb':'1,5','kilometer':'km'}
def norm(s):
    s=s.lower().replace('°c',' grad').replace('-25','minus 25')
    for a,b in ZAHL.items():s=s.replace(a,b)
    for a,b in(('eins','1'),('zwei','2'),('drei','3'),('vier','4')):s=s.replace(a,b)
    return re.sub('[^a-zäöüß0-9]','',s)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a):
        q=[i+1]
        for j,y in enumerate(b):q.append(min(p[j+1]+1,q[j]+1,p[j]+(x!=y)))
        p=q
    return p[-1]
def f0(x,sr):
    o=[];n=int(.04*sr)
    for i in range(0,len(x)-n,int(.02*sr)):
        w=x[i:i+n]*np.hanning(n)
        if np.sqrt((w**2).mean())<.03:continue
        c=np.fft.irfft(abs(np.fft.rfft(w,2*n))**2)[:n];lo,hi=int(sr/300),int(sr/65);k=lo+c[lo:hi].argmax()
        if c[k]>.45*c[0]:o.append(sr/k)
    return np.array(o)
def init(V):
    global t,R,G;G=V;d=os.environ['SUPER_DIR']+'/';a=os.environ['ASR_DIR']+'/small-'
    t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(*[d+f for f in('duration_predictor.int8.onnx','text_encoder.int8.onnx','vector_estimator.int8.onnx','vocoder.int8.onnx','tts.json','unicode_indexer.bin','voice.bin')]),num_threads=1)))
    R=so.OfflineRecognizer.from_whisper(encoder=a+'encoder.int8.onnx',decoder=a+'decoder.int8.onnx',tokens=a+'tokens.txt',language='de',num_threads=1)
def satz(a):
    s,sid=a;sid=G['sid'] if sid is None else sid
    v=s
    for a,b in DICT.items():v=re.sub(r'\b'+a+r'\b',b,v)
    import hashlib;K=H+'/../.cache/saetze/';os.makedirs(K,exist_ok=True);K+=hashlib.md5(f"{v}|{sid}|{G['speed']}".encode()).hexdigest()+'.pkl'
    if os.path.exists(K):return pickle.load(open(K,'rb'))
    best=None
    for k in range(4):
        c=so.GenerationConfig();c.sid=sid;c.speed=G['speed'];c.num_steps=16;c.extra={'lang':'de'};g=t.generate(v,c)
        x=np.array(g.samples,np.float32);sr=g.sample_rate;nz=np.where(abs(x)>.012)[0];x=x[max(0,nz[0]-300):nz[-1]+1500];x=x*(.8/abs(x).max())
        q=R.create_stream();q.accept_waveform(sr,np.concatenate([x,np.zeros(sr,np.float32)]));R.decode_stream(q);h=q.result.text.strip();e=lev(norm(s),norm(h))
        f=f0(x,sr);r=12*np.log2(np.percentile(f,90)/np.percentile(f,10)) if len(f)>5 else 0;fall=12*np.log2(np.median(f[-5:])/np.median(f)) if len(f)>5 else 0
        note=e*10-min(r,10)*.5+(max(0,fall+2) if s[-1]!='?' else 0)      # Aussprache zuerst, dann Lebendigkeit und fallendes Satzende
        if best is None or note<best[0]:best=(note,x,sr,e,h,r,fall)
        if e==0 and k>=1 and fall<-2:break
    pickle.dump(best,open(K,'wb'));return best
def bauen(V):
    S=json.load(open('story.json'));sp=lambda x:[y.strip() for y in re.findall(r'(?:[^.!?]|(?<=\d)\.(?=\d))+[.!?]+',x)]
    P=[(i,l,a,b,(m or [None])[0]) for i,s in enumerate(S) for l,(u,w,*m) in enumerate(s['lines']) for a,b in zip(sp(u),sp(w),strict=True)]
    with Pool(4,init,(V,)) as p:A=p.map(satz,[(q[2],q[4]) for q in P],chunksize=1)
    cur=.2;out=[];sc=[]
    for i,s in enumerate(S):
        o=dict(id=s['id'],t0=cur if i else 0,caps=[],lines=[])
        for (j,l,say,show,z),(n,x,sr,e,h,r,f) in zip(P,A):
            if j!=i:continue
            if s['id'] in V.get('telefon',[]):   # Klang wie am Telefon
                q=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/sr);q[(w<380)|(w>3000)]=0;x=np.tanh(np.fft.irfft(q,len(x))*3).astype(np.float32);x*=.8/abs(x).max()
            if str(z) in V.get('tief',{}):k=V['tief'][str(z)];x=np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x).astype(np.float32)   # tiefer und langsamer
            if z is not None and (V.get('hall') is True or z in (V.get('hall') or [])):
                w=np.random.default_rng(1).normal(size=int(1.1*sr))*np.exp(-np.arange(int(1.1*sr))/sr*7);y=np.convolve(np.pad(x,(0,len(w))),w)[:len(x)+len(w)];x=(.8*np.pad(x,(0,len(w)))+.13*y/abs(y).max()).astype(np.float32);x*=.8/abs(x).max()
            if l==len(o['lines']):o['lines'].append(dict(t0=cur))
            o['caps'].append(dict(t0=cur,t1=cur+len(x)/sr,text=show));out.append((int(cur*sr),x));cur+=len(x)/sr+s.get('pause',V['pause'][say[-1]])   # story.json: "pause" je Szene, "warte" = Denkpause am Szenenende
            if e:print('PRUEFEN',s['id'],'|',say,'->',h)
        cur+=V['scene_pause']+s.get('warte',0);o['t1']=cur;sc.append(o)
    for a,b in zip(sc,sc[1:]):a['t1']=b['t0']=b['t0']-.15
    D=cur+V.get('tail',0);sc[-1]['t1']=D;v=np.zeros(int((D+.5)*sr),np.float32)
    for o,x in out:v[o:o+len(x)]+=x
    sf.write('voice.wav',v,sr);json.dump(dict(dur=D,scenes=sc),open('timeline.json','w'),ensure_ascii=False);print('Dauer',round(D,1))
    for s in sc:print(s['id'],round(s['t1']-s['t0'],2),[round(c['t0']-s['t0'],2) for c in s['caps']])
