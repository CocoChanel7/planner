QUIET=[s['id'] for s in T['scenes']];HOT=[]
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
def spieluhr(f):
    x=np.arange(int(1.6*sr))/sr;return sum(np.sin(2*np.pi*f*h*x)*a*np.exp(-x*(2.4+h*.8)) for h,a in((1,1),(3.01,.35),(6.2,.12)))
E_=C1('zog')+.15;m=mus
N=[659,784,988,784,740,659,587,659,494,587,659,494,440,494,523,494];x=.3;i=0       # eigenes Schlaflied, wird langsamer und tiefer
while x<A('wolken'):
    k=1-.06*max(0,(x-A('alt'))/(D-A('alt')));add(x,spieluhr(N[i%16]*k),.085,(-1)**i*.35)
    if i%4==0:add(x,spieluhr(N[i%16]*k/2),.07)
    x+=.42+.2*max(0,(x-A('alt'))/(D-A('alt')));i+=1
for c in(0,1):m[:,c]+=.045*(np.sin(2*np.pi*55*t+c)+.7*np.sin(2*np.pi*58.3*t))*np.clip((t-A('ribbel'))/20,0,1)
def klack(f):
    x=np.arange(int(.07*sr))/sr;return (np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*2.7*x)+.4*R.normal(size=len(x)))*np.exp(-x*90)
m=fx;x=.15;i=0                                                                        # Stricknadeln
while x<A('wolken'):
    s=[q for q in T['scenes'] if q['t0']<=x+.01][-1]['id'];v={'oma':.5,'strickt':.6,'faden':.35,'masche':.4,'fried':.4,'alt':.22,'junge':.18}.get(s,.1)
    if not(s=='masche' and x>C('masche',1)+.7):add(x,klack(2100 if i%2 else 1750),v,(-1)**i*.2)
    x+=.17 if i%2 else .19;i+=1
def ratsch(d):
    x=np.arange(int(d*sr))/sr;y=band(R.normal(size=len(x)),900,5000)*(.5+.5*np.sign(np.sin(2*np.pi*(18*x+9*x*x))));return y*np.clip(x/.05,0,1)*np.clip((d-x)/.1,0,1)*2
add(C('ribbel',1),ratsch(.8),.35);add(C('ribbel',2),ratsch(.9),.4);add(C('ribbel',2)+1,ratsch(max(.5,C('ribbel',3)+1.3-C('ribbel',2)-1)),.45);add(C1('alt')*.52+A('alt')*.48,ratsch(2.4),.2)
z=C('masche',1)+.75;add(z,boom(),.8);add(z,creak(.5),.3);add(z+.15,spieluhr(1976),.2)
r=band(R.normal(size=n),900,6000);r/=abs(r).max();q=np.clip((t-A('regen'))/.2,0,1)*np.clip((sc['regen']['t1']-t)/.3,0,1);m[:,0]+=r*q*.45;m[:,1]+=np.roll(r,900)*q*.45
x=np.arange(int(1.9*sr))/sr;add(C('regen',1)+.5,np.sin(2*np.pi*(700*x-150*x*x))*np.sin(np.pi*x/1.9),.09)     # Schrumpfen
def fluest(d):
    x=np.arange(int(d*sr))/sr;return band(R.normal(size=len(x)),1500,6000)*np.sin(np.pi*x/d)*(.5+.5*np.sin(2*np.pi*5.5*x))*2
add(C('baby',1)+.4,fluest(1.8),.3,.6);add(C('baby',1)+.9,fluest(1.5),.26,-.6)
z=C1('junge',2)-.75;add(z+.42,klack(3200),1.);add(z+.52,klack(2700),.7);add(z+.42,bell(2637),.1)
add(A('auch')+.1,boom(),.8);add(A('wolken'),riser(sc['wolken']['t1']-A('wolken')),.22)
z=A('auch')
while z<E_:add(z,heart(),.5);add(z+.21,heart(),.32);z+=.8
add(E_,boom(),1.);add(E_,creak(1.1),.5);add(E_+1.0,riser(.9),.35)
def kreisch(d=1.0):
    x=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*x*(1+.012*np.sin(x*41+f))+f) for f in(1174,1244,1318,1661))/4*np.clip(x/.012,0,1)*np.exp(-x*1.5)
add(E_,kreisch(),.35)
for q in(mus,fx):q[int((E_+1.95)*sr):]*=.04                                          # schwarz und still
