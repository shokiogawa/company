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
const YK=[[0,128],[.9,112],[2.5,22],[3.1,5.2],[4.6,4.6],[6.2,4.4],[7.5,4],[8.9,3.1],[9.9,18],[11.1,92]];
const pos=t=>{const k=((t%DUR)+DUR)%DUR,e=1-sm(3.2,4.3,k)*(1-sm(7.6,8.4,k));return new T.Vector3((6*Math.sin(k*Math.PI/3)+2*Math.sin(k*Math.PI*5/6))*e,key(YK,t)[0],-SP*k)};
// environment: top, horizon, sun, ground tint, light
const col=h=>{const c=new T.Color(h);return[c.r,c.g,c.b]};
const E=(t,top,hor,sun,tint,cloud,night)=>[t,...col(top),...col(hor),...col(sun),...col(tint),...col(cloud),night];
const EK=[E(0,0x1f78d8,0xbfe9fb,0xfff6d8,0xffffff,0xffffff,0),E(5.0,0x1f78d8,0xc6ebf6,0xfff2cc,0xffffff,0xffffff,0),E(7.1,0x4a66c0,0xffb583,0xffd9a0,0xffc49a,0xffd0b4,0),E(8.3,0x3b3f94,0xff8a66,0xffb070,0xd98a90,0xf2a0a0,.15),E(9.4,0x0c1648,0x4a4f9c,0x8fa0ff,0x45589c,0x6c78b8,1),E(10.9,0x0c1a55,0x5566b4,0xa0b0ff,0x50649f,0x8490cc,1)];
const U={uTop:{value:new T.Color()},uHor:{value:new T.Color()},uSun:{value:new T.Color()},uTint:{value:new T.Color()},uSD:{value:new T.Vector3(.22,.3,-1).normalize()},uN:{value:0},uT:{value:0},uC:{value:new T.Vector3()}};
const NO=`float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return vn(p)*.5+vn(p*2.1+7.)*.27+vn(p*4.3+3.)*.15+vn(p*8.7)*.08;}
uniform vec3 uTop,uHor,uSun,uTint,uSD,uC;uniform float uN,uT;
vec3 sky(vec3 d){float y=max(d.y,0.);vec3 c=mix(uHor,uTop,pow(smoothstep(0.,.75,y),.62));float g=max(dot(d,uSD),0.);
 float a=atan(d.x-uSD.x,d.y-uSD.y);float ray=.6+.4*sin(a*14.+sin(a*5.)*2.);
 c+=uSun*(pow(g,6.)*.16*ray+pow(g,40.)*.35+smoothstep(.9985,.9993,g)*.9)*(1.-uN*.9);return c;}`;
const sm3=(vs,fs,o={})=>new T.ShaderMaterial({uniforms:U,vertexShader:vs,fragmentShader:NO+fs,...o});
const VS='varying vec3 P;void main(){vec4 w=modelMatrix*vec4(position,1.);P=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';
const dome=new T.Mesh(new T.SphereGeometry(2200,32,24),sm3(VS,`varying vec3 P;void main(){vec3 d=normalize(P-uC);vec3 c=sky(d);
 vec2 q=d.xz/(d.y+.25);float ci=smoothstep(.5,.85,fb(q*vec2(1.2,4.)+3.))*smoothstep(.1,.5,d.y);c=mix(c,uHor+.15,ci*.45*(1.-uN*.7));
 vec2 g=floor(d.xy*260.);float st=step(.9965,h2(g))*uN*step(.05,d.y);c+=st*.9;gl_FragColor=vec4(c,1.);}`,{side:T.BackSide,depthWrite:false}));dome.renderOrder=-10;s.add(dome);
const SEA=-392;
const ground=new T.Mesh(new T.PlaneGeometry(3600,3600),sm3(VS,`varying vec3 P;void main(){vec3 V=P-uC;float D=length(V);vec3 d=V/D;vec3 c;
 if(P.z>${SEA}.+sin(P.x*.08)*3.||P.z<-9999.){vec2 q=P.xz/vec2(26.,38.);vec2 id=floor(q),f=fract(q);float h=h2(id);vec2 e=min(f,1.-f)*vec2(26.,38.);float path=1.-smoothstep(.7,1.,min(e.x,e.y));
  float rows=.5+.5*sin(P.x*5.2);rows=mix(rows,.5,smoothstep(15.,70.,D));vec3 g=mix(vec3(.10,.36,.07),vec3(.36,.66,.14),rows*.6+.4*fb(P.xz*.13));g=mix(g,vec3(.52,.68,.17),h*.5);
  vec3 rf=sky(normalize(vec3(d.x,abs(d.y),d.z)));g=mix(g,rf,step(.66,h)*(.35+.45*(1.-rows)));c=mix(g,vec3(.50,.56,.25)*(.7+.5*fb(P.xz*.8)),path);
  float bed=smoothstep(2.5,2.2,abs(P.x))*step(P.z,-93.);c=mix(c,mix(vec3(.42,.38,.34),vec3(.66,.61,.54),vn(P.xz*3.5)),bed);float road=smoothstep(3.4,3.1,abs(P.x-15.));c=mix(c,vec3(.62,.58,.5),road);c*=uTint;}
 else{vec2 q=P.xz;float k=exp(-D*.012);float n=fb(q*vec2(.16,.4)+vec2(0.,uT*.6)),n2=fb(q*vec2(.5,1.3)-uT);vec3 N=normalize(vec3((n-.5)*.55*k+(n2-.5)*.4*k,1.,(n-.5)*.5*k));
  vec3 rr=reflect(d,N);rr.y=abs(rr.y);vec3 rf=sky(rr);float F=.25+.75*pow(1.-max(-d.y,0.),4.);c=mix(vec3(.02,.24,.36)*uTint,rf,F);
  float gl=pow(max(dot(normalize(vec3(rr.x,rr.y*.55+.1,rr.z)),uSD),0.),26.);c+=uSun*gl*step(.5,n2)*.9;c+=smoothstep(.69,.78,n2)*k*.35*uTint;
  c=mix(c,vec3(.85,.9,.8)*uTint,smoothstep(7.,0.,${SEA}.-P.z)*.7);}
 c=mix(c,uHor,1.-exp(-D*.0017));gl_FragColor=vec4(c,1.);}`));ground.rotation.x=-Math.PI/2;s.add(ground);
// lights
const hemi=new T.HemisphereLight(0xffffff,0x88aa66,1.7),sun=new T.DirectionalLight(0xffffff,2.4);sun.position.set(-30,60,35);s.add(hemi,sun,sun.target);s.fog=new T.FogExp2(0xffffff,.0021);
const gd=new T.DataTexture(new Uint8Array([105,105,105,255,190,190,190,255,255,255,255,255]),3,1);gd.minFilter=gd.magFilter=T.NearestFilter;gd.needsUpdate=true;
const tm=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:gd,...o});
const inst=(g,m,list)=>{const q=new T.InstancedMesh(g,m,list.length),o=new T.Object3D();list.forEach((a,i)=>{o.position.set(a[0],a[1],a[2]);o.rotation.set(a[6]||0,a[3]||0,a[7]||0);const k=a[4]||1;o.scale.set(k,k*(a[5]||1),k);o.updateMatrix();q.setMatrixAt(i,o.matrix)});q.frustumCulled=false;s.add(q);return q};
const bx=(w,h,d,x,y,z,c,p=s)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),tm(c));m.position.set(x,y,z);p.add(m);return m};
const HT=[];// hills
for(const sgn of[-1,1])for(let i=0;i<9;i++){const g=new T.SphereGeometry(1,56,32),p=g.attributes.position;for(let j=0;j<p.count;j++){const k=1+.09*Math.sin(p.getX(j)*5+i)+.08*Math.sin(p.getZ(j)*6+i*2)+.03*Math.sin(p.getX(j)*13+p.getY(j)*9);p.setXYZ(j,p.getX(j)*k,p.getY(j)*k,p.getZ(j)*k)}g.computeVertexNormals();
 const m=new T.Mesh(g,tm([0x2f7a3c,0x3c8b41,0x276a44][i%3]));m.scale.set(R(60,110),R(28,62),R(60,90));m.position.set(sgn*R(120,190),-4,-40-i*48);s.add(m);for(let j=0;j<430;j++){const q=Math.floor(R()*p.count),y=p.getY(q);if(y<.08)continue;HT.push([m.position.x+p.getX(q)*m.scale.x,m.position.y+y*m.scale.y,m.position.z+p.getZ(q)*m.scale.z,R(0,6),R(2.6,6),R(.75,1.15)])}}
{const P=[[],[],[]],C=[];HT.forEach((a,i)=>{if(i%7==0)C.push([a[0],a[1]+a[4]*.9,a[2],a[3],a[4]*.55,3.2]);else P[i%3].push(a)});[0x2f8040,0x276f3c,0x3b8f46].forEach((c,i)=>inst(new T.IcosahedronGeometry(1,2),tm(c),P[i]));inst(new T.ConeGeometry(1,1.5,9),tm(0x1f5d38),C);
 const roof=new T.CylinderGeometry(.01,1,1,4,1);roof.rotateY(Math.PI/4);for(let i=0;i<22;i++){const q=i%2?1:-1,x=q*R(47,60),z=-95-i*13.5,h=new T.Group();h.position.set(x,0,z);h.rotation.y=R(-.4,.4);s.add(h);bx(8,3.4,6.5,0,1.7,0,0xf3ead6,h);bx(8.1,1.1,6.6,0,.6,0,0x7b5a40,h);for(const w of[-2.3,1.9])bx(1.7,1.5,6.7,w,2,0,0x5b7f95,h);const r1=new T.Mesh(roof,tm(i%3?0x4a5868:0x8c4a3a));r1.scale.set(7.6,3.2,6.4);r1.position.y=4.9;h.add(r1)}}
inst(new T.IcosahedronGeometry(.72,2),tm(0x56a648),HT.filter((a,i)=>i%7).map(a=>[a[0]-.7,a[1]+a[4]*.38,a[2]+1,a[3],a[4]*.95,a[5]]))
// trees at hill foot
{const L=[];for(let i=0;i<420;i++){const g=R()<.5?-1:1;L.push([g*R(48,92),R(1.5,3),R(-380,20),R(0,6),R(2.5,5.5),R(.8,1.3)])}inst(new T.IcosahedronGeometry(1,1),tm(0x2c7a35),L);inst(new T.IcosahedronGeometry(.8,1),tm(0x57a63f),L.map(a=>[a[0]-.8,a[1]+a[4]*.45,a[2]+.8,a[3],a[4]*.85,a[5]]))}
// rice blades
{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-.06,0,0,.06,0,0,.16,1,.1,-.05,0,.05,.05,0,-.05,-.2,.9,-.05],3));g.setAttribute('normal',new T.Float32BufferAttribute([0,1,0,0,1,0,0,1,0,0,1,0,0,1,0,0,1,0],3));
 let z0=0;const A=[],B=[];for(let i=0;i<38000;i++){const x=R(-24,11.3);if(Math.abs(x)<3||(z0=R(SEA+4,-95),Math.abs(x)<9.5&&z0<-296&&z0>-341))continue;(i%3?A:B).push([Math.round(x/.9)*.9+R(-.15,.15),0,z0,R(0,6),R(.9,1.5)])}inst(g,tm(0x5fae2e,{side:2}),A);inst(g,tm(0xa9d24a,{side:2}),B)}
// sunflowers
{const S=[],F=[],C=[],Lf=[];for(let i=0;i<1500;i++){const x=R(19.5,44),z=R(-385,-150),h=R(1.8,3);S.push([x,h/2,z,0,1,h]);const a=R(-.5,.3);F.push([x,h,z+.1,a,R(.8,1.15),1,-.25]);Lf.push([x+.2,h*.5,z,R(0,6),R(.5,.8)])}
 for(let i=0;i<500;i++){const x=R(-44,-25.5),z=R(-385,-200),h=R(1.6,2.8);S.push([x,h/2,z,0,1,h]);F.push([x,h,z+.1,R(-.3,.5),R(.8,1.15),1,-.25]);Lf.push([x+.2,h*.5,z,R(0,6),R(.5,.8)])}
 inst(new T.CylinderGeometry(.05,.05,1,5),tm(0x3f8f35),S);inst(new T.CircleGeometry(.62,12),tm(0xffc21a,{side:2}),F);const c=new T.CircleGeometry(.29,10);c.translate(0,0,.03);inst(c,tm(0x6b3d16,{side:2}),F);const l=new T.CircleGeometry(.6,6);l.scale(1,.5,1);l.rotateX(-1.1);inst(l,tm(0x4c9c3a,{side:2}),Lf)}
// poles and wires
{const P=[],Ar=[];for(let z=-90;z>SEA+5;z-=27){P.push([11.9,5,z]);Ar.push([11.9,9.2,z]);Ar.push([11.9,8.5,z])}inst(new T.CylinderGeometry(.16,.22,10,8),tm(0x8d8f92),P);inst(new T.BoxGeometry(2.4,.16,.16),tm(0x6c6f74),Ar);
 const wm=new T.MeshBasicMaterial({color:0x2a3038});for(let z=-90;z-27>SEA+5;z-=27)for(const[dx,y]of[[-1.1,9.35],[0,9.35],[1.1,9.35],[-1,8.65],[1,8.65]]){const g=new T.TubeGeometry(new T.QuadraticBezierCurve3(new T.Vector3(11.9+dx,y,z),new T.Vector3(11.9+dx,y-1.6,z-13.5),new T.Vector3(11.9+dx,y,z-27)),10,.035,4);s.add(new T.Mesh(g,wm))}}
// unmanned station: fly between the platforms and under the footbridge
{const g=new T.Group();g.position.set(0,0,-318);s.add(g);const wood=0x8a5f3c;
 for(const q of[-1,1]){bx(5.4,1.3,42,q*6.2,.65,0,0xc2bdb0,g);bx(.45,.07,42,q*3.85,1.34,0,0xf3cf3a,g);
  for(const z of[-14,-7,0,7,14])for(const x of[5,7.8])bx(.26,4.1,.26,q*x,3.3,z,wood,g);
  const a=bx(5,.22,34,q*6.3,5.6,0,q<0?0x3f6f8f:0xb5563c,g);a.rotation.z=q*.13;for(const z of[-14,-7,0,7,14])bx(3.1,.2,.2,q*6.4,5.3,z,wood,g);
  bx(.2,2.3,20,q*8.3,2.6,0,0xa9774a,g);bx(.9,.22,5,q*7.3,2,4,0x4f8fc0,g);
  for(const z of[17,-17]){bx(.14,3,.14,q*4.9,2.7,z,0xe8e8e4,g);bx(.12,1.1,2.8,q*4.9,4.1,z,0xffffff,g);bx(.15,.24,2.8,q*4.9,3.95,z,0x2f9e6a,g)}
  for(const z of[-9,2,11])bx(.1,1,.1,q*4.6,1.8,z,0xd8d8d0,g);bx(1,7.2,2.6,q*9.6,4.6,-9,wood,g)}
 bx(20.5,.5,2.8,0,8.8,-9,wood,g);for(const z of[-10.3,-7.7]){bx(20.5,1.2,.16,0,9.7,z,0xa9774a,g);for(let x=-9;x<=9;x+=3)bx(.2,2.6,.2,x,10.2,z,wood,g)}bx(21.5,.25,3.8,0,11.6,-9,0x3f6f8f,g)
 for(const x of[3.6,5])bx(.13,.18,292,x-4.3,.34,-239,0xa9a19a);for(let z=-102;z>-390;z-=1.6)bx(2.6,.14,.55,0,.2,z,0x6d5039)}
// torii row
const TG=[];for(let i=0;i<9;i++){const z=-412-i*10.5;TG.push(z);const g=new T.Group();g.position.set(0,0,z);s.add(g);const c=0xe2401f;for(const x of[-5,5]){const m=new T.Mesh(new T.CylinderGeometry(.42,.5,10,16),tm(c));m.position.set(x,4.6,0);g.add(m);const b=new T.Mesh(new T.CylinderGeometry(.56,.6,1.5,16),tm(0x26282e));b.position.set(x,.3,0);g.add(b)}
 bx(11.4,.6,.55,0,7.9,0,c,g);bx(.7,1.3,.5,0,8.8,0,c,g);bx(12.6,.55,.8,0,9.6,0,c,g);for(const q of[-1,1]){const e=bx(2.6,.6,.8,q*6.7,9.8,0,c,g);e.rotation.z=q*.2;const f=bx(3,.36,1.1,q*6.8,10.25,0,0x26282e,g);f.rotation.z=q*.2}bx(11.2,.36,1.1,0,10.02,0,0x26282e,g)}
// clouds
const tl=new T.TextureLoader(),load=u=>new Promise(k=>tl.load(u,t=>{t.colorSpace=T.SRGBColorSpace;k(t)}));
const CL=[];
const pc=document.createElement('canvas');pc.width=pc.height=32;{const x=pc.getContext('2d'),g=x.createRadialGradient(16,16,2,16,16,15);g.addColorStop(0,'#fff');g.addColorStop(.5,'#fff');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,32,32)}const pt=new T.CanvasTexture(pc);
const fire=[];const FC=[0xff6a5a,0xffd35a,0x7ad8ff,0xff8ad0,0xa6ff9a,0xffb04a];
{const N=150;for(let i=0;i<11;i++){const t0=8.95+i*.19,z=-SP*t0-R(85,150),g=new T.BufferGeometry(),d=[],c=[],a=new T.Color(FC[i%6]),b=new T.Color(0xfff6d0);for(let j=0;j<N*9;j++){const k=j%9;if(k==0){const u=R(-1,1),f=R(0,6.283),q=Math.sqrt(1-u*u),m=j%2?1:.62;var v=[q*Math.cos(f)*m,u*m,q*Math.sin(f)*m]}d.push(...v.map(x=>x*(1-k*.045)));const e=(j%2?a:b).clone().multiplyScalar(1-k*.1);c.push(e.r,e.g,e.b)}
 g.setAttribute('position',new T.Float32BufferAttribute(d,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));const m=new T.Points(g,new T.PointsMaterial({size:1.25,map:pt,vertexColors:true,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false}));m.position.set((i%2?1:-1)*R(8,38),R(38,85),z);m.frustumCulled=false;s.add(m);fire.push({m,t0,r:R(20,32)})}}
window.FT=fire.map(f=>f.t0);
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
// spray and wind streaks
const SN=420,sprG=new T.BufferGeometry(),sprP=new Float32Array(SN*3),sprS=[...Array(SN)].map(()=>[R(),R(-1,1),R(.3,1),R()]);sprG.setAttribute('position',new T.BufferAttribute(sprP,3));const spray=new T.Points(sprG,new T.PointsMaterial({color:0xffffff,map:pt,size:.34,transparent:true,opacity:.85,depthWrite:false,fog:false}));spray.frustumCulled=false;s.add(spray);
const wS=[...Array(34)].map(()=>[R(-9,9),R(-5,8),R(0,70),R(3,7)]),wind=wS.map(a=>{const m=new T.Mesh(new T.BoxGeometry(.03,.03,a[3]),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.3,depthWrite:false,fog:false}));s.add(m);return m});
const CK=[[0,-1.2,-.3,-8.2,.1,60],[.75,-2,-.1,-7.4,-.1,60],[1.45,-7.2,1.6,-.5,-.36,66],[2.1,-3.6,3.4,10.4,-.34,76],[2.75,-11.5,1.6,2.2,-.12,62],[3.65,-12,2.2,2.6,.06,62],[4.3,-4.6,2.7,9.6,.12,70],[4.75,0,2.3,10.4,.02,80],[5.5,1.2,2.5,10.4,-.1,74],[6.6,0,2.2,10,0,84],[7.8,0,1.7,9.6,.03,76],[8.7,-8.2,1,.4,-.18,66],[9.6,-1.5,.2,11,-.12,74],[10.7,2.2,.6,11.5,.26,70],[11.45,1,1,11,.1,68],[11.75,-7,.5,.5,0,62]];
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
  // hat blows off; the pup loops the plane and catches it upside down
  const ph=Math.PI*2*sm(2.95,3.9,k),LR=3.3;hero.position.y+=LR*(1-Math.cos(ph));hero.position.z-=LR*Math.sin(ph)*.55;hero.rotateX(ph);
  const loose=sm(TO,TO+.12,k)*(1-sm(3.0,3.3,k));head.rotation.set(.1+.05*Math.sin(k*12.57)+loose*.55,.25*Math.sin(k*2.09)*(k<1.6?.3:1)+loose*.5,0);
  hero.updateMatrixWorld(true);head.matrixWorld.decompose(hp,hq,hs);
  if(k>TO&&k<TC){const u=(k-TO)/(TC-TO),b=u*u*u*(u*(6*u-15)+10),p0=new T.Vector3(p.x,p.y+1.35,p.z);p0.add(new T.Vector3(-1.1*Math.sin(u*3.14),5.6*Math.sin(Math.min(1,u*1.25)*1.57),2.9*Math.sin(u*3.14)));
    hat.position.copy(p0).lerp(hp,b*b);fq.setFromEuler(new T.Euler(u*9.5,u*7,u*3));hat.quaternion.copy(hq).slerp(fq,Math.min(1,u*7)*(1-sm(.72,1,u)))}else{hat.position.copy(hp);hat.quaternion.copy(hq)}
  const a=scG.attributes.position;for(let i=0;i<=18;i++){const u=i/18,wv=Math.sin(u*6-k*25.13)*.24*u;for(let j=0;j<2;j++)a.setXYZ(j*19+i,.18+wv*.8+(j-.5)*.05,.95+Math.sin(u*5-k*25.13+1)*.16*u+(j-.5)*(.34-.1*u),.1+u*2.5)}a.needsUpdate=true;scG.computeVertexNormals();
  const e=key(EK,t),C=(u,i)=>u.setRGB(Math.max(0,e[i]),Math.max(0,e[i+1]),Math.max(0,e[i+2]));C(U.uTop.value,0);C(U.uHor.value,3);C(U.uSun.value,6);C(U.uTint.value,9);const ct=new T.Color();C(ct,12);const n=cl(e[15]);U.uN.value=n;
  s.fog.color.copy(U.uHor.value);hemi.color.copy(U.uTint.value).lerp(new T.Color(1,1,1),.25);hemi.intensity=1.7-.5*n;sun.color.copy(U.uSun.value);sun.intensity=2.4-1.5*n;sun.position.copy(p).add(new T.Vector3(-30,60,35));sun.target.position.copy(p);sun.target.updateMatrixWorld();
  for(const m of HM)m.emissiveIntensity=m.userData.b+n*.42;const c=key(CK,t);cam.position.set(p.x*.75+c[0],p.y+c[1]-vy*.012,p.z+c[2]);cam.position.y=Math.max(1.3,cam.position.y);cam.fov=c[4];
  const look=new T.Vector3(p.x,p.y+.9,p.z-Math.sign(c[2])*Math.min(Math.abs(c[2]),6)*.25);if(k>9){look.y+=2.4*sm(9,9.8,k)*(1-sm(10.9,11.6,k))}look.y+=2.1*sm(2.5,3,k)*(1-sm(3.7,4.3,k));cam.up.copy(UP);cam.lookAt(look);cam.rotateZ(c[3]+.02*Math.sin(k*18.85));
  U.uC.value.copy(cam.position);dome.position.copy(cam.position);ground.position.set(0,0,cam.position.z-500);
  for(const q of CL){const far=q.userData.far;if(far){q.position.set(cam.position.x+far[0],far[1]+cam.position.y*.55,cam.position.z+far[2])}const d=q.position.distanceTo(cam.position);q.material.opacity=far?.97:sm(5,28,d)*.97*(1-sm(420,700,d));q.material.color.copy(ct);q.visible=q.material.opacity>.01}
  shadow.visible=p.y<40;shadow.rotation.z=hero.rotation.y;shadow.position.set(p.x+p.y*.25,.9*(p.z>SEA?1:.08),p.z-p.y*.1);shadow.material.opacity=.42*(1-sm(6,30,p.y))*(1-n*.6);
  const so=sm(7.4,7.9,k)*(1-sm(9.1,9.5,k));spray.visible=so>0;spray.material.opacity=so*.85;sprS.forEach((q,i)=>{const u=(q[0]+k*2.2)%1;sprP.set([p.x+q[1]*(.5+u*3.6),.1+q[2]*2.6*4*u*(1-u),p.z+1+u*15],i*3)});sprG.attributes.position.needsUpdate=true;
  wind.forEach((m,i)=>{const q=wS[i];m.position.set(p.x+q[0],Math.max(.6,p.y+q[1]),p.z+20-((q[2]-k*SP*1.5)%70+70)%70*-1-45);m.material.opacity=.26*(1-n*.5)});
  for(const f of fire){const u=(k-f.t0)/1.35;f.m.visible=u>0&&u<1;if(f.m.visible){const g=1-Math.pow(1-u,3.2);f.m.scale.setScalar(f.r*g+.01);f.m.material.opacity=1-sm(.45,1,u);f.m.userData.y??=f.m.position.y;f.m.position.y=f.m.userData.y-7*u*u}}
  return k}
window.render=tau=>{const t=tau+.5;r.setRenderTarget(acc);r.setClearColor(0,1);r.clear();
  for(let i=0;i<SUB;i++){const k=pose(t+(i/SUB)*.55/30);cam.setViewOffset(W,H,[.25,-.25,.25,-.25][i%4],[.25,.25,-.25,-.25][i%4],W,H);cam.updateProjectionMatrix();cam.updateMatrixWorld();r.setRenderTarget(rt);r.setClearColor(0,1);r.clear();r.render(s,cam);qm.material=addM;r.setRenderTarget(acc);r.render(qs,qc)}
  const k=((t%DUR)+DUR)%DUR,v=hero.position.clone();v.y+=.8;v.project(cam);post.uniforms.hp.value.set(v.x*.5+.5,v.y*.5+.5);
  post.uniforms.wh.value=Math.max(sm(11.1,11.5,k),1-sm(.1,.5,k));qm.material=post;r.setRenderTarget(null);r.render(qs,qc);
  for(const e of document.querySelectorAll('[data-t]')){const[a,b]=e.dataset.t.split(',').map(Number);e.style.opacity=(a<0?1:sm(a,a+.3,tau))*(1-sm(b-.3,b,tau))}};
(async()=>{const tx=await Promise.all([...Array(7)].map((_,i)=>load(`c${i}.png`)));
  const add=(i,w,far)=>{const q=new T.Sprite(new T.SpriteMaterial({map:tx[i],transparent:true,depthWrite:false,fog:false,rotation:0}));q.scale.set(w,w*.8,1);if(far){q.userData.far=far;q.renderOrder=-5}s.add(q);CL.push(q);return q};
  for(let i=0;i<15;i++){const a=-1.5+i*.215,d=1500+R(0,400);add(i%3==1?5+i%2:i%5,R(520,900),[Math.sin(a)*d,R(90,210),-Math.cos(a)*d])}
  for(let i=0;i<7;i++){const a=1.9+i*.42;add(i%5,R(600,900),[Math.sin(a)*1700,120,-Math.cos(a)*1700])}
  const near=[];for(let i=0;i<88;i++){const z=R(-210,110),x=R(-130,130),y=R(38,112);near.push([x+Math.sign(x)*9,y,z,R(38,92),i%7])}for(let i=0;i<12;i++)near.push([R(-26,26),R(66,104),R(-110,-45),R(22,40),i%5]);
  for(const[x,y,z,w,i]of near)for(const o of[0,-LZ])add(i,w).position.set(x,y,z+o);
  await document.fonts.ready;window.ok=1})();
