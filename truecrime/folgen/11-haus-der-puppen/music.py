QUIET=['toter','valentin','frage'];HOT=['zwoelf']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
m=mus
for c in(0,1):m[:,c]+=.05*(np.sin(2*np.pi*46*t+c)+.7*np.sin(2*np.pi*48.7*t))*(.6+.4*np.sin(.5*t))
def summ(f,d):                                              # tiefes Summen einer Maennerstimme
    x=np.arange(int(d*sr))/sr;ph=2*np.pi*np.cumsum(f*(1+.009*np.sin(2*np.pi*5.2*x)*np.clip(x/.25,0,1)))/sr
    return sum(np.sin(ph*h)*a for h,a in((1,1),(2,.5),(3,.16),(4,.06)))*np.clip(x/.07,0,1)*np.clip((d-x)/.09,0,1)
def uhr(f):
    x=np.arange(int(1.5*sr))/sr;return sum(np.sin(2*np.pi*f*h*x)*a*np.exp(-x*(2.4+h)) for h,a in((1,1),(3.01,.35),(6.2,.1)))
# Brautchor aus "Lohengrin" (Wagner, gemeinfrei)
LI=[(0,1),(5,.75),(5,.25),(5,2),(0,1),(7,.75),(4,.25),(5,2)]
def lied(z,g0,be,fn,v,pan=0,tr=1.):
    for n_,d in LI:
        add(z,fn(g0*2**(n_/12),d*be) if fn is summ else fn(g0*2**(n_/12)),v,pan);z+=d*be
    return z
lied(A('toter')+.2,523,.46,uhr,.07);lied(C('summen',0)+.5,131,.5,summ,.17,.7);lied(A('valentin')+.3,523,.62,uhr,.075);lied(A('zwoelf')+.1,523,.5,uhr,.05)
m=fx
E_=C1('frage',1);S_=E_+1.75
lied(E_+.1,117,.36,summ,.22)
def klick(f=1500):
    x=np.arange(int(.05*sr))/sr;return (np.sin(2*np.pi*f*x)+.7*R.normal(size=len(x)))*np.exp(-x*110)
z=0
while z<E_:add(z,klick(1250 if int(z*2)%2 else 1000),.07,.3);z+=.5                # Standuhr
e=C1('zimmer',1);b=C('zimmer',1)
for x in(.33,.45,.60,.80):add(b+(e-b)*x,klick(700),.5);add(b+(e-b)*x,thud(110,.2),.4)
z=C('toter',1)+.1
add(z,boom(),.8);add(A('toter')+.6,creak(.7),.2);add(C('leute',2),boom(),.6)
for k in('arzt','magd','witwe','summen'):add(A(k)+.05,thud(75,.3),.6)
add(C1('zwoelf',1)-.1,boom(),.7);add(C('valentin',1)+1.1,riser(.9),.12)
z=A('zwoelf')
while z<S_-.2:add(z,heart(),.42);add(z+.21,heart(),.28);z+=.82-.2*(z-A('zwoelf'))/(S_-A('zwoelf'))
def kreisch(d=1.):
    x=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*x*(1+.012*np.sin(x*41+f))+f) for f in(1174,1244,1318,1661))/4*np.clip(x/.01,0,1)*np.exp(-x*1.8)
for q in(mus,fx):q[int((S_-.28)*sr):int(S_*sr)]*=.03
add(S_,kreisch(),.42);add(S_,boom(),1.);add(S_,klick(2200),.6)
for q in(mus,fx):q[int((S_+1.08)*sr):]*=.03
