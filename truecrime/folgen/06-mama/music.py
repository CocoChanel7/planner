QUIET=['hook','voice','up','dark','c3'];HOT=['who','risk','end']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0']
rn=band(R.normal(size=n),900,6000);rn/=abs(rn).max()              # Regen
e=np.clip(t/.5,0,1)*np.clip((D-t)/.5,0,1);m[:,0]+=rn*e*.13;m[:,1]+=np.roll(rn,900)*e*.13
x=A('who')
while x<D-1:add(x,heart(),.5);add(x+.21,heart(),.32);x+=.78
def ping(z):add(z,bell(1318),.07);add(z+.11,bell(1760),.06)
for z in(C('up',1),C('msg',1)-.1,C('msg',2)-.1,C('c2',5),C('c2',6)-.1):ping(z)
for z in(C('end',2)+.2,C('c3',1)+.2):add(z,creak(),.24)
add(A('wahl')-.75,riser(.8),.13);add(C('end',1)-.7,riser(.75),.13);add(C('end',1),boom(),.6);add(A('c1')+.8,creak(),.16)
for k in('ask','wahl'):
    for i in(1,2):add(C(k,i),thud(85,.35),.7)

def kreisch(d=1.3):                                              # dissonante Streicher
    x=np.arange(int(d*sr))/sr;y=sum(np.sin(2*np.pi*f*x*(1+.012*np.sin(x*41+f))+f)*(.6+.4*np.sin(2*np.pi*13*x+f)) for f in(1174,1244,1318,1396,1661,1760));return (y/6+.25*band(R.normal(size=len(x)),2000,7000)/.3*.3)*np.clip(x/.012,0,1)*np.exp(-x*1.5)
def atem(d=1.15):
    x=np.arange(int(d*sr))/sr;y=band(R.normal(size=len(x)),350,2300);return y/abs(y).max()*np.sin(np.pi*x/d)**2
E_=C('end',2)+1.75
for z,v in((C('who',1)+.35,.15),(C('who',1)+1.3,.24),(A('risk')+.1,.2),(C('dark',2)+.95,.42),(E_,.5),(E_+.7,.4)):add(z,kreisch(),v)
add(C('dark',2)+.95,boom(),1.);add(C('c1',0)+1.25,band(R.normal(size=20000),200,1800)*np.hanning(20000),.9,.3)
for i in range(9):add(C('c3',1)+.9+i*.085,band(R.normal(size=1600),1800,6000)*np.exp(-np.arange(1600)/260),.7,.5)   # Kratzen am Holz
for i in range(3):add(C('end',0)+.3+i*.55,thud(58,.5),.9)          # Schlaege an der Tuer
add(E_,boom(),1.);add(E_-1.2,riser(1.2),.2);add(A('dark')+.55,thud(55,.7),1.)
for i in range(3):add(C('dark',1)-.1+i*1.25,atem(),.4,.5)
for i in range(4):add(C('dark',0)+.9+i*.42,thud(62,.3),.45,-.4)        # Schritte
m=mus                                                             # tiefer Dauerton + Spieluhr
for c in(0,1):m[:,c]+=.05*(np.sin(2*np.pi*41.2*t+c)+np.sin(2*np.pi*43.7*t))*(.6+.4*np.sin(.7*t))
for i,f in enumerate((1318,1174,1046,1174,1244)):
    for b in(A('hook')+.3,A('c3')+.2):add(b+i*.52,bell(f),.05,(-1)**i*.5)
for a,b in((E_-.45,E_),):                                         # Stille vor dem Schreck
    mus[int(a*sr):int(b*sr)]*=.05
