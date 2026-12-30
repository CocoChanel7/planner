QUIET=['hook','voice'];HOT=['who','risk','c4','wahl','end']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0']
rn=band(R.normal(size=n),900,6000);rn/=abs(rn).max()              # Regen
e=np.clip(t/.5,0,1)*np.clip((D-t)/.5,0,1);m[:,0]+=rn*e*.13;m[:,1]+=np.roll(rn,900)*e*.13
x=A('who')
while x<D-1:add(x,heart(),.5);add(x+.21,heart(),.32);x+=.78
def ping(z):add(z,bell(1318),.07);add(z+.11,bell(1760),.06)
for z in(C('up',1),C('msg',1)-.1,C('msg',2)-.1,C('c2',2)-.1,C('c2',3)-.1):ping(z)
for q in(.1,.9):ping(C('c4',2)+q)
for z in(C('end',2)+.2,C('c4',1)):add(z,creak(),.24)
add(A('wahl')-.75,riser(.8),.13);add(C('end',1)-.7,riser(.75),.13);add(C('end',1),boom(),.6);add(A('c1')+.8,creak(),.16)
for k in('ask','wahl'):
    for i in(1,2):add(C(k,i),thud(85,.35),.7)
