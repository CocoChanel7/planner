# News-Beat: treibender Puls, Kick, Hi-Hat. Bei Todesfaellen ruhig.
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
still=[(C('nl',3)-.1,sc['nl']['t1']),(A('zwei'),sc['zwei']['t1'])]
leise=lambda x:any(a<=x<b for a,b in still)
BPM=.47;CH=[(55,110,164.8),(43.65,87.3,130.8),(65.4,98,164.8),(49,98,146.8)]
m=mus
def kick():
    x=np.arange(int(.22*sr))/sr;return np.sin(2*np.pi*(45*x+28*(1-np.exp(-x*32))/8))*np.exp(-x*15)
def hat(d=.04):
    x=np.arange(int(d*sr))/sr;return R.normal(size=len(x))*np.exp(-x*120)
def snare():
    x=np.arange(int(.16*sr))/sr;return (R.normal(size=len(x))*.6+np.sin(2*np.pi*190*x))*np.exp(-x*24)
x=0;i=0
while x<D-.4:
    ch=CH[(i//8)%4]
    if not leise(x):
        add(x,kick(),.34)
        if i%2:add(x,snare(),.07)
        for j in range(4):add(x+j*BPM/4,hat(),.022 if j%2 else .035,.3)
        for j in range(4):add(x+j*BPM/4,pluck(ch[j%3]*(2 if j%2 else 1)),.1,(-1)**j*.3)
    elif i%4==0:add(x,bell(440*(1,.84,.75)[i//4%3]),.06)
    x+=BPM;i+=1
for k in range(int(D/(BPM*8))+1):
    a=k*BPM*8;e=np.clip((t-a+.3)/.4,0,1)*np.clip((a+BPM*8-t)/.4,0,1)
    for f in CH[k%4]:
        for c in(0,1):m[:,c]+=e*.022*sum(np.sin(2*np.pi*(f*2+.4*c)*h*t)/h**1.6 for h in(1,2,3,4,5))
m=fx
def knall(d=.9):
    x=np.arange(int(d*sr))/sr;y=band(R.normal(size=len(x)),60,2600)*np.exp(-x*6);y/=abs(y).max();return y+np.sin(2*np.pi*(40*x+14*(1-np.exp(-x*9))))*np.exp(-x*5)
def pfeif(d=.8):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*np.cumsum(np.interp(x,[0,d],[700,2300]))/sr)*np.clip(x/.1,0,1)*np.clip((d-x)/.05,0,1)*.5
def zisch(d):
    q=band(R.normal(size=int(d*sr)),2500,9000);return q/abs(q).max()*(.6+.4*R.random(len(q)))
def sirene(d):
    x=np.arange(int(d*sr))/sr;f=np.where((x%.9)<.45,440,587);y=np.sin(2*np.pi*np.cumsum(f)/sr);return (y+.3*np.sign(y))*np.clip(x/.3,0,1)*np.clip((d-x)/.4,0,1)
def wusch(d=.35):
    x=np.arange(int(d*sr))/sr;q=band(R.normal(size=len(x)),400,4000);return q/abs(q).max()*np.sin(np.pi*x/d)**2
def glas(d=.9):
    y=np.zeros(int(d*sr))
    for _ in range(26):
        o=int(R.random()*.45*sr);x=np.arange(len(y)-o)/sr;y[o:]+=np.sin(2*np.pi*(2200+4500*R.random())*x)*np.exp(-x*(18+25*R.random()))*R.random()
    return y/3
for s in T['scenes'][1:]:add(s['t0']-.15,wusch(),.22)
h=c_=None
add(0,zisch(C('hook',3)+.6),.06);add(C('hook',1)+.3,thud(160,.1),.6);add(C('hook',3)+.6,thud(60,.4),.9);add(C('hook',3)+.65,riser(.7),.1)
a=C('kirche',1);L=C1('kirche',1)-a;add(a+L*.3,pfeif(L*.2+.2),.1);add(a+L*.5+.2,glas(),.3);add(a+L*.86,knall(),.75)
add(A('glueck')+C('glueck',1)-A('glueck'),wusch(.5),.3)
b=C('berlin');add(b,sirene(C('berlin',2)-b),.045);d=C('berlin',2)
for s in(.35,1.35):add(d+s,thud(70,.3),1.);add(d+s+.5,knall(),.55)
add(A('frage')+.1,thud(80,.3),.9);add(C('nl',1)+.25,thud(80,.3),1.)
for s,q in((0,.5),(.35,.3),(.8,.45),(1.1,.3)):add(C('nl',2)+s,knall(.7),q,(-1)**int(s*10)*.5)
for j in range(7):add(A('fuenf')+j*.25,thud(900,.03),.5)
X=C('mont',2)+.5;add(C('mont',1)+.3,zisch(X-C('mont',1)),.035);add(X-.7,riser(.7),.14);add(X,knall(1.6),1.25);add(X,boom(),1.);add(C('mont',3)+.05,glas(1.),.35);add(C('mont',3)+.3,glas(1.),.25,.5);add(C('mont',4),sirene(sc['mont']['t1']-C('mont',4)),.035)
X=C('sindel',2)+.35;add(A('vater'),zisch(X-A('vater')),.06);W_=C('sindel',1)+(C1('sindel',1)-C('sindel',1))*.5;add(W_,wusch(.4),.5);add(X,knall(1.3),1.2);add(X+.5,zisch(C('sindel',4)-X-.5),.03);add(C('sindel',3)+.2,zisch(1.8),.05)
add(C('ende',1),thud(90,.2),.7)
