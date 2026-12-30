QUIET=['ruf','zeit','weg','licht'];HOT=['hand','frage']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0'];C1=lambda k,i=0:sc[k]['caps'][i]['t1']
w=band(R.normal(size=n),150,900);w/=abs(w).max();e=np.clip(t/.5,0,1)*np.clip((D-t)/.5,0,1)*(.6+.4*np.sin(.8*t))
m[:,0]+=w*e*.17;m[:,1]+=np.roll(w,1500)*e*.17
x=A('haus')
while x<D-3:add(x,heart(),.45);add(x+.21,heart(),.3);x+=.82-.18*x/D
def kreisch(d=1.3):
    x=np.arange(int(d*sr))/sr;y=sum(np.sin(2*np.pi*f*x*(1+.012*np.sin(x*41+f))+f)*(.6+.4*np.sin(2*np.pi*13*x+f)) for f in(1174,1244,1318,1396,1661,1760));return (y/6+.8*band(R.normal(size=len(x)),2000,7000)*.3)*np.clip(x/.012,0,1)*np.exp(-x*1.5)
E_=C1('frage',2)+.5;L_=C1('licht')-.55
for z,v in((A('hand')+.02,.28),(C('hand',4)+.2,.2),(L_,.34),(E_,.5)):add(z,kreisch(),v)
for i in range(3):add(C1('zeit',2)-.35+i*.45,beep(425,.28),.16)       # Leitung tot
for i in range(3):add(A('tuer')+.35+i*.28,thud(170,.16),.9)           # Riegel
for i in range(5):add(C('mutter',1)+.1+i*.2,bell(2093+i*60)[:9000]*np.exp(-np.arange(9000)/1500),.14)   # Teller
z=C('tochter',2);i=0
while z<sc['tochter']['t1']:add(z,thud(64,.35),.75,(-1)**i*.35);z+=1/2.1;i+=1      # Schritte ueber der Decke
add(L_,thud(150,.15),1.1);add(L_,boom(),.8);add(L_-1.2,riser(1.2),.12)
add(E_,boom(),1.);add(E_,thud(90,.4),1.1);add(E_-1,riser(1.),.2);add(C('haus')+2.4,creak(),.2);add(C('sohn',2)+.3,creak(),.14)
m=mus
for c in(0,1):m[:,c]+=.05*(np.sin(2*np.pi*41.2*t+c)+np.sin(2*np.pi*43.7*t))*(.6+.4*np.sin(.7*t))
for i,f in enumerate((1318,1174,1046,1174,1244)):
    for b in(A('ruf')+.2,A('tochter')+.2):add(b+i*.52,bell(f),.05,(-1)**i*.5)
for a,b in((E_-.35,E_),(L_-.6,L_)):mus[int(a*sr):int(b*sr)]*=.05
