import bpy,os,math,random,numpy as np
from math import sin,cos,pi
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.render.engine='CYCLES';S.cycles.samples=int(os.getenv('SPP','3'));S.cycles.use_denoising=False
S.cycles.max_bounces=0;S.render.film_transparent=True
S.view_settings.view_transform='Standard';S.render.resolution_x=1280;S.render.resolution_y=720;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.image_settings.compression=8
S.render.fps=24;S.frame_end=240
bpy.ops.object.camera_add(location=(0,0,2.55),rotation=(pi/2+.048,0,0))
S.camera=bpy.context.object;S.camera.data.lens=31;S.camera.data.clip_end=2000
random.seed(31);U=random.uniform;pick=random.choice
mat=bpy.data.materials.new('Sunset gouache');mat.use_nodes=True
n=mat.node_tree.nodes;link=mat.node_tree.links.new
attr=n.new('ShaderNodeAttribute');attr.attribute_name='paint'
em=n.new('ShaderNodeEmission');link(attr.outputs[0],em.inputs[0]);link(em.outputs[0],n['Material Output'].inputs[0])
V=[];F=[];C=[]
def col(c):return np.array(list(bytes.fromhex(c)),float) if isinstance(c,str) else np.asarray(c)
def face(v,c):
 i=len(V);V.extend(v);F.append(tuple(range(i,i+len(v))));C.extend([col(c)]*len(v))
def mesh(name):
 m=bpy.data.meshes.new(name);m.from_pydata(V,[],F);m.update()
 a=m.color_attributes.new(name='paint',type='FLOAT_COLOR',domain='POINT')
 rgb=np.clip(np.asarray(C)/255,0,1)
 lin=np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
 a.data.foreach_set('color',np.c_[lin,np.ones(len(C))].astype('f').ravel())
 ob=bpy.data.objects.new(name,m);S.collection.objects.link(ob);m.materials.append(mat);V.clear();C.clear();F.clear();return ob
def box(x,y,z,w,d,h,c,top=None,side=None):
 a=x-w/2;b=x+w/2;l=y-d/2;r=y+d/2;t=z+h
 face([(a,l,z),(b,l,z),(b,l,t),(a,l,t)],c)
 face([(a,l,t),(b,l,t),(b,r,t),(a,r,t)],top or c if isinstance(c,str) else c)
 for i in (a,b):face([(i,l,z),(i,l,t),(i,r,t),(i,r,z)],side or c if isinstance(c,str) else c)
def stick(a,b,r,c):
 a=Vector(a);b=Vector(b);v=(b-a).cross(Vector((0,1,0))).normalized()*r
 face([a-v,b-v,b+v,a+v],c)
def oval(x,y,z,rx,rz,c,num=9,rough=.12):
 pts=[]
 for j in range(num):
  t=j*pi*2/num;q=1+U(-rough,rough);pts.append((x+rx*cos(t)*q,y,z+rz*sin(t)*q))
 face(pts,c)
for j,(y,c) in enumerate([(660,'e69a87'),(460,'b47e87'),(310,'836682'),(230,'555778')]):
 for k in range(780):
  u=(k-390)/650
  def peak(a):
   return y*(.015+(.082-j*.019)*(1-.42*cos((a-.23)*9))+.016*sin(a*28+j*2)+.009*cos(a*73+j)+.003*sin(a*243)+U(-.002,.002))
  if k==0:z=peak(u)
  t=peak(u+1/650);x=y*u
  face([(x,y,-6),(x,y,z),(x+y/650,y,t),(x+y/650,y,-6)],col(c)+max(0,1-abs(u-.23)*3)*np.array([45,29,9]));z=t
def tree(x,y,z,r,far=False):
 stem='493b46';stick((x,y,z),(x,y,z+r*1.8),r*.09,stem)
 for i in range(17):
  dx=U(-.84,.84);dz=U(-.65,.72)*(1-abs(dx)*.65)
  R=r*U(.32,.57);H=z+r*(1.55+dz)
  a=col('514e52' if far else '233e3c')+np.array([48,34,0])*(dz+.45)+np.array([43,20,6])*dx
  oval(x+dx*r,y-i*.012,H,R,R*U(.8,1.27),a,15,.22)
  for b in range(5):
   oval(x+(dx+.09)*r+U(-.72,.72)*R,y-i*.012-.004,H+R*U(.32,.93),R*.26,R*.19,a+[47,37,4],8,.32)
for i in range(210):tree(U(-100,100),U(105,155),0,U(1,4.7),True)
for i in range(32):
 x=U(-65,65);y=U(74,102);w=U(5,10);z=U(2.5,4.9)
 box(x,y,0,w,5,z,pick(['d49874','a47b70','e0b484','ad8581']),side='955661')
 face([(x-w*.64,y-3,z),(x+w*.64,y-3,z),(x+w*.41,y,z+2),(x-w*.41,y,z+2)],pick(['4a4555','6c5056','55536a']))
 stick((x-w*.64,y-3,z),(x+w*.64,y-3,z),.12,'352f43')
 for dx in [-.32,-.05,.23]:box(x+w*dx,y-2.55,z-1.5,1,.1,1,'534558')
for x in [-31,-29,-23,-19,25,27,34,38,40,-42,7,10,-6]:tree(x,65,0,U(2,5) if abs(x)>14 else 2)
box(0,54,0,100,3,1.55,'314438','9b8851')
for k in range(12):
 z=k*.12;y=49+z*2.4
 face([(-42,y,z),(42,y,z),(42,y+.32,z+.15),(-42,y+.32,z+.15)],col('414e34')+np.array([4,3,0])*k)
 for p in range(140):
  x=U(-35,35);oval(x,y-.02,z,U(.15,1),U(.08,.21),col('344332')+[k*4+U(-10,11),k*3,0],8,.3)
box(0,53,1.55,100,1,.13,'413644','f2c976')
for x in range(-40,45,19):
 box(x,55,1.6,.125,.13,6.6,'554758')
 stick((x,55,7.4),(x+.77,55,8.12),.045,'514453')
 for h in [6.96,8.1]:
  for i in range(18):
   def wire(u):return (x+19*u,54,h-(.0 if h<7 else .39)*4*u*(1-u))
   stick(wire(i/18),wire((i+1)/18),.025,'776069')
# The lane and its drainage ditch
def lane(y):return -2.35-.048*y+1.19*sin((y-7)*.153)
for k in range(106):
 y=2+k*.45;t=y+.45;a=lane(y);b=lane(t)
 for l,r,c,z in [(-38,38,'728137',-.02),(-1.58,2,'384730',.015),(-1.15,1.15,'c99862',.031),(-.66,.65,'b58b52',.034),(-.21,.21,'777438',.035),(1.31,1.83,'ecb768',.04)]:
  face([(a+l,y,z),(a+r,y,z),(b+r,t,z),(b+l,t,z)],col(c)*U(.97,1.03))
 for j in range(23):
  x=U(-1.1,1.1);m=U(0,.44);xx=a+x+(b-a)*m/.45;w=U(.012,.064)
  face([(xx,y+m,.043),(xx+w,y+m,.043),(xx+w*.6,y+m+w,.043)],pick(['926e49','ffda92','a68147']))
for i,y in enumerate([10.6,19,29,39,48]):
 x=lane(y)-1.35;h=6.45
 box(x,y,0,.155,.17,h,'393444','fbae60','854e3d');box(x+.075,y-.092,0,.014,.016,h,'e68c46')
 for z,w in [(6.14,1.74),(5.52,.96),(4.56,.88)]:
  box(x,y,z,w,.1,.088,'302d3c')
  for dx in [-.39,.39]:box(x+w*dx,y,z+.08,.075,.075,.13,'534756','fff6b1')
 box(x+.18,y-.06,4.94,.27,.25,.46,'473b47','e6a066','a06241')
 if i==0:px=-2.93;py=2.6
 if i>=0:
  for dx,z in [(-.68,6.35),(.68,6.35),(.37,5.73),(-.37,5.73),(.34,4.77),(-.34,4.77),(0,4.56)]:
   def line(u):return (px*(1-u)+x*u+dx,py*(1-u)+y*u,z-(.42+.042*dx+.06*sin(z*8))*4*u*(1-u))
   for j in range(32):stick(line(j/32),line((j+1)/32),.016,'332c3e')
 px=x;py=y
mesh('Evening valley')
# Local train, two coaches
for car in [-1,1]:
 x=car*7.56
 box(x,54,1.96,14.82,2.66,2.91,'ffebbd','f8c683','c94128')
 box(x,54,4.84,14.92,2.68,.24,'69505a','ffdd95','635367')
 box(x,54,1.87,14.86,2.71,.87,'cb3521','ea6830','ad2925')
 box(x,54,2.86,14.86,2.71,.095,'e94626')
 box(x,54,1.72,13.7,2.18,.28,'302839')
 for off in [-5.9,5.9]:
  box(x+off,54,1.68,2.3,2.49,.4,'302437')
  box(x+off,54,2.15,1.32,2.74,2.56,'ea4925')
  for j in [-.31,.31]:box(x+off+j,52.6,3.25,.45,.05,1.12,'413449')
 for off in [-4.42,-2.95,-1.48,0,1.48,2.95,4.42]:
  a=x+off
  box(a,52.63,3.15,1.34,.06,1.26,'322c3b')
  box(a,52.58,3.26,1.19,.025,1.02,pick(['504355','835456','734357','474451']))
  box(a,52.56,4.08,1.19,.01,.17,'ffe998')
  box(a,52.54,3.22,.045,.01,1.08,'3b303d')
  if U(0,1)<.7:oval(a+.27,52.5,3.48,.143,.211,'30283a')
 for off in [-4,0,4]:box(x+off,54,5.04,2.37,1.61,.27,'837078','ffda95')
 box(x+car*7.07,52.61,3.21,.54,.08,1.15,'433249')
 box(x+car*7.34,54,3.2,.24,2.72,1.13,'3a3044')
 box(x+car*7.43,52.8,2.46,.09,.34,.19,'fff5af')
train=mesh('Two car local')
for f,x in [(1,49),(241,-49)]:
 train.location.x=x;train.keyframe_insert(data_path='location',frame=f)
for curve in train.animation_data.action.fcurves:
 for key in curve.keyframe_points:key.interpolation='LINEAR'
# Rice clumps grow in furrows. Root vertices stay fixed.
for row in range(125):
 y=3.6+row*.334
 for k in range(-int(2*y),int(2*y)+1):
  x=k*.325+.04*y+U(-.06,.06);yy=y+U(-.11,.11);dist=x-lane(y)
  if -1.27<dist<1.95:continue
  if y>16 and k%2:continue
  height=U(.57,.86)
  light=.56+.23*sin(x*.75+y*.62)+.12*cos(y*2-x*.44)+.14*sin(y*3+x*1.7)+.23*x/y
  if y<7:light-=.32
  light=max(.04,min(1,light+U(-.14,.14)))
  color=np.array([58,86,27])+light*np.array([121,84,-5])+np.array([17,8,7])*sin(x*.43)
  for j in range(9 if y<13 else 4):
   dx=U(-.32,.29);h=height*U(.61,1.09);w=U(.014,.039) if y<13 else U(.054,.14)
   base=x+U(-.055,.055);q=base+dx*.35;tip=base+dx
   bottom=(base,yy,0);a=(q-w,yy,.66*h);b=(q+w,yy,.66*h);c=(tip,yy,h)
   face([bottom,a,b],color*.54)
   face([a,b,c],color*U(.8,1.22))
   if j==1 and y<19:
    stick(c,(tip-.062,yy,h+.075),.008,col('ecc543')*(.45+.66*light))
    stick((tip-.062,yy,h+.075),(tip-.135,yy,h+.042),.014,col('ffda61')*(.46+.61*light))
for j in range(1600):
 y=U(4.7,24);x=lane(y)+pick([-1.18,1.18,1.94])+U(-.11,.11);h=U(.1,.58);d=U(-.14,.14)
 stick((x,y,0),(x+d,y,h),.013,pick(['658239','697833','39442c','a2962a']))
 if j%7==0:oval(x+d,y-.01,h,.026,.028,pick(['fff6c0','ffe87b','ffbc71']))
rice=mesh('Wind in the rice')
base=np.empty(len(rice.data.vertices)*3,dtype='f');rice.data.vertices.foreach_get('co',base);base=base.reshape(-1,3)
co=base.copy();x,y,z=base.T
def dance(f):
 t=(f-1)/24
 co[:,0]=x+z*z*(.085*np.sin(1.4*x+.84*y+3*t)+.068*np.sin(.81*x-.4*y+1.85*t)+.023*np.sin(3*x+y+5*t)-.07)
 rice.data.vertices.foreach_set('co',co.ravel());rice.data.update()
S.render.use_persistent_data=True
S.cycles.use_light_tree=False
for f in range(int(os.getenv('FIRST','1')),int(os.getenv('LAST','240'))+1):
 path=root/'frames'/('%04d.png'%f)
 if path.exists():continue
 S.frame_set(f);dance(f);S.render.filepath=str(path)
 bpy.ops.render.render(write_still=True)
