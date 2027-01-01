QUIET=['cda','cdb','ausa'];HOT=['paul','lebt']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
def tick(f=1500):
    x=np.arange(int(.05*sr))/sr;return (np.sin(2*np.pi*f*x)+.6*R.normal(size=len(x)))*np.exp(-x*110)
m=mus
for c in(0,1):m[:,c]+=.045*(np.sin(2*np.pi*55*t+c)+.7*np.sin(2*np.pi*58.3*t))*(.6+.4*np.sin(.5*t))
aus=[(C('ausa',0)+.25,C('ausa',1)+.2),(C('ausb',0)+.25,C('ausb',3)+.2)]
for a,b in aus:
    for q in(mus,):q[int(a*sr):int(b*sr)]*=.06
m=fx;z=0;i=0
while z<D:add(z,tick(1300 if i%2 else 1000),.1,-.5);z+=.5;i+=1                     # Standuhr
w=band(R.normal(size=n),150,700);w/=abs(w).max();m[:,0]+=w*.05*(1+.5*np.sin(.9*t));m[:,1]+=np.roll(w,2000)*.05*(1+.5*np.sin(.9*t))   # Wind
for a,b in aus:add(a,tick(700),1.3);add(a,thud(90,.25),.7);add(b,tick(900),1.3);add(b,boom(),.9);add((a+b)/2-.25,creak(.5),.2,-.4)
for k in('cda','cdb'):
    for j in range(3):add(C(k,j),thud(70+12*j,.3),.8);add(C(k,j)+.02,bell(880+220*j)[:int(.6*sr)],.07)
    add(C(k,2)-.1,riser(.8),.16)
def schrei(d=1.15):                                                                 # kuenstlicher Schrei
    x=np.arange(int(d*sr))/sr;f=np.interp(x,[0,.12,.6,d],[620,1180,1080,720])*(1+.025*np.sin(2*np.pi*8*x));p=2*np.pi*np.cumsum(f)/sr
    y=sum(np.sin(p*h)*a for h,a in((1,1),(2,.8),(3,.55),(4,.25),(5,.12)))+.35*band(R.normal(size=len(x)),1200,5000)/2;return y/3*np.clip(x/.03,0,1)*np.clip((d-x)/.35,0,1)
s=C('ausb',2)+.1;add(s+.35,schrei(),.3,-.3);add(s,thud(60,.3),.8);add(s+.55,thud(120,.15),1.)
add(A('ruth')+.05,boom(),.7);add(C('leer',0),boom(),.4);add(C('zwoelf',1)+.1,boom(),.9);add(C('zwoelf',2)+.55,thud(140,.12),.8);add(C('zwoelf',2)+.72,thud(130,.12),.7)
add(C('paul',1)+.9,boom(),.6);add(C('falsch')+.5,boom(),1.);add(C('denn')+1.,boom(),.6)
def hauch(d=1.7):
    x=np.arange(int(d*sr))/sr;return band(R.normal(size=len(x)),500,3500)*np.sin(np.pi*x/d)**1.5*2
add(C('lebt',2)+.35,hauch(),.35,-.2)
z=C('denn',1)
while z<D-.9:add(z,heart(),.42);add(z+.21,heart(),.28);z+=.78
e=C('denn',4)
for j in range(4):add(e+j*(C1('denn',4)-e+.25)/4,thud(85,.2),.7)
