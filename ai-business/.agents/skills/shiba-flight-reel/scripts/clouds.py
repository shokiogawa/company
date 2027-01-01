import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
def noise(h,w,rng):
    o=0
    for k,a in((6,1),(12,.5),(24,.28),(48,.16),(96,.08)):
        n=rng.normal(size=(k+2,int(k*w/h)+2));z=zoom(n,(h/(k+1),w/(int(k*w/h)+1)),order=3)[:h,:w];o=o+a*z
    return o/2
for v in range(7):
    rng=np.random.default_rng(10+v);H,W=512,640;tall=v>=5
    y,x=np.mgrid[0:H,0:W].astype(float);n1,n2=noise(H,W,rng),noise(H,W,rng);x2,y2=x+n1*20,y+n2*20
    hgt=np.full((H,W),-1e3)
    for i in range(70 if tall else 46):
        u=rng.uniform(-1,1);top=(1-abs(u)**1.6)
        cx=W/2+u*W*(.3 if tall else .37);r=rng.uniform(26,64)*(1.1-.5*abs(u));cy=H*.78-rng.uniform(0,1)*top*H*(.58 if tall else .38)
        d=r*r-(x2-cx)**2-((y2-cy)*1.05)**2;hgt=np.maximum(hgt,np.where(d>0,np.sqrt(np.maximum(d,0))+rng.uniform(0,25),-1e3))
    a=(hgt>-500).astype(float);hh=np.where(a>0,hgt,0);hh=G(hh,2.5)
    gy,gx=np.gradient(hh);nz=1/np.sqrt(gx**2+gy**2+1);l=(-gx*.45*-1*-1-gy*.0)*nz*0+((gx*-.5)+(gy*.75*1))*nz*1.0+nz*.35
    l=(l-np.percentile(l[a>0],5))/(np.percentile(l[a>0],95)-np.percentile(l[a>0],5));l=np.clip(G(l,1.5)+n1*.12,0,1)
    l=l*.72+np.clip((H*.8-y)/(H*.55),0,1)*.38
    s=lambda e0,e1,t:np.clip((t-e0)/(e1-e0),0,1)**2*(3-2*np.clip((t-e0)/(e1-e0),0,1))
    c0,c1,c2=np.array([128,150,196.]),np.array([196,212,238.]),np.array([255,253,246.])
    t1,t2=s(.2,.42,l)[...,None],s(.5,.72,l)[...,None];c=c0*(1-t1)+c1*t1;c=c*(1-t2)+c2*t2
    al=G(a,2.2)*np.clip((H*.9-y+n2*25)/(H*.2),0,1)*np.clip(np.minimum(x,W-x)/30,0,1)*np.clip(y/20,0,1)
    Image.fromarray(np.dstack([c,al*255]).clip(0,255).astype('uint8')).save(f'c{v}.png')
