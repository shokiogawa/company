import * as T from 'three';
const Q=new URLSearchParams(location.search),W=+Q.get('w')||1080,H=W*16/9,SUB=+Q.get('sub')||4,DUR=12,SP=65,LZ=SP*DUR;
const r=new T.WebGLRenderer({preserveDrawingBuffer:true});r.setSize(W,H);r.autoClear=false;document.getElementById('c').append(r.domElement);
const s=new T.Scene(),cam=new T.PerspectiveCamera(60,W/H,.3,2600);
let sd=7;const R=(a=0,b=1)=>{sd=(sd*16807)%2147483647;return a+(b-a)*(sd/2147483647)};
const cl=x=>Math.max(0,Math.min(1,x)),sm=(a,b,t)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
// periodic catmull-rom over keyframes
const key=(K,t)=>{t=((t%DUR)+DUR)%DUR;const n=K.length;let i=n-1;for(let j=0;j<n;j++)if(t>=K[j][0])i=j;
  const g=j=>{const q=Math.floor(j/n),k=K[((j%n)+n)%n];return[k[0]+q*DUR,...k.slice(1)]};const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),h=c[0]-b[0],u=(t-b[0])/h;
  return b.slice(1).map((v,m)=>{m++;let m0=(c[m]-a[m])/(c[0]-a[0])*h,m1=(d[m]-b[m])/(d[0]-b[0])*h;if((c[m]-b[m])*(b[m]-a[m])<=0)m0=0;if((d[m]-c[m])*(c[m]-b[m])<=0)m1=0;
    const u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*b[m]+(u3-2*u2+u)*m0+(-2*u3+3*u2)*c[m]+(u3-u2)*m1})};
const YK=[[0,128],[.9,108],[2.2,28],[2.85,6.2],[3.5,4.4],[5.6,4.4],[7.5,4.3],[8.4,13],[9.7,56],[11.1,110]];
const pos=t=>{const k=((t%DUR)+DUR)%DUR,e=1-sm(1.7,2.6,k)*(1-sm(6,7,k));return new T.Vector3((6*Math.sin(k*Math.PI/3)+2*Math.sin(k*Math.PI*5/6))*e,key(YK,t)[0],-SP*k)};
// environment: top, horizon, sun, ground tint, light
const col=h=>{const c=new T.Color(h);return[c.r,c.g,c.b]};
const E=(t,top,hor,sun,tint,cloud,night)=>[t,...col(top),...col(hor),...col(sun),...col(tint),...col(cloud),night];
const EK=[E(0,0x2c449f,0xf4a9ba,0xffd2b4,0xc3c6f0,0xdccbee,.1),E(2.3,0x16235f,0x6a69b6,0xe6ebff,0x7f8ccf,0x8f93d0,.85),E(5.4,0x0d1850,0x4653a4,0xe6ebff,0x6f7ec6,0x6d79bb,1),E(7.9,0x182b74,0x6f7ac6,0xe6ebff,0x8b98d8,0x8b93d0,.9),E(9.4,0x3f6fd0,0xffb48a,0xffe0a0,0xffd9c4,0xffd2bc,.1),E(10.9,0x4f93e6,0xffd9a8,0xfff0c8,0xfff0e2,0xfff0e0,0)];
const U={uTop:{value:new T.Color()},uHor:{value:new T.Color()},uSun:{value:new T.Color()},uTint:{value:new T.Color()},uSD:{value:new T.Vector3(.22,.3,-1).normalize()},uN:{value:0},uT:{value:0},uC:{value:new T.Vector3()}};
const NO=`float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return vn(p)*.5+vn(p*2.1+7.)*.27+vn(p*4.3+3.)*.15+vn(p*8.7)*.08;}
uniform vec3 uTop,uHor,uSun,uTint,uSD,uC;uniform float uN,uT;
vec3 sky(vec3 d){float y=max(d.y,0.);vec3 c=mix(uHor,uTop,pow(smoothstep(0.,.75,y),.62));float g=max(dot(d,uSD),0.);
 float a=atan(d.x-uSD.x,d.y-uSD.y);float ray=.6+.4*sin(a*14.+sin(a*5.)*2.);
 c+=uSun*((pow(g,6.)*.16*ray+pow(g,40.)*.35)*(1.-uN*.78)+smoothstep(.9985,.9991,g)*.95);return c;}`;
const sm3=(vs,fs,o={})=>new T.ShaderMaterial({uniforms:U,vertexShader:vs,fragmentShader:NO+fs,...o});
const VS='varying vec3 P;void main(){vec4 w=modelMatrix*vec4(position,1.);P=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';
const dome=new T.Mesh(new T.SphereGeometry(2200,32,24),sm3(VS,`varying vec3 P;void main(){vec3 d=normalize(P-uC);vec3 c=sky(d);
 vec2 q=d.xz/(d.y+.25);float ci=smoothstep(.5,.85,fb(q*vec2(1.2,4.)+3.))*smoothstep(.1,.5,d.y);c=mix(c,uHor+.15,ci*.45*(1.-uN*.7));
 vec2 g=floor(d.xy*260.);float st=step(.9965,h2(g))*uN*step(.05,d.y);c+=st*.9;gl_FragColor=vec4(c,1.);}`,{side:T.BackSide,depthWrite:false}));dome.renderOrder=-10;s.add(dome);
const Z0=-182,Z1=-366;
const ground=new T.Mesh(new T.PlaneGeometry(3600,3600),sm3(VS,`varying vec3 P;void main(){vec3 V=P-uC;float D=length(V);vec3 d=V/D;
 float dr=fb(P.xz*vec2(.06,.11)),f2=fb(P.xz*.45);vec3 c=mix(vec3(.60,.69,.93),vec3(.97,.985,1.),smoothstep(.3,.62,dr*.65+f2*.35))*uTint;
 float town=smoothstep(${Z0+14}.,${Z0-10}.,P.z)*smoothstep(${Z1-26}.,${Z1+2}.,P.z);float lamp=.55+.45*cos((P.z+182.)*6.2832/13.);
 vec3 warm=vec3(1.,.56,.22);c+=warm*town*exp(-abs(abs(P.x)-7.2)*.33)*(.2+.42*lamp);
 float rv=smoothstep(5.1,4.9,abs(P.x))*smoothstep(${Z0+40}.,${Z0+20}.,P.z)*smoothstep(${Z1-10}.,${Z1+4}.,P.z);
 if(rv>0.){float n=fb(P.xz*vec2(.5,.22)+vec2(0.,uT*1.4)),n2=fb(P.xz*vec2(1.4,.5)-uT);vec3 N=normalize(vec3((n-.5)*.6,1.,(n-.5)*.4));vec3 rr=reflect(d,N);rr.y=abs(rr.y);
  vec3 w=mix(vec3(.03,.08,.17),sky(rr),.45);w+=warm*town*smoothstep(.42,.66,n2)*(.3+.75*smoothstep(1.,4.8,abs(P.x)))*(.5+.5*lamp);w+=smoothstep(.72,.8,n)*.25;c=mix(c,w,rv);}
 c=mix(c,uHor,1.-exp(-D*.0019));gl_FragColor=vec4(c,1.);}`));ground.rotation.x=-Math.PI/2;s.add(ground);
// lights
const hemi=new T.HemisphereLight(0xffffff,0x88aa66,1.7),sun=new T.DirectionalLight(0xffffff,2.4);sun.position.set(-30,60,35);s.add(hemi,sun,sun.target);s.fog=new T.FogExp2(0xffffff,.0021);
const gd=new T.DataTexture(new Uint8Array([105,105,105,255,190,190,190,255,255,255,255,255]),3,1);gd.minFilter=gd.magFilter=T.NearestFilter;gd.needsUpdate=true;
const tm=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:gd,...o});
const inst=(g,m,list)=>{const q=new T.InstancedMesh(g,m,list.length),o=new T.Object3D();list.forEach((a,i)=>{o.position.set(a[0],a[1],a[2]);o.rotation.set(a[6]||0,a[3]||0,a[7]||0);const k=a[4]||1;o.scale.set(k,k*(a[5]||1),k);o.updateMatrix();q.setMatrixAt(i,o.matrix)});q.frustumCulled=false;s.add(q);return q};
const bx=(w,h,d,x,y,z,c,p=s)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),tm(c));m.position.set(x,y,z);p.add(m);return m};

const B={};const bb=(k,x,y,z,w,h,d,rx=0,ry=0,rz=0)=>(B[k]??=[]).push([x,y,z,w,h,d,rx,ry,rz]);
const flush=(k,m,g=new T.BoxGeometry(1,1,1))=>{const L=B[k]||[],q=new T.InstancedMesh(g,m,L.length),o=new T.Object3D();L.forEach((a,i)=>{o.position.set(a[0],a[1],a[2]);o.rotation.set(a[6],a[7],a[8]);o.scale.set(a[3],a[4],a[5]);o.updateMatrix();q.setMatrixAt(i,o.matrix)});q.frustumCulled=false;s.add(q);return q};
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t};
const glowT=cv(128,128,x=>{const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.45)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128)});
const winT=cv(256,128,x=>{const g=x.createLinearGradient(0,0,0,128);g.addColorStop(0,'#ffe9a8');g.addColorStop(.6,'#ffc765');g.addColorStop(1,'#ff9f3e');x.fillStyle=g;x.fillRect(0,0,256,128);x.fillStyle='#5a351d';for(let i=0;i<=4;i++)x.fillRect(i*63-2,0,i%2?4:9,128);for(const y of[0,40,82,122])x.fillRect(0,y,256,y==0||y==122?6:3);x.globalAlpha=.25;x.fillStyle='#7a3c14';x.fillRect(66,40,58,88)});
// snow hills, cedars and far peaks
const C1=[],C2=[];const cedar=(x,y,z,k)=>{for(let j=0;j<3;j++){C1.push([x,y+k*(.7+j*.72),z,R(0,6),k*(.62-j*.15),1.5]);C2.push([x,y+k*(.84+j*.72),z,R(0,6),k*(.52-j*.13),1.15])}};
for(const q of[-1,1])for(let i=0;i<11;i++){const g=new T.SphereGeometry(1,48,28),p=g.attributes.position;for(let j=0;j<p.count;j++){const k=1+.09*Math.sin(p.getX(j)*5+i)+.08*Math.sin(p.getZ(j)*6+i*2)+.03*Math.sin(p.getX(j)*13+p.getY(j)*9);p.setXYZ(j,p.getX(j)*k,p.getY(j)*k,p.getZ(j)*k)}g.computeVertexNormals();
 const m=new T.Mesh(g,tm(0xdfe8fb));m.scale.set(R(60,105),R(34,70),R(55,85));m.position.set(q*R(118,175),-5,-60-i*55);s.add(m);for(let j=0;j<90;j++){const u=Math.floor(R()*p.count),y=p.getY(u);if(y>.08)cedar(m.position.x+p.getX(u)*m.scale.x,m.position.y+y*m.scale.y,m.position.z+p.getZ(u)*m.scale.z,R(3.5,6))}}
for(let i=0;i<150;i++){const z=R(-610,-60),town=z<-165&&z>-380;cedar((R()<.5?-1:1)*(town?R(34,62):R(17,60)),0,z,R(2.6,5))}
inst(new T.ConeGeometry(1,1,9),tm(0x2c5a60),C1);inst(new T.ConeGeometry(1,1,9),tm(0xf3f7ff),C2);
const peaks=new T.Group();s.add(peaks);for(const[x,z,w,h]of[[-520,-1500,620,470],[420,-1650,760,560],[30,-1850,560,430],[-1050,-1500,560,390],[1080,-1500,600,420]]){const g=new T.ConeGeometry(w,h,90,40,true),p=g.attributes.position;for(let j=0;j<p.count;j++){const a=Math.atan2(p.getZ(j),p.getX(j)),u=.5-p.getY(j)/h,k=1+.13*Math.sin(a*7+x)*u+.07*Math.sin(a*17+u*9)+.04*Math.sin(a*37+u*23);p.setX(j,p.getX(j)*k);p.setZ(j,p.getZ(j)*k);p.setY(j,p.getY(j)+h*.03*Math.sin(a*11+u*14)*u)}g.computeVertexNormals();
 const m=new T.Mesh(g,new T.ShaderMaterial({uniforms:U,vertexShader:'varying vec3 N,L;void main(){N=normal;L=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:NO+`varying vec3 N,L;void main(){vec3 n=normalize(N);float l=smoothstep(-.1,.25,dot(n,normalize(vec3(.75,.35,.35)))+.25*(fb(L.xy*.03)-.5));vec3 c=mix(vec3(.42,.50,.80),vec3(1.,.97,.95),l)*mix(uTint,uSun,.35*l);c=mix(c,uHor,.34+.4*smoothstep(0.,-180.,L.y));gl_FragColor=vec4(c,1.);}`}));m.position.set(x,h/2-60,z);peaks.add(m)}
// onsen street: river, inns, lamps, bridges
const LT=[],GL=[];const lantern=(x,y,z,k,c)=>{LT.push([x,y,z,0,k,1.25,0,0,c]);GL.push([x,y,z,k*6.5,c])};
for(const q of[-1,1]){bb('stone',q*5.25,.35,(Z0+Z1)/2+10,.7,1.3,Z0-Z1+46);bb('snow',q*5.25,1.1,(Z0+Z1)/2+10,.95,.28,Z0-Z1+46);
 let z=Z0-2;while(z>Z1+10){const w=R(10,15),fl=2+Math.floor(R(0,2.6)),dp=9,x0=q*R(10.2,11.2),cx=x0+q*dp/2,cz=z-w/2;
  const wd=['wood','wood2','wood3'][Math.floor(R(0,2.99))];bb(wd,cx,fl*2,cz,dp,fl*4,w-.7);
  for(let f=0;f<fl;f++){const y=f*4;for(let u=0;u<2;u++)bb(R()<.86?'win':'winD',x0-q*.06,y+2.05,cz+(u-.5)*(w-1)*.5,(w-1)*.46,2.15,1,0,-q*Math.PI/2);
   bb('dark',x0-q*.55,y+.55,cz,1.1,.16,w-.5);bb('dark',x0-q*1.05,y+1.15,cz,.1,.12,w-.5);for(let v=0;v<7;v++)bb('dark',x0-q*1.05,y+.85,cz+(v/6-.5)*(w-.8),.1,.6,.1);
   bb('dark',x0-q*.8,y+3.72,cz,2,.18,w+.1,0,0,q*.16);bb('snow',x0-q*.85,y+3.98,cz,2.05,.36,w+.1,0,0,q*.16);
   if(f==0)for(const v of[-.3,0,.3])lantern(x0-q*1.5,y+3.05,cz+v*w,.34,v?0xffa640:0xff6a3a)}
  bb('roof',cx,fl*4+1.35,cz,dp*.8,2.9,w*.78);bb('roofS',cx,fl*4+1.95,cz,dp*.82,2.9,w*.8);z-=w+R(.2,1.1)}
 for(let z=Z0-6.5;z>Z1;z-=13){bb('dark',q*6.1,2.3,z,.16,3.4,.16);bb('dark',q*6.1,4.9,z,.6,.12,.6);bb('snow',q*6.1,5.03,z,.62,.16,.62);LT.push([q*6.1,4.45,z,0,.34,1.1,0,0,0xffe2a0]);GL.push([q*6.1,4.4,z,4.2,0xffb860])}}
for(const z of[-206,-245,-284,-323]){for(let i=-6;i<=6;i++){const u=i/6,y=9.3-u*u*2.6;bb('red',u*6.6,y,z,1.3,.45,3.6,0,0,-u*.72);bb('snow',u*6.6,y+.34,z,1.3,.28,3.3,0,0,-u*.72);for(const e of[-1.7,1.7]){bb('red',u*6.6,y+1.25,z+e,1.3,.2,.2,0,0,-u*.72);bb('snow',u*6.6,y+1.42,z+e,1.3,.16,.26,0,0,-u*.72);if(i%2==0)bb('red',u*6.6,y+.8,z+e,.2,1.1,.2)}}for(const q of[-1,1])bb('stone',q*6.9,3,z,1.4,7,4)}
for(const z of[-225,-264,-303,-342])for(let i=-5;i<=5;i++)lantern(i*1.75,10.4-1.5*(1-(i/5)**2),z,.42,i%2?0xff7a42:0xffc24e);
// end gate, loaded with snow
const GZ=-65*5.55;for(const q of[-1,1]){bb('wood2',q*6,4.6,GZ,.9,9.4,.9);bb('snow',q*6,1.2,GZ,1.5,.7,1.5)}bb('wood2',0,8.9,GZ,15,.7,.8);bb('dark',0,10.3,GZ,17,.35,4.2);bb('snow',0,11,GZ,17.4,1.2,4.6);bb('sign',0,8.1,GZ+.1,4.4,1.3,.3);for(const q of[-4,4])lantern(q,7.6,GZ,.55,0xff6a3a);
// kamakura huts in the snowfield
const dome1=new T.SphereGeometry(1,24,14,0,6.2832,0,1.58),KM=[],KD=[];for(let i=0;i<34;i++){const q=i%2?1:-1,x=q*R(12.5,34),z=-388-i*5.1+R(-2,2),k=R(2,3);KM.push([x,-.1,z,0,k,.92]);const a=Math.atan2(-x*.8,7);KD.push([x+Math.sin(a)*k*.93,k*.34,z+Math.cos(a)*k*.93,a,k*.42,1.25]);GL.push([x+Math.sin(a)*k*1.2,k*.45,z+Math.cos(a)*k*1.2,k*3,0xffa040])}
inst(dome1,tm(0xf1f6ff),KM);inst(new T.CircleGeometry(.8,18),new T.MeshBasicMaterial({color:0xffc062}),KD);
flush('wood',tm(0x7a4a2c));flush('wood2',tm(0x5f3a26));flush('wood3',tm(0x8c5a34));flush('dark',tm(0x3c271e));flush('stone',tm(0x8a8fa0));flush('red',tm(0xd8402a));flush('snow',tm(0xf4f8ff));flush('sign',tm(0xf0d9a4));
const rg=new T.CylinderGeometry(.02,1,1,4,1);rg.rotateY(Math.PI/4);flush('roof',tm(0x3a3540),rg);flush('roofS',tm(0xf4f8ff),rg);
const wg=new T.PlaneGeometry(1,1);flush('win',new T.MeshBasicMaterial({map:winT,color:0xffffff,side:2}),wg);flush('winD',new T.MeshBasicMaterial({map:winT,color:0x6a4a3a,side:2}),wg);
{const q=inst(new T.SphereGeometry(1,14,10),new T.MeshBasicMaterial({color:0xffffff}),LT);LT.forEach((a,i)=>q.setColorAt(i,new T.Color(a[8])))}
const glows=GL.map(([x,y,z,k,c])=>{const q=new T.Sprite(new T.SpriteMaterial({map:glowT,color:c,transparent:true,opacity:.42,blending:T.AdditiveBlending,depthWrite:false,fog:false}));q.position.set(x,y,z);q.scale.setScalar(k);s.add(q);return q});
const steam=[...Array(46)].map((_,i)=>{const q=new T.Sprite(new T.SpriteMaterial({map:glowT,color:0xfff0e0,transparent:true,depthWrite:false,fog:false}));q.userData={x:(i%2?1:-1)*R(3.8,9.5),z:R(Z1+4,Z0-4),p:R(),k:R(6,11)};s.add(q);return q});
const warmL=new T.PointLight(0xffa050,0,60,1.1);s.add(warmL);
// clouds
const tl=new T.TextureLoader(),loadT=u=>new Promise(k=>tl.load(u,t=>{t.colorSpace=T.SRGBColorSpace;k(t)}));
const CL=[];
const pc=document.createElement('canvas');pc.width=pc.height=32;{const x=pc.getContext('2d'),g=x.createRadialGradient(16,16,2,16,16,15);g.addColorStop(0,'#fff');g.addColorStop(.5,'#fff');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,32,32)}const pt=new T.CanvasTexture(pc);
// hero: shiba pup in a straw hat on a paper plane
const hero=new T.Group();s.add(hero);const body=new T.Group();hero.add(body);
const ol=new T.MeshBasicMaterial({color:0x3a2a28,side:T.BackSide});
const part=(g,c,x,y,z,sx=1,sy=1,sz=1,p=body,o=.035)=>{const m=new T.Mesh(g,tm(c,{fog:false}));m.position.set(x,y,z);m.scale.set(sx,sy,sz);p.add(m);if(o){const k=new T.Mesh(g,ol);k.position.copy(m.position);k.scale.set(sx+o,sy+o,sz+o);m.userData.ol=k;p.add(k)}return m};
const sp=new T.SphereGeometry(1,28,20),TAN=0xe8954a,CRM=0xfff3df;
{const V=[[0,0,-3.1],[-2.3,.32,1.7],[-.28,.12,1.9],[0,-.75,1.8],[.28,.12,1.9],[2.3,.32,1.7]],g=new T.BufferGeometry(),f=(a,b,c)=>[...V[a],...V[b],...V[c]];g.setAttribute('position',new T.Float32BufferAttribute([...f(0,1,2),...f(0,2,3),...f(0,3,4),...f(0,4,5)],3));g.computeVertexNormals();
 const m=new T.Mesh(g,new T.MeshToonMaterial({color:0xffffff,gradientMap:gd,side:2,fog:false,emissive:0x8fa6c4,emissiveIntensity:.18}));body.add(m);const e=new T.LineSegments(new T.EdgesGeometry(g,1),new T.LineBasicMaterial({color:0x51658a}));body.add(e);
 for(const[a,b]of[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0],[0,2],[0,4]]){const A=new T.Vector3(...V[a]),B=new T.Vector3(...V[b]),c=new T.Mesh(new T.CylinderGeometry(.022,.022,A.distanceTo(B),5),new T.MeshBasicMaterial({color:0x51658a}));c.position.copy(A).add(B).multiplyScalar(.5);c.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),B.sub(A).normalize());body.add(c)}}
const pup=new T.Group();pup.position.set(0,.12,.35);body.add(pup);
part(sp,TAN,0,.55,.35,.5,.52,.72,pup);part(sp,CRM,0,.42,-.02,.4,.42,.5,pup,0);
for(const q of[-1,1]){part(sp,TAN,q*.42,.25,.75,.27,.27,.42,pup);part(sp,CRM,q*.34,.17,-.62,.14,.14,.34,pup);part(sp,CRM,q*.45,.1,1.05,.16,.12,.24,pup)}
const tail=part(new T.TorusGeometry(.26,.15,12,24,4.6),TAN,0,1.0,1.02,1,1,1,pup,.05);tail.rotation.y=Math.PI/2;tail.userData.ol.rotation.y=Math.PI/2;
const head=new T.Group();head.position.set(0,1.22,-.35);pup.add(head);
part(sp,TAN,0,0,0,.56,.5,.52,head);part(sp,CRM,0,-.14,-.3,.34,.25,.34,head,0);part(sp,0x2a2020,0,-.05,-.64,.085,.065,.06,head,0);
for(const q of[-1,1]){part(sp,CRM,q*.3,-.16,-.16,.27,.27,.3,head,0);part(sp,0x2a2020,q*.25,.06,-.46,.07,.09,.05,head,0);const e=part(new T.ConeGeometry(.19,.36,12),TAN,q*.43,.38,.02,1,1,.6,head);e.rotation.z=-q*.5;e.userData.ol.rotation.z=-q*.5}
const hat=new T.Group();s.add(hat);{const st=0xf3cf76,a=part(new T.CylinderGeometry(.86,.9,.06,36),st,0,.4,.04,1,1,1,hat,.03),b=part(sp,st,0,.42,.04,.47,.4,.47,hat,.03),c=part(new T.CylinderGeometry(.485,.49,.13,32),0x2878c8,0,.5,.04,1,1,1,hat,0);void a,b,c}
const scG=new T.PlaneGeometry(1,1,18,1),sc=new T.Mesh(scG,tm(0x2f86d8,{side:2,fog:false}));sc.frustumCulled=false;pup.add(sc);part(new T.TorusGeometry(.36,.12,10,24),0x2f86d8,0,.86,-.18,1,1,1,pup,.04).rotation.x=1.25;
const shadow=new T.Mesh(new T.ShapeGeometry(new T.Shape([new T.Vector2(0,3.1),new T.Vector2(-2.3,-1.7),new T.Vector2(-.3,-1.6),new T.Vector2(0,-2.3),new T.Vector2(.3,-1.6),new T.Vector2(2.3,-1.7)])),new T.MeshBasicMaterial({color:0x10203a,transparent:true,depthWrite:false}));shadow.rotation.x=-Math.PI/2;shadow.scale.set(1,1,1);s.add(shadow);
// snowfall, snow load on the pup, bursts
const SN=1500,snP=new Float32Array(SN*3),snB=[...Array(SN)].map(()=>[R(0,46),R(0,40),R(0,70),R(0,6)]),snG=new T.BufferGeometry();snG.setAttribute('position',new T.BufferAttribute(snP,3));const snow=new T.Points(snG,new T.PointsMaterial({color:0xffffff,map:pt,size:.2,transparent:true,depthWrite:false,fog:false}));snow.frustumCulled=false;s.add(snow);
const SW=0xf7faff,cap=new T.Group();head.add(cap);part(sp,SW,0,.36,.06,.84,.62,.74,cap,.03);part(sp,SW,.34,.72,.1,.42,.36,.4,cap,.03);part(sp,SW,-.24,.84,-.02,.36,.3,.36,cap,.03);part(sp,SW,-.5,.25,-.2,.32,.28,.32,cap,0);
const load=new T.Group();body.add(load);part(sp,SW,0,.95,1.0,.5,.34,.6,load,.03);part(sp,SW,-1.1,.38,.9,.62,.24,.5,load,.03);part(sp,SW,1.15,.38,.8,.56,.22,.46,load,.03);part(sp,SW,.1,.3,-1.5,.3,.18,.5,load,.03);
const chunk=(n,f)=>[...Array(n)].map(()=>{const m=new T.Mesh(new T.IcosahedronGeometry(1,1),tm(SW,{fog:false,emissive:0x93a6de,emissiveIntensity:.45}));m.userData=f();s.add(m);return m});
const fall=chunk(46,()=>({x:R(-2.6,2.6),z:R(-3,2.4),s:R(.16,.5),d:R(0,.16),vx:R(-2,2)})),burst=chunk(70,()=>{const a=R(0,6.283),u=R(-.2,1);return{v:[Math.cos(a)*R(4,10),u*8+2,Math.sin(a)*R(3,8)],s:R(.07,.26),o:[R(-.7,.7),R(.8,2),R(-.8,1)]}});
const puff=[...Array(9)].map(()=>{const q=new T.Sprite(new T.SpriteMaterial({map:glowT,color:0xf4f8ff,transparent:true,depthWrite:false,fog:false}));q.userData=[R(-2,2),R(-.5,2.4),R(-2,2),R(3.5,6)];s.add(q);return q});const TD=5.62,TS=7.02;
const wS=[...Array(34)].map(()=>[R(-9,9),R(-5,8),R(0,70),R(3,7)]),wind=wS.map(a=>{const m=new T.Mesh(new T.BoxGeometry(.03,.03,a[3]),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.3,depthWrite:false,fog:false}));s.add(m);return m});
const CK=[[0,-1.2,-.3,-8.2,.1,60],[.75,-2,-.1,-7.4,-.1,60],[1.45,-7.2,1.6,-.5,-.36,66],[2.1,-3.2,3.6,10.4,-.3,76],[2.85,0,2.5,10.6,.08,82],[3.55,1.3,1.9,9.8,-.07,84],[3.95,-4.4,3.7,2.4,-.08,76],[4.45,-4.3,1.7,-5.2,.14,68],[5.0,-1.7,.5,-7.9,.07,62],[5.9,.5,.3,-7.6,-.05,56],[7.1,-2.4,.4,-7.2,.08,57],[7.95,-8.6,1.9,-.4,-.15,66],[8.8,-3.6,2.3,10.4,-.2,76],[9.8,-2.4,.2,11,-.05,72],[10.8,-2.8,.3,11.3,.07,70],[11.45,1,1,11,.1,68],[11.75,-7,.5,.5,0,62]];
// post
const rt=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:0}),acc=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,depthBuffer:false});
const qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
const FV='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const addM=new T.ShaderMaterial({uniforms:{a:{value:rt.texture},k:{value:1/SUB}},vertexShader:FV,fragmentShader:'varying vec2 v;uniform sampler2D a;uniform float k;void main(){gl_FragColor=vec4(min(texture2D(a,v).rgb,vec3(3.))*k,1.);}',blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,depthTest:false,depthWrite:false});
const post=new T.ShaderMaterial({uniforms:{a:{value:acc.texture},px:{value:new T.Vector2(1/W,1/H)},wh:{value:0},hp:{value:new T.Vector2(.5,.5)},S:{value:W/1080}},vertexShader:FV,depthTest:false,fragmentShader:`varying vec2 v;uniform sampler2D a;uniform vec2 px,hp;uniform float wh,S;
vec3 g(vec2 p){return pow(clamp(texture2D(a,p).rgb,0.,1.),vec3(1./2.2));}
void sec(vec2 o,float q,inout vec3 b,inout float m){vec3 u=vec3(0.),w=vec3(0.);for(int i=0;i<4;i++)for(int j=0;j<4;j++){vec3 c=g(v+(o*vec2(float(i),float(j)))*q*px);u+=c;w+=c*c;}u/=16.;w=abs(w/16.-u*u);float e=w.r+w.g+w.b;if(e<m){m=e;b=u;}}
void main(){float d=length((v-hp)*vec2(1.,1.78));float q=mix(.55,1.7,smoothstep(.12,.4,d))*S;vec3 b;float m=1e9;sec(vec2(1,1),q,b,m);sec(vec2(-1,1),q,b,m);sec(vec2(1,-1),q,b,m);sec(vec2(-1,-1),q,b,m);
vec3 bl=vec3(0.);for(int i=0;i<12;i++){float t=float(i)*.5236;bl+=max(g(v+vec2(cos(t),sin(t)*.5625)*.022)-.72,0.);}b+=bl/12.*.55;
float l=dot(b,vec3(.3,.59,.11));b=mix(vec3(l),b,1.13);b*=1.-.22*smoothstep(.45,.95,length((v-.5)*vec2(1.,1.15)));b=mix(b,vec3(.97,.985,1.),wh);gl_FragColor=vec4(b,1.);}`});
const HM=[];[hero,hat].forEach(G=>G.traverse(o=>{if(o.material&&o.material.isMeshToonMaterial){o.material.userData.b=o.material.emissiveIntensity*(o.material.emissive.getHex()?1:0);if(!o.material.emissive.getHex())o.material.emissive.copy(o.material.color);HM.push(o.material)}}));
const hp=new T.Vector3(),hq=new T.Quaternion(),hs=new T.Vector3(),fq=new T.Quaternion();const TO=2.62,TC=3.42;
const X=new T.Vector3(1,0,0),UP=new T.Vector3(0,1,0);
function pose(t){const k=((t%DUR)+DUR)%DUR,p=pos(t),p2=pos(k+.02),p1=pos(Math.max(0,k-.02)),vx=(p2.x-p1.x)/.04,vy=(p2.y-p1.y)/.04;U.uT.value=k;
  hero.position.copy(p);hero.rotation.set(Math.max(-.75,Math.min(.6,vy/90)),-vx/SP*.9,Math.max(-.75,Math.min(.75,-vx/13))+.06*Math.sin(k*9.42),'YXZ');
  // snow falls off the gate, buries the face, then a big shake
  const buried=k>TD+.1&&k<TS+.16,sh=sm(TS-.22,TS-.05,k)*(1-sm(TS+.3,TS+.5,k)),w=Math.sin(k*52);hero.position.y-=.9*Math.sin(Math.PI*sm(TD,TD+.75,k))*(k<TD+.75?1:0);hero.rotateZ(w*.2*sh);pup.rotation.z=w*.22*sh;
  head.rotation.set(.1+.05*Math.sin(k*12.57)-(buried?.12:0),.25*Math.sin(k*2.09)*(k<1.6||buried?.3:1),w*.5*sh);
  const cs=buried?1-.9*sm(TS,TS+.16,k):0;cap.visible=load.visible=buried;cap.scale.setScalar(Math.max(.01,cs));load.scale.setScalar(Math.max(.01,cs));
  hero.updateMatrixWorld(true);head.matrixWorld.decompose(hp,hq,hs);hat.position.copy(hp);hat.quaternion.copy(hq);
  for(const m of fall){const q=m.userData,u=(k-TD+.2-q.d)/.42;m.visible=u>0&&u<1.5;if(m.visible){m.position.set(p.x+q.x+q.vx*Math.max(0,u-1),p.y+1.2+5*(1-Math.min(1,u*u))-(u>1?(u-1)*5:0),p.z+q.z+(u>1?(u-1)*9:0));m.scale.setScalar(q.s*(u>1?1.5-u+.5:1));m.rotation.set(u*4+q.x,q.z,0)}}
  for(const q of puff){const u=(k-TD-.06)/.6,d=q.userData;q.visible=u>0&&u<1;if(q.visible){q.position.set(p.x+d[0]*(1+u),p.y+d[1]+u,p.z+d[2]+u*7);q.scale.setScalar(d[3]*(.5+u));q.material.opacity=.95*(1-u)*(1-u)}}
  for(const m of burst){const q=m.userData,u=(k-TS)/.75;m.visible=u>0&&u<1;if(m.visible){const c=u*.75;m.position.set(p.x+q.o[0]+q.v[0]*c,p.y+q.o[1]+q.v[1]*c-9*c*c,p.z+q.o[2]+q.v[2]*c+c*6);m.scale.setScalar(q.s*(1-u*.7));m.rotation.set(u*7,u*5,0)}}
  const a=scG.attributes.position;for(let i=0;i<=18;i++){const u=i/18,wv=Math.sin(u*6-k*25.13)*.24*u;for(let j=0;j<2;j++)a.setXYZ(j*19+i,.18+wv*.8+(j-.5)*.05,.95+Math.sin(u*5-k*25.13+1)*.16*u+(j-.5)*(.34-.1*u),.1+u*2.5)}a.needsUpdate=true;scG.computeVertexNormals();
  const e=key(EK,t),C=(u,i)=>u.setRGB(Math.max(0,e[i]),Math.max(0,e[i+1]),Math.max(0,e[i+2]));C(U.uTop.value,0);C(U.uHor.value,3);C(U.uSun.value,6);C(U.uTint.value,9);const ct=new T.Color();C(ct,12);const n=cl(e[15]);U.uN.value=n;
  s.fog.color.copy(U.uHor.value);hemi.color.copy(U.uTint.value).lerp(new T.Color(1,1,1),.25);hemi.intensity=1.7-.5*n;sun.color.copy(U.uSun.value);sun.intensity=2.4-1.5*n;sun.position.copy(p).add(new T.Vector3(-30,60,35));sun.target.position.copy(p);sun.target.updateMatrixWorld();
  for(const m of HM)m.emissiveIntensity=m.userData.b+n*.42;const c=key(CK,t);cam.position.set(p.x*.75+c[0],p.y+c[1]-vy*.012,p.z+c[2]);cam.position.y=Math.max(1.3,cam.position.y);cam.fov=c[4];
  const look=new T.Vector3(p.x,p.y+.9,p.z-Math.sign(c[2])*Math.min(Math.abs(c[2]),6)*.25);if(k>9){look.y+=1.5*sm(9,9.8,k)*(1-sm(10.9,11.6,k))}cam.up.copy(UP);cam.lookAt(look);cam.rotateZ(c[3]+.02*Math.sin(k*18.85));
  U.uC.value.copy(cam.position);dome.position.copy(cam.position);ground.position.set(0,0,cam.position.z-500);
  for(const q of CL){const far=q.userData.far;if(far){q.position.set(cam.position.x+far[0],far[1]+cam.position.y*.55,cam.position.z+far[2])}const d=q.position.distanceTo(cam.position);q.material.opacity=far?.97:sm(5,28,d)*.97*(1-sm(420,700,d));q.material.color.copy(ct);q.visible=q.material.opacity>.01}
  shadow.visible=p.y<40;shadow.rotation.z=hero.rotation.y;shadow.position.set(p.x+p.y*.25,.12,p.z-p.y*.1);shadow.material.opacity=.42*(1-sm(6,30,p.y))*(1-n*.6);
  const cp=cam.position,md=(a,b)=>((a%b)+b)%b;snB.forEach((q,i)=>{snP[i*3]=cp.x-23+md(q[0]+Math.sin(k*1.05+q[3])*1.2-cp.x,46);snP[i*3+1]=cp.y-20+md(q[1]-k*3.3333-cp.y,40);snP[i*3+2]=cp.z-62+md(q[2]-cp.z,70)});snG.attributes.position.needsUpdate=true;snow.material.opacity=.95*(1-sm(8.6,9.6,k));
  const tw=sm(2.3,2.9,k)*(1-sm(5.6,6.1,k));warmL.position.set(p.x-2,p.y+6,p.z-5);warmL.intensity=tw*34;peaks.position.set(0,cp.y*.35,cp.z);
  const gd2=sm(8,9.3,k)*.5;for(const q of glows){const D=q.position.distanceTo(cp);q.visible=D<330&&D>1;q.material.opacity=(.5-gd2)*sm(2,9,D)*(1-sm(200,330,D))}
  for(const q of steam){const d=q.userData,u=(d.p+k*.25)%1;q.position.set(d.x*(1+u*.25),1+u*8,d.z);q.scale.setScalar(d.k*(.5+u));q.material.opacity=.3*Math.sin(Math.PI*u)*sm(3,16,q.position.distanceTo(cp))}
  wind.forEach((m,i)=>{const q=wS[i];m.position.set(p.x+q[0],Math.max(.6,p.y+q[1]),p.z+20-((q[2]-k*SP*1.5)%70+70)%70*-1-45);m.material.opacity=.26*(1-n*.5)});
  return k}
window.render=tau=>{const t=tau+.5;r.setRenderTarget(acc);r.setClearColor(0,1);r.clear();
  for(let i=0;i<SUB;i++){const k=pose(t+(i/SUB)*.55/30);cam.setViewOffset(W,H,[.25,-.25,.25,-.25][i%4],[.25,.25,-.25,-.25][i%4],W,H);cam.updateProjectionMatrix();cam.updateMatrixWorld();r.setRenderTarget(rt);r.setClearColor(0,1);r.clear();r.render(s,cam);qm.material=addM;r.setRenderTarget(acc);r.render(qs,qc)}
  const k=((t%DUR)+DUR)%DUR,v=hero.position.clone();v.y+=.8;v.project(cam);post.uniforms.hp.value.set(v.x*.5+.5,v.y*.5+.5);
  post.uniforms.wh.value=Math.max(sm(11.1,11.5,k),1-sm(.1,.5,k));qm.material=post;r.setRenderTarget(null);r.render(qs,qc);
  for(const e of document.querySelectorAll('[data-t]')){const[a,b]=e.dataset.t.split(',').map(Number);e.style.opacity=(a<0?1:sm(a,a+.3,tau))*(1-sm(b-.3,b,tau))}};
(async()=>{const tx=await Promise.all([...Array(7)].map((_,i)=>loadT(`c${i}.png`)));
  const add=(i,w,far)=>{const q=new T.Sprite(new T.SpriteMaterial({map:tx[i],transparent:true,depthWrite:false,fog:false,rotation:0}));q.scale.set(w,w*.8,1);if(far){q.userData.far=far;q.renderOrder=-5}s.add(q);CL.push(q);return q};
  for(let i=0;i<15;i++){const a=-1.5+i*.215,d=1500+R(0,400);add(i%3==1?5+i%2:i%5,R(520,900),[Math.sin(a)*d,R(90,210),-Math.cos(a)*d])}
  for(let i=0;i<7;i++){const a=1.9+i*.42;add(i%5,R(600,900),[Math.sin(a)*1700,120,-Math.cos(a)*1700])}
  const near=[];for(let i=0;i<88;i++){const z=R(-210,110),x=R(-130,130),y=R(38,112);near.push([x+Math.sign(x)*9,y,z,R(38,92),i%7])}for(let i=0;i<12;i++)near.push([R(-26,26),R(66,104),R(-110,-45),R(22,40),i%5]);
  for(const[x,y,z,w,i]of near)for(const o of[0,-LZ])add(i,w).position.set(x,y,z+o);
  await document.fonts.ready;window.ok=1})();
