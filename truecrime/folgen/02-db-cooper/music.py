# m=mus: Musikspur, m=fx: Effektspur
A=lambda k:sc[k]['t0']
cuts=[(0,(55,82.4,130.8)),(A('desk'),(49,73.4,116.5)),(A('note'),(51.9,77.8,123.5)),(A('demand'),(43.7,65.4,103.8)),(A('route'),(49,73.4,116.5)),(A('jump'),(55,82.4,130.8)),(A('search'),(43.7,65.4,103.8)),(A('river'),(65.4,98,164.8)),(A('end'),(55,82.4,130.8))]
for k,(a,ch) in enumerate(cuts):
    b=cuts[k+1][0] if k+1<len(cuts) else D+2;e=np.clip((t-a+1)/2,0,1)*np.clip((b+1-t)/2,0,1)
    for j,f in enumerate(ch):
        for c in(0,1):
            for d in(-.3,.25+.1*c):m[:,c]+=e*.035*sum(np.sin(2*np.pi*(f+d)*h*t+c+h)/h**1.7 for h in range(1,7))*(.75+.25*np.sin(.5*t+j*2+c))
def pluck(f):
    x=np.arange(int(.32*sr))/sr;return sum(np.sin(2*np.pi*f*h*x)/h**1.5 for h in range(1,6))*np.exp(-x*13)*np.clip(x/.004,0,1)
x=A('desk');i=0   # pulsing bass ostinato builds to the jump, returns for the end
while x<D-3:
    ch=[c for a,c in cuts if a<=x+.01][-1];lvl=.05 if x<A('case') else .1 if x<A('jump')+.7 else 0 if x<A('search') else .055 if x<A('river') else .03 if x<A('end') else .07
    if lvl:add(x,pluck(ch[0]*2*(1,1,1.5,1,1.2,1,1.5,1)[i%8]),lvl)
    x+=.29;i+=1
for b in(.3,A('desk')+1,A('empty'),A('search')+.5,A('river'),A('river')+2.7,A('end')+.5,A('end')+5):
    for k,f in enumerate((440,523.25,659.25,493.9)):
        if b+k*.7<D:add(b+k*.7,bell(f),.04,(-1)**k*.4)
add(A('jump')-1.6,riser(2.3),.13)
m=fx
for s in T['scenes']:add(s['t0'],boom(),.4 if s['id'] in('hook','case','jump','paper') else .1)
w=band(R.normal(size=n),250,1100);w/=abs(w).max()
for a,b,v in((0,A('desk'),.3),(A('jump')+.4,A('empty'),.6),(A('search'),A('paper'),.18)):
    e=np.clip((t-a)/.5,0,1)*np.clip((b-t)/.4,0,1);m[:,0]+=w*e*v;m[:,1]+=np.roll(w,700)*e*v
def beep(f,d=.16):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*x)*np.clip(x/.01,0,1)*np.clip((d-x)/.02,0,1)
for i in range(6):add(A('cockpit')+1.74+i*.435*1.0,beep(880),.12)
for i in range(9):add(A('case')+1.2+i*.4545,beep(1500,.05),.07)
for i in range(4):add(sc['demand']['caps'][1]['t0']+i*.16,thud(),.3)
for i in range(3):add(sc['search']['caps'][1]['t0']+i,thud(70,.4),.5)
for at in(sc['bills']['caps'][1]['t0']+1.2,A('end')+3.15,6.0):add(at,thud(80,.4),.6)
for at in(A('cabin')+.8,A('desk')+2.9):add(at,band(R.normal(size=9000),1500,6000)*np.hanning(9000),.18)
