from dip import D,E_
def path(k):
    u=0;r=[0]
    for i,d in enumerate(D): u+=3/d[k]; r.append(round(u*d[3]-3*(i+1),2))
    return r
A,B=path(0),path(1);LO=[int(d[0]==d[1]) for d in D]
print(A[-1],B[-1],'apr25',A[16],B[16],'min',min(A),sum(LO))
s=open('../nisa2/v.html').read();h=s[:s.index('function draw(t)')]
i=h.index('const PX=');j=h.index('const cl=')
h=h[:i]+f'const PX={list(range(37))},A={A},B={B},LO={LO};\nconst S=[0,3.2,6.4,18.2,22.4,26.6,30.6,33.6];\n'+h[j:]
h+=r'''
const halo=(x,y,s,t)=>`<g transform="translate(${x} ${y+Math.sin(t*4)*4*s}) scale(${s})"><ellipse cy="-402" rx="74" ry="19" fill="none" stroke="#fff" stroke-width="24"/><ellipse cy="-402" rx="74" ry="19" fill="none" stroke="#F4B400" stroke-width="13"/></g>`;
const god=(x,y,e,t,s,up=0)=>kid(x,y,PA,e,t,s,up)+halo(x,y,s,t);
const N1='毎月1日の人',N2='底値の神';
function draw(t){let i=0;while(i<6&&t>=S[i+1])i++;const u=t-S[i];let s='',c='',f1='オルカン（eMAXIS Slim 全世界株式）の基準価額で計算',f2='2024年1月〜2026年12月30日。過去の結果で、将来の成果を示すものではありません';
 const K=(d,l=.35)=>back(P(u,d,l));
 if(i==0){
  s+=split()+kid(270,1312,ME,'smile',t,1.4)+god(810,1312,'happy',t,1.4,1);
  s+=big(540,235,'毎月、底値で買えたら',90,INK)+big(540,425,'何万円トク？',158,HI,1+.06*Math.sin(Math.PI*P(u,.1,.4)));
  s+=`<g transform="translate(270 610) scale(${K(.3)})">${pill(0,20,N1,ME,420,62)}</g><g transform="translate(810 610) scale(${K(.5)})">${pill(0,20,N2,PA,360,66)}</g>`;
  c='新NISAの3年間で、くらべてみた'}
 else if(i==1){
  s+=split()+kid(270,1312,ME,'smile',t,1.1)+god(810,1312,'happy',t,1.1);
  s+=big(540,215,'どちらも、毎月3万円',88,INK,K(0))+pill(270,345,N1,ME,400,56)+pill(810,345,N2,PA,330,56);
  s+=big(270,460,'最初の営業日に買う',48,ME,K(.2))+big(810,460,'毎月いちばん安い日',48,OR,K(.4));
  ['10万円？','30万円？','50万円？'].forEach((m,n)=>{s+=tag(210+n*330,660,m,[HI,'#2FB36B','#7A55D6'][n],300,58,K(1+n*.3))});
  c=u<1?'3年間で、36回の買いもの':'3年後の差、あなたの予想は？';f1='「毎月1日」は、その月の最初の営業日'}
 else if(i==2){
  const hold=u>=4.4&&u<7.6,q=u<4.4?16*P(u,.2,4.2):u<7.6?16:16+20*P(u,7.6,3.7),a=gv(A,q),b=gv(B,q);
  const k2=io(P(u,7.6,2.4)),M=mix(11,47,k2),lo=mix(-7,-13,k2),Y=v=>1290-(v-lo)/(M-lo)*600,w=mix(18,36,k2),X=n=>60+n/w*735;
  s+='<rect width="1080" height="1360" fill="#CDEBFF"/>';
  for(let n=0;n<5;n++){const x=((n*300-t*60)%1500+1500)%1500-200;s+=`<g fill="#fff" opacity=".8" transform="translate(${x} ${640+(n*167)%300})"><ellipse rx="80" ry="26"/><circle cx="-20" cy="-20" r="34"/><circle cx="25" cy="-16" r="26"/></g>`}
  s+=`<rect y="${Y(0)}" width="1080" height="${1360-Y(0)}" fill="#FFB9AE"/><path d="M0 ${Y(0)}H1080" stroke="${HI}" stroke-width="5" stroke-dasharray="18 12"/>${txt(990,Y(0)+46,'赤字',38,HI)}`;
  const line=(p,col)=>{let d='';for(let n=0;n<=q&&n<37;n++)d+=(n?'L':'M')+X(n)+' '+Y(p[n]);d+='L'+X(q)+' '+Y(gv(p,q));return `<path d="${d}" fill="none" stroke="#fff" stroke-width="18" stroke-linejoin="round" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${col}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>`};
  s+=line(A,ME)+line(B,PA);
  const sl=p=>hold?0:cl((gv(p,Math.min(36,q+.4))-gv(p,Math.max(0,q-.4)))*-5,-22,22),x=X(q)+70,yg=Y(b)-92,yk=Y(a)+46;
  s+=plane(x,yk,ME,hold?'shock':'smile',t+1,sl(A))+plane(x,yg,PA,'happy',t,sl(B))+halo(x,yg+42,.44,t);
  const mm=Math.max(1,Math.min(36,Math.ceil(q-.001))),yr=2024+Math.floor((mm-1)/12),mo=(mm-1)%12+1;
  s+=big(540,230,hold?'2025年4月、急落':`${yr}年${mo}月`,hold?86:92,hold?HI:INK)+pill(270,355,N1,ME,400,54)+pill(810,355,N2,PA,330,54);
  s+=big(270,490,sg(a)+sml('万円'),118,a<0?HI:ME)+big(810,490,sg(b)+sml('万円'),118,b<0?HI:OR);
  if(hold)s+=u<6?tag(540,655,'神、急落の底で買えた！',PA,860,66,K(4.5,.3)):tag(540,655,'この月のトクは約6,500円',HI,900,64,K(6,.3));
  c=u<2.4?'神は毎月、いちばん安い日に買う':u<4.4?'あれ、ほとんど並んでる？':u<6?'3年でいちばん差がついた月は…':u<7.6?'いちばん得した月でも、これだけ':u<9.6?'そこから、2人とも上がっていく':'ずっと、ほぼ同じ高さ';f1=hold&&u>=6?'この月に買った3万円分の差（2026年12月30日時点）':'利益＝評価額 − 入れたお金（各月末）'}
 else if(i==3){
  s+=split()+kid(270,1312,ME,'happy',t,1.25,1)+god(810,1312,'shock',t,1.25);
  s+=big(540,220,'3年後の利益',98,INK,K(0))+pill(270,350,N1,ME,400,56)+pill(810,350,N2,PA,330,56);
  const k=out(P(u,.2,.9));s+=big(270,500,'+'+(32.4*k).toFixed(1)+sml('万円'),122,ME)+big(810,500,'+'+(36.1*k).toFixed(1)+sml('万円'),122,OR);
  s+=`<g transform="translate(540 670) scale(${K(1.35)})"><rect x="-460" y="-92" width="920" height="146" rx="73" fill="${YE}" stroke="${INK}" stroke-width="8"/>${txt(0,14,'差は、たった約3.7万円',78,INK)}</g>`;
  c=u<2.3?'元本はどちらも108万円':'1か月あたり、約1,000円の差'}
 else if(i==4){
  s+='<rect width="1080" height="1360" fill="#FFF3D6"/>'+big(540,215,'なぜ、差が小さい？',98,INK,K(0));
  for(let n=0;n<36;n++){const x=182+(n%12)*70,y=470+Math.floor(n/12)*190,on=LO[n]&&u>1.1+n*.022,p=on?1+.25*Math.sin(Math.PI*P(u,1.1+n*.022,.3)):1;s+=`<g transform="translate(${x} ${y}) scale(${p})"><rect x="-31" y="-44" width="62" height="88" rx="14" fill="${on?ME:'#fff'}" stroke="${on?'#1F4FC9':'#E3CE97'}" stroke-width="5"/>${txt(0,15,n%12+1,40,on?'#fff':'#B7A377')}</g>`}
  for(let n=0;n<3;n++)s+=txt(82,484+n*190,2024+n,38,INK);
  s+=`<g transform="translate(540 1060) scale(${K(2)})"><rect x="-470" y="-100" width="940" height="260" rx="44" fill="#fff" stroke="${ME}" stroke-width="9"/>${txt(0,-16,'36か月のうち10か月は',56,INK)}${txt(0,98,'最初の営業日が底値',88,ME)}</g>`;
  c=u<2.4?'青い月に、ヒミツがある':'底値でも、平均2.5%安いだけ';f1='2.5%は、その月の最初の営業日の価格とくらべた平均'}
 else if(i==5){
  s+=split('#E4ECFF','#E4ECFF','#B9C9F0','#B9C9F0').replace('<rect x="536" width="8" height="1360" fill="#fff"/>','')+big(540,215,'底値は、あとで分かる',92,HI,K(0));
  const R=[['毎月の底値で',36.1,PA],['毎月1日に',32.4,ME],['毎月の最高値で',27.8,'#8C90A6']];
  R.forEach(([m,v,col],n)=>{const y=400+n*200,k=out(P(u,.3+n*.3,.7));s+=`<text x="90" y="${y-28}" font-size="48" fill="${INK}">${m}買った人</text><rect x="90" y="${y}" width="${v/36.1*600*k}" height="86" rx="20" fill="${col}"/><text x="${110+v/36.1*600*k}" y="${y+64}" font-size="62" fill="${INK}">+${(v*k).toFixed(1)}万円</text>`});
  s+=kid(290,1312,ME,'smile',t,.72)+god(790,1312,'smile',t,.72);
  c=u<2.2?'毎月、最高値で買ってもプラスだった':'ただし、いつもこうなるとは限らない';f1='値動きが激しい時期は、差がもっと開くこともあります';f2='元本108万円に対する利益。過去の結果で、元本割れの可能性もあります'}
 else{
  s+=split()+kid(270,1312,ME,'happy',t,1.4,1)+god(810,1312,'happy',t,1.4,1);
  s+=big(540,270,'あなたは',100,INK,K(0))+big(540,465,'どっち派？',172,HI,K(.15))+`<g transform="translate(270 620)">${pill(0,20,'ほったらかし',ME,440,62)}</g><g transform="translate(810 620)">${pill(0,20,'安い日をねらう',PA,470,58)}</g>`;
  c='予想は当たった？コメントで教えて！';f1='過去の結果です。投資の判断はご自身でお願いします';f2='特定の商品や買い方をすすめるものではありません'}
 s+=`<rect y="1360" width="1080" height="560" fill="${INK}"/>`+txt(540,1448,c,Math.min(66,980/c.length*1.02),'#fff')+txt(540,1508,f1,33,YE)+txt(540,1554,f2,Math.min(28,1010/f2.length*1.05),'#C9CDE2','style="font-weight:500"');
 document.getElementById('s').innerHTML=s}
draw(0)
</script>'''
open('o.html','w').write(h)
