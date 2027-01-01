import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;D=12;N=D*SR;rng=np.random.default_rng(3);o=np.zeros((N,2))
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def add(x,t,g=1,pan=0):
    i=(int(t*SR)+np.arange(len(x)))%N   # wraps, so the sound loops with the picture
    np.add.at(o,(i,0),x*g*(1-pan*.6));np.add.at(o,(i,1),x*g*(1+pan*.6))
T=lambda d:np.arange(int(d*SR))/SR
def circ(a,b):
    f=np.fft.rfft(rng.normal(size=N));q=np.fft.rfftfreq(N,1/SR);f*=np.exp(-((np.log(np.maximum(q,1))-np.log((a*b)**.5))/(np.log(b/a)/2))**2);x=np.fft.irfft(f,N);return x/x.std()
t=T(D);env=lambda K:np.interp(t,*zip(*K))
# tau = path time - 0.5
w=env([(0,.8),(1.2,1),(2.3,.9),(3.2,.55),(5.4,.6),(7,.65),(8.6,.5),(10,.9),(11,1),(12,.8)])
for c in(0,1):o[:,c]+=circ(180,900)*w*.055+circ(900,4200)*w*.02*(1+.4*np.sin(2*np.pi*t*(3 if c else 2.5)))
def swish(d,a,b):x=T(d);return bp(rng.normal(size=len(x)),a,b)*np.sin(np.pi*x/d)**2
add(swish(1.3,300,2500),1.2,.5)
P=lambda z:-z/65-.5                                  # when the pup passes depth z
for i,z in enumerate((-206,-245,-284,-323)):add(swish(.2,220,1700),P(z)-.1,.95,(-1)**i*.3)
for z in range(182,366,13):add(swish(.1,700,3000),z/65-.5-.05,.14,.8 if z%2 else -.8)
def thump(f,k,g):x=T(.6);return (np.sin(2*np.pi*(f*x+9*(1-np.exp(-x*25))))*np.exp(-x*k)+bp(rng.normal(size=len(x)),150,1400)*np.exp(-x*11)*.9)*g
add(thump(58,8,1),5.16,1.1);add(thump(75,12,1),5.3,.5)
add(swish(.5,1500,6000),5.1,.35)
for i in range(9):add(swish(.075,900,5000),6.3+i*.058,.55,(-1)**i*.5)          # shake
add(swish(.5,2500,9000),6.5,.55)
def bell(f,d=1.6,k=3):x=T(d);return(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*6))*np.exp(-x*k)*np.minimum(1,x/.004)
def gong(f):x=T(4);return sum(g*np.sin(2*np.pi*f*r*x)*np.exp(-x*k) for g,r,k in((1,1,1),(.6,2.01,1.5),(.35,2.74,2.4),(.25,4.1,4)))*np.minimum(1,x/.01)
add(gong(131),2.0,.16,-.3)
for i,f in enumerate((1568,1760,2093,2349,2637,3136)):add(bell(f,1.4,4),6.58+i*.055,.07,(-1)**i*.5)
for a0 in np.arange(0,12,.5):add(bell(4186,.25,18),a0,.02,.5);add(bell(4699,.25,18),a0+.25,.012,-.5)
# original 120 bpm loop: 6 bars, pluck + bass + pad
n=lambda m:440*2**((m-69)/12)
def koto(m,d=1.5):x=T(d);f=n(m);return sum(np.sin(2*np.pi*f*h*x*(1+.00025*h*h))*np.exp(-x*(2.6+h*1.5))/h**1.15 for h in range(1,8))*np.minimum(1,x/.002)
mel=[[74,None,77,79,None,81,79,77],[74,None,70,74,None,77,None,74],[72,None,74,77,None,79,77,74],[81,None,79,81,None,84,82,81],[82,None,81,79,None,77,79,81],[86,None,84,81,None,79,77,76]]
bs=[50,46,48,45,46,45];cd=[(62,65,69),(58,62,65),(60,64,67),(57,60,64),(58,62,65),(57,61,64)]
for b in range(6):
    for s,m in enumerate(mel[b]):
        if m:add(koto(m),b*2+s*.25,.15,(-1)**s*.25)
    x=T(2.2);add(sum(np.sin(2*np.pi*n(m)*x+.25*np.sin(2*np.pi*4.6*x)) for m in cd[b])*np.sin(np.pi*x/2.2)**.6,b*2,.03)
    for s in(0,.75,1,1.5):x=T(.45);add(np.sin(2*np.pi*n(bs[b])*x)*np.exp(-x*5)*np.minimum(1,x/.006),b*2+s,.2)
    if b>0:
        for s in range(4):x=T(.16);add(np.sin(2*np.pi*(50*x+5*(1-np.exp(-x*40))))*np.exp(-x*22),b*2+s*.5,.28)
o=np.tanh(o*1.3);o*=.8/abs(o).max();wavfile.write('a.wav',SR,(o*32767).astype('int16'))
