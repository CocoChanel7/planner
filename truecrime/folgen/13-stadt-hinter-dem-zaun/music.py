# Spieluhr wie im Maerchen; ab Oktober dunkel und ohne Melodie, am Ende kehrt sie einsam zurueck.
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
def uhr(f,d=1.5):
    x=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*h*x)*a*np.exp(-x*(2.6+h*.8)) for h,a in((1,1),(3.01,.35),(6.2,.1)))
m=mus;OK=A('okt');KI=A('kind')
N=[587,0,698,880,0,784,698,587,523,0,659,784,0,698,659,523];x=.1;i=0
while x<OK-.2:
    if N[i%16]:add(x,uhr(N[i%16]),.09,(-1)**i*.35)
    if i%4==0:add(x,pluck((146.8,130.8,116.5,110)[i//4%4]),.16)
    if i%4==2:add(x,pluck((220,196,174.6,164.8)[i//4%4]),.08)
    x+=.25;i+=1
e=np.clip((t-OK+.4)/1.,0,1)*np.clip((A('regeln')-t)/2,0,1)
for f,a in((49,1),(73.4,.7),(98,.45),(116.5,.35)):
    for c in(0,1):m[:,c]+=e*.05*a*sum(np.sin(2*np.pi*(f+.3*c)*h*t)/h**1.7 for h in range(1,6))*(.75+.25*np.sin(.6*t+f))
x=A('welt');i=0
while x<A('kind')-.3:
    add(x,thud(52,.35),.5);
    if i%2:add(x+.3,pluck((110,103.8,98,87.3)[i//2%4]),.12)
    x+=.6;i+=1
x=KI+.2;i=0
while x<D-.2:
    if N[i%16]:add(x,uhr(N[i%16]/1,2.2),.08,(-1)**i*.3)
    x+=.42;i+=1
m=fx
def knall(d=1.):
    x=np.arange(int(d*sr))/sr;y=band(R.normal(size=len(x)),50,1800)*np.exp(-x*5);y/=abs(y).max();return y+np.sin(2*np.pi*(38*x+12*(1-np.exp(-x*9))))*np.exp(-x*5)
def wusch(d=.35):
    x=np.arange(int(d*sr))/sr;q=band(R.normal(size=len(x)),300,3000);return q/abs(q).max()*np.sin(np.pi*x/d)**2
def klatsch(d,n,v=1):
    y=np.zeros(int(d*sr))
    for _ in range(int(d*n)):
        o=int(R.random()*(d-.05)*sr);l=int(.03*sr);y[o:o+l]+=R.normal(size=l)*np.exp(-np.arange(l)/sr*160)*(.4+.6*R.random())
    return y/3*v
def welle(d):
    q=band(R.normal(size=int(d*sr)),200,1800);x=np.arange(len(q))/sr;return q/abs(q).max()*(.5+.5*np.sin(x*1.8))
for s in T['scenes'][1:]:
    if s['id'] not in('okt','kind','gaza'):add(s['t0']-.15,wusch(),.16)
add(0,welle(A('zaun')),.07);add(C('meer')+1.9,thud(60,.3),.7)
for j in range(8):add(C('zaun',2)+j*.32,thud(150,.08),.45)
add(C('brot',1),boom(),.7);add(C('nachbar',2),creak(.7),.2)
add(C('okt',1)-.1,knall(.8),.45)
add(A('welt')+.1,wusch(.8),.3);add(C('welt',1)+1.2,boom(),.9)
for i in range(1,5):
    E=(C1('vert',1)-C('vert',1)-.25) if i==1 else min(.95,C1('vert',i)-C('vert',i)-.15);add(C('vert',i)+E-.25,wusch(.3),.35);add(C('vert',i)+E,knall(),.95)
add(C('sued',2)+(C1('sued',2)-C('sued',2))*.78+.12,knall(1.3),.9)
add(C('risse')+.5,thud(300,.1),.6);add(C('risse',2),wusch(.3),.3)
add(C('waff',1),klatsch(C('waff',3)-C('waff',1),26),.16);add(C('waff',2)+.75,knall(),.6);add(C('waff',3),klatsch(sc['waff']['t1']-C('waff',3),90),.34)
for j in range(3):add(C('regeln')+.35+j*.5,wusch(.3),.3)
