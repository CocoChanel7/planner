# Ruhiger Krimi-Puls mit Denkpausen: bei "frage" bleibt nur Uhr und Herzschlag.
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
def tick(f=1500):
    x=np.arange(int(.05*sr))/sr;return (np.sin(2*np.pi*f*x)+.6*R.normal(size=len(x)))*np.exp(-x*110)
def wusch(d=.35):
    x=np.arange(int(d*sr))/sr;q=band(R.normal(size=len(x)),300,3000);return q/abs(q).max()*np.sin(np.pi*x/d)**2
m=mus;aus=C1('strom')-.35;an=C('tot')+.95;weg=D-.62
def still(x):return aus<x<an or x>weg
for f,a in((55,1),(82.4,.6),(110,.3)):
    for c in(0,1):m[:,c]+=.042*a*sum(np.sin(2*np.pi*(f+.25*c)*h*t)/h**1.8 for h in range(1,5))*(.7+.3*np.sin(.5*t+f))
B_=(110,103.8,98,103.8);N=(440,523,659,523,415,523,622,523);x=.1;i=0
while x<D-.7:
    ruhig=sc['frage']['t0']+1<x<sc['cdb']['t0']
    if not still(x):
        if i%4==0:add(x,pluck(B_[i//8%4]),.2)
        if not ruhig and i%2==0:add(x,pluck(N[i//2%8]),.06,(-1)**(i//2)*.4)
        if i%8==4:add(x,thud(55,.3),.4)
    x+=.3;i+=1
for q in(mus,):q[int(aus*sr):int(an*sr)]*=.08;q[int(weg*sr):]*=.1
m=fx;x=0;i=0
while x<D-.1:add(x,tick(1300 if i%2 else 1000),.13 if sc['frage']['t0']<x<sc['wer']['t0'] else .06,-.4);x+=.5;i+=1
for s in T['scenes'][1:]:
    if s['id'] not in('cdb','tot','ende','witwe','frage'):add(s['t0']-.15,wusch(),.14)
for k in('cdb',):
    for j in range(3):add(C(k,j),thud(70+12*j,.3),.75);add(C(k,j)+.02,bell(880+220*j)[:int(.6*sr)],.06)
add(C('falle',1),boom(),.7);add(0,boom(),.8);add(.4,riser(C('start',1)-.3),.16);add(C('start',1),boom(),1.1)
for j in range(4):add(.75+j*(C('start',1)-.8)/4,thud(95+10*j,.15),.7)
w=band(R.normal(size=n),200,900);w/=abs(w).max();e=np.clip((t-A('hotel'))/.6,0,1)*np.clip((aus-t)/.5,0,1)
for c in(0,1):m[:,c]+=np.roll(w,c*1500)*.22*e*(.7+.3*np.sin(1.7*t))
add(aus,tick(700),1.3);add(aus,thud(90,.25),.8);add((aus+an)/2,thud(120,.2),.7);add(an,tick(900),1.2);add(C('tot',1)+.75,boom(),.9)
for i in range(1,5):add(C('plan',i),thud(200,.1),.5)
add(C('regel',2)+.2,boom(),.6);add(C('luege',2)+.2,boom(),.9)
for k in('arzt','koech','gaert','witwe'):add(C(k,1),thud(150,.15),.7);add(C(k,1)+.45,boom(),.35);add(C(k,2)-.05,bell(990)[:int(.4*sr)],.05)
x=C1('frage',2)+.2
while x<sc['frage']['t1']-.3:add(x,heart(),.5);x+=.85
add(C('ende',2)-.2,riser(2.2),.14);add(weg,wusch(.4),.5);add(weg+.02,boom(),.7)
