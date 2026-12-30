QUIET=['move','think'];HOT=['ride','four','down','mirror','again']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i=0:sc[k]['caps'][i]['t0']
x=.1
while x<A('move'):add(x,heart(),.5);add(x+.22,heart(),.32);x+=.85
x=A('woman')
while x<A('truth'):add(x,heart(),.5);add(x+.2,heart(),.32);x+=.72
def ding(z,v=.09):add(z,bell(1180),v)
for z in(.8,1.7):ding(z,.07)
for i in(2,3,4,5):ding(C('ride',i)-.05)
ding(C('again',1)-.05);ding(C('again',2)-.05);ding(A('woman')+.1,.06)
hum=band(R.normal(size=n),45,160);hum/=abs(hum).max()          # Aufzugsmotor
for a,b in((0,1.8),(C('ride',1)+.8,A('four')),(A('think'),C('again',3))):
    e=np.clip((t-a)/.3,0,1)*np.clip((b-t)/.3,0,1);m[:,0]+=hum*e*.3;m[:,1]+=hum*e*.3
for k in('four','mirror'):add(A(k)-.75,riser(.8),.14)
add(C('mirror',1),boom(),.7);add(C('ride',5),boom(),.6)
for z in(A('four')+.1,C('down',2)+.6,A('woman')+.1):add(z,creak(),.18)
add(C('down',2)+1.35,thud(80,.35),.8);add(A('house')+.95,thud(60,.5),.7)
