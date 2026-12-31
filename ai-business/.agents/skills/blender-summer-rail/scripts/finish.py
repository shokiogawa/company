"""Composite a moving sky behind transparent Cycles frames and encode the film."""
from PIL import Image, ImageDraw,ImageFilter
from pathlib import Path
import subprocess,sys,math,numpy as np
from math import sin,cos
W,H=1280,720
sky=Image.open('sky.png').resize((W,H),Image.Resampling.LANCZOS)
cloud=Image.open('cloud.png').resize((W+32,H),Image.Resampling.LANCZOS)
Y,X=np.mgrid[:H,:W].astype('f')
R=np.hypot(X-889,Y-296)
glow=np.exp(-R/119)[...,None]*np.array([103,48,11],dtype='f')
veil=1-.18*((X-W/2)**2/640**2+(Y-H/2)**2/360**2)
veil=np.minimum(1,veil+.147)[...,None]
glow+=np.exp(-((Y-405)/60)**2)[...,None]*np.array([12,5,3],dtype='f')
def draw(n):
 t=(n-1)/24;im=sky.copy()
 left=round(-30+t*2.45);im.paste(cloud,(left,0),cloud)
 birds=Image.new('RGBA',(W*2,600));p=ImageDraw.Draw(birds)
 for j,(dx,dy,size) in enumerate([(0,0,1),(-48,13,.72),(-86,-4,.81),(-67,33,.56),(-123,20,.55)]):
  x=2*(426+54*t+dx+5*sin(j+t));y=2*(186-6*t+dy+9*sin(t*1.3+j*.4))
  h=13*size*(.52+.88*sin(19*t+2*j)*max(0,sin(t*2.4+j)))
  for s in (-1,1):
   l=17*s*size
   p.polygon([(x,y+3),(x+.43*l,y-h*.73),(x+l,y-h),(x+l*.42,y-h*.4+1),(x,y+5)],fill=(55,44,63,210))
 birds=birds.resize((W,300),Image.Resampling.LANCZOS);im.paste(birds,(0,0),birds)
 fg=Image.open('frames/%04d.png'%n).convert('RGBA');im.paste(fg,(0,0),fg)
 # diffuse glints and sun haze
 a=np.array(im,dtype='f');high=np.uint8(np.maximum(a-182,0))
 blur=np.asarray(Image.fromarray(high).filter(ImageFilter.GaussianBlur(5)))
 a=(a+glow+.25*blur)*veil
 return Image.fromarray(np.uint8(np.clip(a,0,255))).filter(ImageFilter.GaussianBlur(.53))
if '--preview' in sys.argv:
 draw(121).save('Evening.png');quit()
cmd='ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - -i fields.wav -c:v libx264 -threads 4 -crf 16 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart Evening.mp4'
proc=subprocess.Popen(cmd.split(),stdin=subprocess.PIPE)
for n in range(1,241):
 frame=draw(n)
 if n==121:frame.save('Evening.png')
 proc.stdin.write(frame.tobytes())
proc.stdin.close();sys.exit(proc.wait())
