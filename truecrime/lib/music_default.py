# Standard-Musik: Akkordflaeche, Bass-Puls, leiser Impuls pro Szene. m=mus: Musik, m=fx: Effekte
ids=[s['id'] for s in T['scenes']]
CH=[(55,82.4,130.8),(49,73.4,116.5),(51.9,77.8,123.5),(43.7,65.4,103.8)]
cuts=[(A(k),CH[(i//2)%4]) for i,k in enumerate(ids) if i%2==0]
for k,(a,ch) in enumerate(cuts):
    b=cuts[k+1][0] if k+1<len(cuts) else D+2;e=np.clip((t-a+1)/2,0,1)*np.clip((b+1-t)/2,0,1)
    for j,f in enumerate(ch):
        for c in(0,1):
            for d in(-.3,.25+.1*c):m[:,c]+=e*.035*sum(np.sin(2*np.pi*(f+d)*h*t+c+h)/h**1.7 for h in range(1,7))*(.75+.25*np.sin(.5*t+j*2+c))
QUIET=globals().get('QUIET',[]);HOT=globals().get('HOT',[])   # Szenen ohne / mit starkem Puls
x=A(ids[1]);i=0
while x<D-3:
    s=[s for s in T['scenes'] if s['t0']<=x+.01][-1]['id'];ch=[c for a,c in cuts if a<=x+.01][-1]
    if s not in QUIET:add(x,pluck(ch[0]*2*(1,1,1.5,1,1.2,1,1.5,1)[i%8]),.1 if s in HOT else .055)
    x+=.29;i+=1
for b in [.3]+[A(k)+.4 for k in ids[1::3]]:
    for k,f in enumerate((440,523.25,659.25,493.9)):
        if b+k*.7<D:add(b+k*.7,bell(f),.04,(-1)**k*.4)
m=fx
for s in T['scenes']:add(s['t0'],boom(),.4 if s['id'] in HOT or s is T['scenes'][0] else .1)
