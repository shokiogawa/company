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
ci=circ(3900,5600)*(.55+.45*np.sin(2*np.pi*t*17))*env([(0,0),(1.8,0),(2.5,1),(5,1),(5.8,0),(12,0)])*.022;o+=ci[:,None]
sea=circ(300,5000)*env([(0,0),(6.7,0),(7.2,1),(8.4,1),(8.9,0),(12,0)])*.05;o+=sea[:,None]
def swish(d,a,b):x=T(d);return bp(rng.normal(size=len(x)),a,b)*np.sin(np.pi*x/d)**2
add(swish(1.3,300,2500),1.2,.5)
for i in range(9):add(swish(.17,250,1800),(412+i*10.5+9.5)/65-.5-.085,.95,(-1)**i*.5)
add(swish(.5,500,3500),2.1,.6,.3);add(swish(.9,300,2200),2.45,.8)   # hat flies off, loop
def pop(f):x=T(.12);return np.sin(2*np.pi*(f*x+f*1.2*x*x*4))*np.exp(-x*28)
add(pop(520),2.92,.45);add(pop(780),3.0,.3)
for i in range(8):                                                     # level-crossing bell
    x=T(.24);add((np.sin(2*np.pi*(740 if i%2 else 700)*x)+.5*np.sin(2*np.pi*1480*x))*np.exp(-x*12)*np.minimum(1,x/.003),3.5+i*.19,.1*min(1,.3+i*.15)*(1 if i<6 else .6))
add(swish(.35,200,1600),4.28-.1,1.0)
for z in range(90,385,27):add(swish(.13,500,2600),z/65-.5,.25 if z>150 else .1,.8)
for i in range(11):
    t0=8.95+i*.19-.5+.12;x=T(1.1);b=np.sin(2*np.pi*(62*x+14*np.exp(-x*14)))*np.exp(-x*6)+bp(rng.normal(size=len(x)),60,700)*np.exp(-x*9)*1.3;add(b,t0,.3,(-1)**i*.5)
    x=T(.9);add(bp(rng.normal(size=len(x))*(rng.random(len(x))<.004)*9,2000,9000)*np.exp(-x*2.6),t0+.25,.35,(-1)**i*.5)
def bell(f,d=1.6,k=3):x=T(d);return(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*6))*np.exp(-x*k)*np.minimum(1,x/.004)
for a,f in((0.15,2349),(2.9,2637),(4.9,2349)):add(bell(f,2,2.2),a,.05,.4)
# original 120 bpm loop: 6 bars, pluck + bass + pad
n=lambda m:440*2**((m-69)/12)
ch=[(62,66,69,73),(59,62,66,69),(67,71,74,78),(69,73,76,79),(67,71,74,78),(69,73,76,81)]
for b,c in enumerate(ch):
    for s,i in enumerate((0,2,1,3,2,1,3,2)):add(bell(n(c[i]+12),.9,5),b*2+s*.25,.075,(-1)**s*.3)
    x=T(2.2);p=sum(np.sin(2*np.pi*n(m)*x+.3*np.sin(2*np.pi*5*x)) for m in c)*np.sin(np.pi*x/2.2)**.6;add(p,b*2,.022)
    for s in(0,.75,1,1.75):x=T(.4);add(np.sin(2*np.pi*n(c[0]-24)*x)*np.exp(-x*5)*np.minimum(1,x/.006),b*2+s,.19)
    if b>0:
        for s in range(4):x=T(.16);add(np.sin(2*np.pi*(50*x+5*(1-np.exp(-x*40))))*np.exp(-x*22),b*2+s*.5,.3)
o=np.tanh(o*1.3);o*=.8/abs(o).max();wavfile.write('a.wav',SR,(o*32767).astype('int16'))
