"""Klang-Bibliothek + Runner: python3 audio.py <folge>/music.py (im Build-Ordner)."""
import sys
import json,numpy as np,soundfile as sf
from numpy.fft import rfft,irfft,rfftfreq
T=json.load(open('timeline.json'));sr=44100;D=T['dur'];n=int(D*sr);t=np.arange(n)/sr;R=np.random.default_rng(3)
sc={s['id']:s for s in T['scenes']};mus=np.zeros((n,2));fx=np.zeros((n,2));m=mus
A=lambda k:sc[k]['t0']
def band(x,lo,hi):
    F=rfft(x);f=rfftfreq(len(x),1/sr);return irfft(F*np.exp(-(f/hi)**4)*(1-np.exp(-(f/lo)**4)),len(x))
def add(at,x,v=1,pan=0):
    i=int(at*sr);x=x[:max(0,n-i)];m[i:i+len(x),0]+=x*v*(1-pan);m[i:i+len(x),1]+=x*v*(1+pan)
def boom(d=2.4):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(38*x+9*(1-np.exp(-x*9))))*np.exp(-x*2.1)+.25*band(R.normal(size=len(x)),60,900)*np.exp(-x*9)
def heart():
    x=np.arange(int(.3*sr))/sr;return np.sin(2*np.pi*(48*x+3*(1-np.exp(-x*30))))*np.exp(-x*17)
def thud(f=95,d=.25):
    x=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*x)*.7+band(R.normal(size=len(x)),80,900)*.9)*np.exp(-x*22)
def creak(d=1.1):
    x=np.arange(int(d*sr))/sr;f=np.cumsum(26+20*np.sin(x*2.6)+R.normal(size=len(x))*4)/sr;p=(f%1<.05).astype(float);y=sum(band(p,a,a*1.25) for a in(420,900,1500));return y/abs(y).max()*np.sin(np.pi*x/d)
def riser(d):
    x=np.arange(int(d*sr))/sr;return (band(R.normal(size=len(x)),500,4000)*.5+np.sin(2*np.pi*(90*x+60*x*x/d))*.4)*(x/d)**3
def bell(f):
    x=np.arange(int(3*sr))/sr;return sum(np.sin(2*np.pi*f*h*x)*a*np.exp(-x*(1.4+h*.5)) for h,a in((1,1),(2.76,.4),(5.4,.15)))

def pluck(f):
    x=np.arange(int(.32*sr))/sr;return sum(np.sin(2*np.pi*f*h*x)/h**1.5 for h in range(1,6))*np.exp(-x*13)*np.clip(x/.004,0,1)
def beep(f,d=.16):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*x)*np.clip(x/.01,0,1)*np.clip((d-x)/.02,0,1)
exec(open(sys.argv[1]).read())
for q,name in((mus,'music'),(fx,'fx')):
    q*=(np.clip((D-t)/.5,0,1)*np.clip(t/.05,0,1))[:,None];sf.write(name+'.wav',np.tanh(q*1.1)*.7,sr)
