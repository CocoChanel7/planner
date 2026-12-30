QUIET=['mama','leer','ende'];HOT=['praxis','flucht']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
m=mus
for c in(0,1):m[:,c]+=.045*(np.sin(2*np.pi*49*t+c)+.7*np.sin(2*np.pi*51.6*t))*(.6+.4*np.sin(.6*t))
def schritte(a,b,d,v,f=70):
    z=a;i=0
    while z<b:add(z,thud(f,.14),v,(-1)**i*.25);z+=d;i+=1
schritte(A('hook'),C('hook',2),.273,.4);schritte(C('hotel',1),C('hotel',2),.5,.16);schritte(A('raus'),C('raus',2),.5,.16)
schritte(C('praxis',2),C('flucht',1),.273,.45);schritte(C('flucht',2),sc['flucht']['t1'],.273,.35)
add(C('streit',1)+.95,thud(60,.3),.9);add(C('streit',1)+.95,boom(),.5)
x=np.arange(int(3.2*sr))/sr;add(C('streit',1)+1.05,np.sin(2*np.pi*3400*x)*np.exp(-x*.9),.035)     # Pfeifen im Ohr
add(C('praxis')+.75,creak(.5),.16);add(C('praxis',1),boom(),.7);add(C('hotel',2)+.9,thud(110,.3),.3)
z=A('mama')
while z<sc['mama']['t1']:add(z,heart(),.4);add(z+.21,heart(),.26);z+=.85
r=band(R.normal(size=n),200,1200);r/=abs(r).max();q=np.clip((t-C('flucht',2))/.6,0,1)*np.clip((sc['flucht']['t1']-t)/.4,0,1);m[:,0]+=r*q*.2;m[:,1]+=np.roll(r,1200)*q*.2
add(A('praxis')-.1,riser(max(.6,C('praxis',1)-A('praxis'))),.13)
