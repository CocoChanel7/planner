"""Viralitaetspruefung: Aufrufe ungeloester Faelle auf YouTube (DE + EN)."""
import json,re,sys,time,urllib.parse,urllib.request,statistics as st
from concurrent.futures import ThreadPoolExecutor
CASES={ # name: (deutsche Suche, englische Suche, Pflichtwort im Titel)
"D. B. Cooper":("D.B. Cooper Fall","D.B. Cooper mystery","cooper"),
"Zodiac-Killer":("Zodiac Killer Fall","Zodiac Killer unsolved","zodiac"),
"Gardner-Kunstraub":("Gardner Museum Kunstraub","Gardner Museum heist","gardner|kunstraub|heist"),
"Isdal-Frau":("Isdal Frau","Isdal Woman mystery","isdal"),
"Hinterkaifeck":("Hinterkaifeck Mord","Hinterkaifeck murders","hinterkaifeck"),
"Somerton-Mann":("Somerton Mann Tamam Shud","Somerton Man Tamam Shud","somerton|tamam|taman"),
"Djatlow-Pass":("Djatlow Pass Unglück","Dyatlov Pass incident","d[jy]atlow|dyatlov"),
"Jack the Ripper":("Jack the Ripper Doku","Jack the Ripper unsolved","ripper"),
"Black Dahlia":("Schwarze Dahlie Mord","Black Dahlia murder unsolved","dahli"),
"YOGTZE":("YOGTZE Fall","YOGTZE case","yogtze|yog"),
"Flannan-Leuchtturm":("Flannan Isles Leuchtturmwärter","Flannan Isles lighthouse mystery","flannan|leuchtturm|lighthouse"),
"Alcatraz-Ausbruch":("Alcatraz Flucht 1962","Alcatraz escape 1962","alcatraz"),
"Max Headroom Hack":("Max Headroom Hack","Max Headroom incident","headroom"),
"Lead-Masks-Fall":("Bleimasken Fall","Lead Masks case","bleimask|lead mask"),
}
def num(s):
    s=re.sub(r'[^\d]','',s or '');return int(s) if s else 0
def walk(o):
    if isinstance(o,dict):
        if 'videoRenderer' in o:yield o['videoRenderer']
        for v in o.values():yield from walk(v)
    elif isinstance(o,list):
        for v in o:yield from walk(v)
def tx(o):return (o or {}).get('simpleText') or ''.join(r['text'] for r in (o or {}).get('runs',[]))
def search(q,hl):
    u='https://www.youtube.com/results?'+urllib.parse.urlencode({'search_query':q,'hl':hl,'gl':'DE' if hl=='de' else 'US'})
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept-Language':hl,'Cookie':'SOCS=CAI'})
    h=urllib.request.urlopen(r,timeout=25).read().decode('utf8','replace')
    m=re.search(r'ytInitialData\s*=\s*(\{.*?\});\s*</script>',h,re.S)
    if not m:raise RuntimeError('keine Daten (%d Bytes)'%len(h))
    out=[]
    for v in walk(json.loads(m[1])):
        out.append(dict(id=v['videoId'],title=tx(v.get('title')),views=num(tx(v.get('viewCountText'))),age=tx(v.get('publishedTimeText')),len=tx(v.get('lengthText')),ch=tx(v.get('ownerText'))))
    return out
def job(a):
    n,(d,e,pat)=a;res={}
    for hl,q in(('de',d),('en',e)):
        try:res[hl]=[v for v in search(q,hl) if re.search(pat,v['title'],re.I)]
        except Exception as x:res[hl]=[];print('FEHLER',n,hl,x,file=sys.stderr)
        time.sleep(.5)
    return n,res
if __name__=='__main__':
    with ThreadPoolExecutor(3) as p:R=dict(p.map(job,CASES.items()))
    json.dump(R,open('viral.json','w'),ensure_ascii=False,indent=1)
    top=lambda l,k=5:sorted(l,key=lambda v:-v['views'])[:k]
    rows=[(n,*(f(x) for l in('de','en') for x in [[v['views'] for v in top(r[l])]] for f in(lambda x:max(x or [0]),lambda x:st.median(x or [0]))),len(r['de']),len(r['en'])) for n,r in R.items()]
    print(f"{'Fall':20}{'DE max':>12}{'DE med5':>12}{'EN max':>13}{'EN med5':>13}  n")
    for r in sorted(rows,key=lambda r:-r[4]):print(f"{r[0]:20}{r[1]:12,}{r[2]:12,.0f}{r[3]:13,}{r[4]:13,.0f}  {r[5]}/{r[6]}")
    for n,r in R.items():
        print('\n#',n)
        for l in('de','en'):
            for v in top(r[l],3):print(' ',l,f"{v['views']:>11,}",v['len'],v['age'],'|',v['title'][:85],'|',v['ch'],v['id'])
