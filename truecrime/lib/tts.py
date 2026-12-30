import json,numpy as np,sherpa_onnx as so,soundfile as sf
import os
# Stimme je Folge: folgen/<x>/voice.json {"sid":5,"speed":1.2,"pause":0.12} -> Supertonic; ohne Datei -> Thorsten
V=json.load(open('voice.json')) if os.path.exists('voice.json') else None
if V and V.get('saetze'):pass
elif V:
    d=os.environ['SUPER_DIR']+'/'
    t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(*[d+f for f in('duration_predictor.int8.onnx','text_encoder.int8.onnx','vector_estimator.int8.onnx','vocoder.int8.onnx','tts.json','unicode_indexer.bin','voice.bin')]),num_threads=4)))
    def say_(s):
        c=so.GenerationConfig();c.sid=V['sid'];c.speed=V['speed'];c.num_steps=12;c.extra={'lang':'de'};return t.generate(s,c)
else:
    d=os.environ['VOICE_DIR']+'/'
    t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=d+'de_DE-thorsten-high.onnx',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',noise_scale=.6,length_scale=1.03),num_threads=4)))
    say_=lambda s:t.generate(s,sid=0,speed=1.0)
if V and V.get('saetze'):   # Satz fuer Satz, mehrere Aufnahmen, die sauberste gewinnt (lib/saetze.py)
    from saetze import bauen;bauen(V);raise SystemExit
PAUSE=(V or {}).get('pause',.2)
S=json.load(open('story.json'));cur=.25;out=[];sc=[];sr=22050
for i,s in enumerate(S):
    st=cur if i else 0;caps=[]
    for say,show in s['lines']:
        a=say_(say);x=np.array(a.samples,dtype=np.float32);sr=a.sample_rate
        nz=np.where(abs(x)>.012)[0];x=x[max(0,nz[0]-300):nz[-1]+1500];x=x*(.8/abs(x).max())
        out.append((int(cur*sr),x));caps.append(dict(t0=cur,t1=cur+len(x)/sr,text=show));cur+=len(x)/sr+PAUSE
    cur+=(V or {}).get('scene_pause',.28);sc.append(dict(id=s['id'],t0=st,t1=cur,caps=caps))
for a,b in zip(sc,sc[1:]):  # cut slightly before next line
    a['t1']=b['t0']=b['t0']-.18
D=cur+(V or {}).get('tail',0);sc[-1]['t1']=D;v=np.zeros(int((D+.5)*sr),np.float32)
for o,x in out:v[o:o+len(x)]+=x
sf.write('voice.wav',v,sr);json.dump(dict(dur=D,scenes=sc),open('timeline.json','w'),ensure_ascii=False)
print(D);[print(s['id'],round(s['t0'],2),round(s['t1'],2)) for s in sc]
