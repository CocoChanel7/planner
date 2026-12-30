QUIET=['d'];HOT=['c','f']
exec(open(sys.argv[0].replace('audio.py','music_default.py')).read())
C=lambda k:sc[k]['caps'][0]['t0']
for i in range(7):add(A('b')+.2+i*.4,band(R.normal(size=6000),1800,6000)*np.hanning(6000),.16)
add(A('d')-.1,riser(.7),.1);add(A('e')-.75,riser(.9),.12);add(A('d')+.6,thud(60,.6),.7)
w=band(R.normal(size=n),200,800);w/=abs(w).max();e=np.clip((t-A('g')+1)/1.2,0,1)*(.6+.4*np.sin(t*1.3));m[:,0]+=w*e*.3;m[:,1]+=np.roll(w,900)*e*.3
