"""Erzaehlanalyse: Kapitel, meistgesehene Stellen, Transkript (falls verfuegbar)."""
import re,json,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
H={'User-Agent':'Mozilla/5.0','Accept-Language':'en','Cookie':'SOCS=CAI'}
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=20).read().decode('utf8','replace')
def find(o,k):
    if isinstance(o,dict):
        if k in o:yield o[k]
        for v in o.values():yield from find(v,k)
    elif isinstance(o,list):
        for v in o:yield from find(v,k)
def an(i):
    o=[f'\n## {i}']
    try:
        h=get('https://www.youtube.com/watch?v='+i+'&hl=en')
        d=json.loads(re.search(r'ytInitialData\s*=\s*(\{.*?\});\s*</script>',h,re.S)[1])
        m=re.search(r'ytInitialPlayerResponse\s*=\s*(\{.*?\});\s*(?:var|</script>)',h,re.S);p=json.loads(m[1]) if m else {}
        v=p.get('videoDetails',{});o.append(f"{v.get('title')} | {v.get('lengthSeconds')}s | {v.get('viewCount')}")
        ch={(c.get('timeRangeStartMillis',0)//1000,(c.get('title') or {}).get('simpleText','')) for c in find(d,'chapterRenderer')}
        o.append('Kapitel: '+' · '.join(f'{a//60}:{a%60:02} {b}' for a,b in sorted(ch))[:900])
        hm=[x for l in find(d,'markers') if isinstance(l,list) for x in l if isinstance(x,dict) and 'intensityScoreNormalized' in x]
        o.append('Peaks: '+', '.join(f"{int(x['startMillis'])//60000}:{int(x['startMillis'])//1000%60:02}={x['intensityScoreNormalized']:.2f}" for x in sorted(hm,key=lambda x:-x['intensityScoreNormalized'])[:7]))
        tr=list(find(p,'captionTracks'));o.append('Tracks: '+str([t.get('languageCode')+('-auto' if t.get('kind') else '') for t in tr[0]][:8] if tr else None))
        if tr:
            t=next((t for t in tr[0] if t['languageCode'].startswith('en')),tr[0][0]);x=get(t['baseUrl']+'&fmt=json3')
            o.append('Transkript: '+(' '.join(''.join(s['utf8'] for s in e.get('segs',[])) for e in json.loads(x)['events'] if e.get('segs')).replace('\n',' ')[:1100] if x else 'leer/gesperrt'))
        o.append('Beschreibung: '+v.get('shortDescription','')[:250].replace('\n',' '))
    except Exception as e:o.append(f'FEHLER {type(e).__name__}: {e}')
    return '\n'.join(o)
with ThreadPoolExecutor(3) as p:print(*p.map(an,sys.argv[1:]))
