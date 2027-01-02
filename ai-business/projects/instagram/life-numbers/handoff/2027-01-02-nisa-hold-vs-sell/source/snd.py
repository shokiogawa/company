import numpy as np,wave
R=44100;D=34.8;a=np.zeros(int(R*(D+2)));rg=np.random.default_rng(4)
def add(x,t,g):i=int(t*R);a[i:i+len(x)]+=g*x[:len(a)-i]
def T(d):return np.arange(int(R*d))/R
def mar(n,d=.7):t=T(d);f=440*2**((n-69)/12);e=np.minimum(t/.004,1);return e*(np.sin(2*np.pi*f*t)*np.exp(-6*t)+.3*np.sin(2*np.pi*4*f*t)*np.exp(-22*t))
def kick():t=T(.3);return np.sin(2*np.pi*(48*t+6*(1-np.exp(-30*t))))*np.exp(-13*t)
def sw(f0,f1,d):t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/d)**2
def noise(d,k):t=T(d);return rg.normal(size=len(t))*np.exp(-k*t)
quiet=lambda t:9.3<=t<12.8
ch=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]];b=.5
for k in range(int(D/b)):
    t=k*b
    if quiet(t) or t>D-1:continue
    c=ch[(k//4)%4];add(mar(c[k%3]+12,.45),t,.10)
    if k%4==0:add(mar(c[0]-12,1),t,.2)
    if k%2==0:add(kick(),t,.22)
    add(noise(.04,90),t+.25,.025)
for t in [2.65,5.65,19.25,23.05,27.25,31.85]:add(sw(300,900,.28),t,.2)
add(kick(),.3,1.)
for j,n in enumerate([72,76,79]):add(mar(n+12,.8),.3+j*.05,.22)
for k in range(10):add(mar(84+k%4*2,.12),3.4+k*.13,.12)
for k in range(28):add(mar(76+k//4*2,.08),6.+k*.11,.05)
add(sw(900,170,.75),9.1,.34);add(kick(),9.8,1.1);add(noise(.3,12),9.8,.15)
for k in range(5):add(kick(),10.25+k*.5,.32)          # heartbeat while the question is up
add(kick(),12.9,.9);add(mar(84,.5),12.9,.25);add(mar(67,.7),13.15,.28)
add(sw(200,1100,1.8),14.2,.16)
for k in range(38):add(mar(72+k//3,.08),14.2+k*.11,.05)
for j,n in enumerate([72,76,79,84]):add(mar(n+12,.9),20.75+j*.05,.24)
add(kick(),20.75,1.);add(sw(600,150,1.6),23.7,.13)
add(kick(),25.5,1.);add(mar(64,1),25.5,.3);add(mar(60,1),25.58,.3)
for t in [27.8,28.2,28.9,29.3]:add(mar(86,.4),t,.22);add(kick(),t,.35)
for j,n in enumerate([72,79,84,91]):add(mar(n+12,.9),32.15+j*.08,.24)
a=a[:int(R*D)];f=int(R*.5);a[-f:]*=np.linspace(1,0,f);a=np.tanh(a*1.1);a/=abs(a).max()*1.1
w=wave.open('a.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((a*32767).astype('<i2').tobytes())
