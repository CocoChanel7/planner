QUIET=['regel','hook','zahl','nur','klopf','dark'];HOT=['nur','risk','end']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0']
w=band(R.normal(size=n),150,900);w/=abs(w).max();e=np.clip(t/.5,0,1)*np.clip((D-t)/.5,0,1)*(.6+.4*np.sin(.8*t))   # Wind
m[:,0]+=w*e*.2;m[:,1]+=np.roll(w,1500)*e*.2
x=A('klopf')
while x<D-4:add(x,heart(),.5);add(x+.21,heart(),.32);x+=.78-.2*x/D
def kreisch(d=1.3):
    x=np.arange(int(d*sr))/sr;y=sum(np.sin(2*np.pi*f*x*(1+.012*np.sin(x*41+f))+f)*(.6+.4*np.sin(2*np.pi*13*x+f)) for f in(1174,1244,1318,1396,1661,1760));return (y/6+.8*band(R.normal(size=len(x)),2000,7000)*.3)*np.clip(x/.012,0,1)*np.exp(-x*1.5)
def atem(d=1.15):
    x=np.arange(int(d*sr))/sr;y=band(R.normal(size=len(x)),350,2300);return y/abs(y).max()*np.sin(np.pi*x/d)**2
E_=sc['end']['caps'][2]['t1']+.45
for z,v in((A('nur')+.9,.42),(A('risk')+.1,.2),(C('c2',3)+.5,.16),(C('dark',1)+.9,.22),(E_,.5),(E_+.9,.4)):add(z,kreisch(),v)
add(A('nur')+.9,boom(),1.);add(E_,boom(),1.);add(C('zahl',4)-.1,boom(),.7);add(C('regel',1)+.5,kreisch(),.12);add(E_-1.1,riser(1.1),.2);add(A('wahl')-.75,riser(.8),.13)
for z in(C('hook',1)+1.05,A('licht')+1.15,A('dark')+.5):add(z,thud(120,.2),1.)        # Schalter
for z in[A('klopf')+q for q in(.25,.65,1.05,2.0,2.35,2.7,3.6,3.85,4.1)]+[A('c2')+q for q in(.1,.35,.6,.85,1.1,1.35)]+[C('risk',1)+.9,C('risk',1)+1.2]:add(z,thud(72,.35),.85)
for k,i in(('ask',1),('ask',2),('wahl',1),('wahl',2)):add(C(k,i),thud(85,.35),.7)
add(C('c2',3)+.4,creak(),.26);add(C('dark',2)-.6,creak(),.14)
for i in range(3):add(C('dark',1)-.2+i*1.3,atem(),.4,.5)
m=mus
for c in(0,1):m[:,c]+=.05*(np.sin(2*np.pi*41.2*t+c)+np.sin(2*np.pi*43.7*t))*(.6+.4*np.sin(.7*t))
for i,f in enumerate((1318,1174,1046,1174,1244)):
    for b in(A('regel')+.3,A('c3')+.2):add(b+i*.52,bell(f),.05,(-1)**i*.5)
for a,b in((E_-.35,E_),(A('nur')+.5,A('nur')+.9)):mus[int(a*sr):int(b*sr)]*=.05
