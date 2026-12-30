QUIET=['why','may'];HOT=['cut','run','raid','bones','slab','end']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0']
x=0.1
while x<A('trek'):add(x,heart(),.55);add(x+.22,heart(),.36);x+=.8
w=band(R.normal(size=n),250,1000);w/=abs(w).max()                  # Wind
for a,b,v in((0,A('trek'),.45),(A('storm'),A('found'),.45),(A('cedar'),A('may'),.18),(A('slab')+3,A('check'),.3),(A('you'),D,.35)):
    e=np.clip((t-a)/.4,0,1)*np.clip((b-t)/.4,0,1)*(.65+.35*np.sin(t*2.1)*np.sin(t*.9));m[:,0]+=w*e*v;m[:,1]+=np.roll(w,1300)*e*v
add(.75,band(R.normal(size=30000),2500,9000)*np.hanning(30000),.5)  # Schnitt im Zelt
for k in('raid','may','bones','slab'):add(A(k)-.75,riser(.8),.13)
for k,q in(('found',C('found',1)-A('found')),('found',C('found',1)-A('found')+.55),('found',C('found',1)-A('found')+1.1),('check',.55),('check',1.35)):add(A(k)+q,bell(880),.05)
add(A('check')+2.35,thud(70,.45),.9);add(A('file')+2.1,thud(80,.35),.9);add(C('three',1)+.7,thud(75,.4),.6)
q=A('geiger')+.1
while q<A('file'):add(q,band(R.normal(size=500),1500,7000)*np.exp(-np.arange(500)/70),.5,R.uniform(-.4,.4));q+=R.exponential(.16 if q<A('geiger')+1.6 else .035)
rum=band(R.normal(size=int(2.6*sr)),30,220);add(C('slab',1)+.4,rum/abs(rum).max()*np.hanning(len(rum)),.9)
