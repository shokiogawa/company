import numpy as np,wave
R=44100;D=33.6;a=np.zeros(int(R*(D+2)));rg=np.random.default_rng(4)
def add(x,t,g):i=int(t*R);a[i:i+len(x)]+=g*x[:len(a)-i]
def T(d):return np.arange(int(R*d))/R
def mar(n,d=.7):t=T(d);f=440*2**((n-69)/12);e=np.minimum(t/.004,1);return e*(np.sin(2*np.pi*f*t)*np.exp(-6*t)+.3*np.sin(2*np.pi*4*f*t)*np.exp(-22*t))
def kick():t=T(.3);return np.sin(2*np.pi*(48*t+6*(1-np.exp(-30*t))))*np.exp(-13*t)
def sw(f0,f1,d):t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/d)**2
def noise(d,k):t=T(d);return rg.normal(size=len(t))*np.exp(-k*t)
quiet=lambda t:10.6<=t<13.8
ch=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]];b=.5
for k in range(int(D/b)):
    t=k*b
    if quiet(t) or t>D-1:continue
    c=ch[(k//4)%4];add(mar(c[k%3]+12,.45),t,.10)
    if k%4==0:add(mar(c[0]-12,1),t,.2)
    if k%2==0:add(kick(),t,.22)
    add(noise(.04,90),t+.25,.025)
for t in [3.05,6.25,18.05,22.25,26.45,30.45]:add(sw(300,900,.28),t,.2)
add(kick(),.3,1.)
for j,n in enumerate([72,76,79,84]):add(mar(n+12,.8),.3+j*.06,.22)
for k in range(3):add(kick(),4.3+k*.3,.6);add(mar(79+k*3,.5),4.3+k*.3,.26)
for k in range(36):add(mar(76+k//5*2,.08),6.6+k*.115,.05)
add(sw(900,200,.6),10.3,.28);add(kick(),10.95,1.);add(noise(.3,12),10.95,.12)
for j,n in enumerate([79,84,88,91]):add(mar(n+12,.9),10.98+j*.07,.2)
add(kick(),12.45,.9);add(mar(67,.7),12.45,.28);add(mar(62,.9),12.65,.28)
add(sw(200,1100,1.6),14.0,.15)
for k in range(32):add(mar(74+k//3,.08),14.0+k*.11,.05)
add(kick(),19.6,1.1)
for j,n in enumerate([72,76,79,84]):add(mar(n+12,.9),19.6+j*.05,.26)
add(sw(500,160,.5),20.3,.16)
for k in range(10):add(mar(84+k%5*2,.12),23.5+k*.075,.14)
add(kick(),24.45,1.);add(mar(84,.8),24.45,.26);add(mar(88,.8),24.53,.24)
for k in range(3):add(mar(91-k*4,.4),27.0+k*.3,.24);add(kick(),27.0+k*.3,.35)
for j,n in enumerate([72,79,84,91]):add(mar(n+12,.9),30.8+j*.08,.24)
a=a[:int(R*D)];f=int(R*.5);a[-f:]*=np.linspace(1,0,f);a=np.tanh(a*1.1);a/=abs(a).max()*1.1
w=wave.open('a.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((a*32767).astype('<i2').tobytes())
