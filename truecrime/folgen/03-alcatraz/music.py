QUIET=['morning','letter'];HOT=['climb','search']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k,i:sc[k]['caps'][i]['t0']
w=band(R.normal(size=n),200,800);w/=abs(w).max()       # Wasser
for a,b,v in((0,A('trio'),.3),(A('raft'),A('morning'),.3),(A('search'),A('fbi'),.2)):
    e=np.clip((t-a)/.5,0,1)*np.clip((b-t)/.5,0,1)*(.6+.4*np.sin(t*1.3));m[:,0]+=w*e*v;m[:,1]+=np.roll(w,900)*e*v
for i in range(12):add(A('dig')+.2+i*.42,band(R.normal(size=6000),1800,6000)*np.hanning(6000),.16)
for q in(.35,2.1,2.9):add(A('trio')+q,band(R.normal(size=3500),1500,8000)*np.exp(-np.arange(3500)/500),.3)
for q in(1.7,4.1):add(A('heads')+q,bell(880),.06)
add(C('morning',1)+.75,thud(85,.4),1.1);add(C('morning',1)+1.05,thud(120,.25),.5)
for i in range(6):add(A('search')+i*.6,beep(560 if i%2 else 700,.5),.07)
for q in(.5,1.5,2.75):add(C('search',1)+q,thud(100),.4)
for q in(1.5,4.2):add(A('fbi')+q,thud(80,.35),.7)
add(C('letter',2)+.25,thud(80,.35),.7)
add(A('morning')-.1,creak(),.12)
