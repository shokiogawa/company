"""Paint clouds by accumulating lit lobes and displacing their contours."""
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,zoom,gaussian_filter
rng=np.random.default_rng(107)
W,H=1920,1080
y,x=np.mgrid[:H,:W].astype('f')/H
def noise(s):
 a=rng.normal(size=(int(H/s)+3,int(W/s)+3)).astype('f')
 return map_coordinates(a,[y*H/s+1,x*H/s+1],order=3)
def tint(a,b,t):
 t=np.clip(t,0,1)[...,None];return a*(1-t)+b*t
def grad(stops):
 return np.stack([np.interp(y,[a for a,b in stops],[b[i] for a,b in stops]) for i in range(3)],-1)
def save(name,a):Image.fromarray(np.clip(a,0,255).astype('uint8')).save(name+'.png')
d=np.hypot(x-1.235,y-.411)
sky=grad([(0,[25,92,151]),(.20,[78,164,204]),(.39,[255,192,145]),(.54,[255,218,148])])
sky+=np.exp(-3*d[...,None])*[86,30,-32]
wisp=map_coordinates(noise(55),[y*H*6+x*700,x*H*.62],mode='reflect')
sky+=np.maximum(wisp-1.1,0)[...,None]*[22,12,8]
sky+=np.exp(-6*d[...,None])*[110,78,10]
sky+=np.exp(-24*d[...,None])*[110,110,130]
sky[d<.029]=[255,255,234]
save('sky',sky)
f=np.full((H,W),-2.,dtype='f')
def puff(X,Y,r,h):
 l=max(0,int((X-r)*H));u=min(W,int((X+r)*H)+1);t=max(0,int((Y-r*h)*H));b=min(H,int((Y+r*h)*H)+1)
 if l>=u or t>=b:return
 a=(x[t:b,l:u]-X)/r;c=(y[t:b,l:u]-Y)/(r*h);s=1-a*a-c*c
 light=(.64*a*np.sign(1.235-X)-.65*c-.4*np.sqrt(s.clip(0)))+.18*rng.normal()
 patch=f[t:b,l:u];patch[:]=np.where(s>=0,light,patch)
for X,Y,R in [(.33,.225,.145),(.51,.33,.12),(.18,.358,.158),(.74,.398,.08),(.91,.464,.05),(1.70,.292,.128),(1.53,.409,.083),(1.41,.468,.036),(.03,.09,.044),(.81,.247,.021)]:
 for j in range(28):
  a=X+rng.normal()*.57*R;b=Y+abs(a-X)*.55+rng.normal()*.29*R;r=R*rng.uniform(.18,.69)
  puff(a,b,r,.94)
  for i in range(7):puff(a+r*rng.uniform(-1,1),b+r*rng.uniform(-.6,.6),r*rng.uniform(.16,.47),.93)
 for j in range(18):puff(X+rng.normal()*R,Y+R*1.27+rng.random()*.032,rng.uniform(.018,.115),.115)
def disp():return sum(noise(s)*s**.76*.52 for s in [50,22,12,5,2])
f=map_coordinates(f,[y*H+disp()*.68,x*H+disp()],order=1,mode='reflect')
mask=(f>-1.4).astype('f');f=np.maximum(f,-.99)
f=.48*f+.32*gaussian_filter(f,6)+.2*gaussian_filter(f,22)+.06*noise(10)
shade=grad([(0,[64,101,157]),(.28,[142,138,178]),(.48,[206,150,146])])
cl=tint(shade,np.array([255,201,162]),(f+.44)*1.3)
cl=tint(cl,np.array([255,252,217]),(f-.12)*2.1)
cl+=np.exp(-4*d[...,None])*[89,50,11]
save('cloud',np.dstack((cl,gaussian_filter(mask,.8)*250)))
