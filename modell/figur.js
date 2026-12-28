/* 3D-Figur: Körper aus figur-modell.js, Bewegung über Gelenke, Zeichnen mit WebGL2. Kein Fremdcode.
   Achsen: x = seitlich (links +), y = oben, z = vorn. Längen in Metern, Boden bei y = 0. */
(()=>{
const K=window.KOERPER,POSEN=window.POSEN;if(!K)return;
/* ---------- Vektoren und Drehungen (Matrix = 3 Spalten) ---------- */
const add=(a,b,f=1)=>[a[0]+b[0]*f,a[1]+b[1]*f,a[2]+b[2]*f],sub=(a,b)=>add(a,b,-1),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],len=a=>Math.hypot(...a);
const nrm=a=>{const l=len(a)||1;return[a[0]/l,a[1]/l,a[2]/l]},cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],lerp=(a,b,u)=>a.map((x,i)=>x+(b[i]-x)*u),mul=(a,f)=>a.map(x=>x*f);
const app=(R,v)=>add(add(mul(R[0],v[0]),R[1],v[1]),R[2],v[2]),mm=(A,B)=>B.map(c=>app(A,c)),tr=A=>[0,1,2].map(i=>[A[0][i],A[1][i],A[2][i]]);
const rad=Math.PI/180,rx=w=>{const c=Math.cos(w*rad),s=Math.sin(w*rad);return[[1,0,0],[0,c,s],[0,-s,c]]},ry=w=>{const c=Math.cos(w*rad),s=Math.sin(w*rad);return[[c,0,-s],[0,1,0],[s,0,c]]};
const basis=(d,s)=>{d=nrm(d);s=nrm(add(s,d,-dot(s,d)));return[d,s,cross(d,s)]},von=(d0,s0,d1,s1)=>mm(basis(d1,s1),tr(basis(d0,s0)));
const quat=R=>{const[[a,b,c],[d,e,f],[g,h,i]]=R,t=a+e+i;let q;if(t>0){const s=2*Math.sqrt(t+1);q=[s/4,(f-h)/s,(g-c)/s,(b-d)/s]}else if(a>e&&a>i){const s=2*Math.sqrt(1+a-e-i);q=[(f-h)/s,s/4,(d+b)/s,(g+c)/s]}else if(e>i){const s=2*Math.sqrt(1+e-a-i);q=[(g-c)/s,(d+b)/s,s/4,(h+f)/s]}else{const s=2*Math.sqrt(1+i-a-e);q=[(b-d)/s,(g+c)/s,(h+f)/s,s/4]}return q};
const mat=q=>{const l=Math.hypot(...q),[w,x,y,z]=q.map(v=>v/l);return[[1-2*(y*y+z*z),2*(x*y+w*z),2*(x*z-w*y)],[2*(x*y-w*z),1-2*(x*x+z*z),2*(y*z+w*x)],[2*(x*z+w*y),2*(y*z-w*x),1-2*(x*x+y*y)]]};
const slerp=(A,B,u)=>{const a=quat(A);let b=quat(B),d=a.reduce((s,x,i)=>s+x*b[i],0);if(d<0){b=b.map(x=>-x);d=-d}if(d>.9995)return mat(a.map((x,i)=>x+(b[i]-x)*u));const w=Math.acos(d),s=Math.sin(w);return mat(a.map((x,i)=>(x*Math.sin((1-u)*w)+b[i]*Math.sin(u*w))/s))};
const kurz=(a,b)=>{a=nrm(a);b=nrm(b);const v=cross(a,b),c=dot(a,b);if(c<-.9999)return rx(180);const k=1/(1+c);return mat([1+c,...v])},EINS=[[1,0,0],[0,1,0],[0,0,1]];
const dirMix=(a,b,u)=>app(slerp(EINS,kurz(a,b),u),nrm(a));

/* ---------- Skelett ---------- */
/* Abstand vom Handgelenk zum Griff: bei der flachen Hand zwischen den Fingern, bei der Faust dort, wo sich die Finger schließen, HOHL zur Handfläche hin und SEIT entlang der Stange. Die Werte misst modell/faust.py */
const J=K.gelenke,HOHL=.0364,SEIT=-.0072,L={};for(const s of'LR'){L['oa'+s]=len(sub(J['ua'+s],J['oa'+s]));L['ua'+s]=len(sub(J['hand'+s],J['ua'+s]));L['os'+s]=len(sub(J['us'+s],J['os'+s]));L['us'+s]=len(sub(J['fuss'+s],J['us'+s]))}
const zwei=(S,T,a,b,pol)=>{const v=sub(T,S),d=Math.min(len(v),(a+b)*.9985),x=nrm(v),c=(a*a+d*d-b*b)/(2*d),h=Math.sqrt(Math.max(0,a*a-c*c)),p=nrm(add(pol,x,-dot(pol,x)));return{m:add(add(S,x,c),p,h),e:add(S,x,d)}};
/* Stellung aus posen.js: u = 0 ist Start, u = 1 Ende. L und R überschreiben Angaben für eine Seite */
/* Haltung zwischen A und B, t von 0 bis 1. Fehlt eine Angabe auf einer Seite, gilt die der anderen, bei Winkeln 0 */
function misch(A,B,t){const W=['n','r','k','ro','w','hub','fp','hx','aus','zh'],o={};
 const z=(a,b,k)=>{if(W.includes(k)){a??=0;b??=0}return a==null?b:b==null?a:typeof a=='number'&&typeof b=='number'?a+(b-a)*t:Array.isArray(a)&&Array.isArray(b)?a.map((x,i)=>x+(b[i]-x)*t):a};
 for(const k of new Set([...Object.keys(A),...Object.keys(B)]))if(k!='L'&&k!='R')o[k]=z(A[k],B[k],k);
 for(const s of'LR')if(A[s]||B[s]){o[s]={};for(const k of new Set([...Object.keys(A[s]||{}),...Object.keys(B[s]||{})]))o[s][k]=z(A[s]?.[k]??A[k],B[s]?.[k]??B[k],k)}
 return o}
/* u = Name der Haltung. m ohne eigene Angaben liegt in der Mitte zwischen a und b */
function stellung(P,u='a'){const A=P[u]||(u=='m'?misch(P.a,P.b,.5):P.a),w=(s,k,d)=>A[s]&&k in A[s]?A[s][k]:A[k]??d,q={},R={};
 const n=A.n||0,r=A.r||0,k=A.k||0,W=ry(A.w||0),dr=x=>mm(W,mm(rx(n),mm(ry(A.ro||0),rx(x))));q.becken=[A.hx||0,...A.h];
 R.becken=dr(0);R.bauch=dr(r*.5);R.brust=dr(r);R.hals=dr(r+k*.5);R.kopf=dr(r+k);
 const kette=(c,p)=>q[c]=add(q[p],app(R[p],sub(J[c],J[p])));kette('bauch','becken');kette('brust','bauch');kette('hals','brust');kette('kopf','hals');q.scheitel=add(q.kopf,app(R.kopf,sub(J.scheitel,J.kopf)));
 let last=A.auf&&A.auf!='hand'?add(q.brust,app(R.brust,sub(A.auf,J.brust))):A.schoss?add(q.becken,app(R.becken,sub(A.schoss,J.becken))):null,hz=[];
 const GRIFF=.085,innen=(f,q,m)=>P.offen?[0,0,0]:add(mul(nrm(cross(f,q)),-m*HOHL),nrm(add(q,f,-dot(q,f))),SEIT),
  /* Das Handgelenk gleicht aus, damit die Stange nicht mit dem Unterarm kippt: bis 25° */
  gerade=(f,q)=>{if(P.offen)return f;const z=add(f,nrm(q),-dot(f,nrm(q)));if(len(z)<.1)return f;const g=nrm(z),w=Math.acos(Math.min(1,dot(f,g))),r=Math.PI/180*25;return w<=r?g:nrm(add(mul(f,Math.sin(w-r)),g,Math.sin(r)))};
 for(const s of'LR'){const m=s=='L'?1:-1,sp=v=>[v[0]*m,v[1],v[2]],sch='schulter'+s,oa='oa'+s,ua='ua'+s,ha='hand'+s;
  /* Gilt für diese Seite ein Ziel (g, gx) oder eine Richtung (oa, ua)? */
  const X=A[s]||{},ziel=X.g?true:X.oa?false:!!(A.g||A.gx!=null),rel=v=>w(s,'rel')?app(R.brust,sp(v)):sp(v),hf=w(s,'hf'),pol=w(s,'e',[1,-1,-.3]),offen=hf&&ziel,hq=w(s,'hq'),quer0=hq?rel(hq):{ob:[m,0,0],un:[-m,0,0],ne:[0,0,-1],st:[0,-1,0]}[w(s,'hand')||P.hand||'ob'],
   qr=f=>P.sz?add(quer0,nrm([0,f[2],-f[1]]),-.44):quer0; /* SZ-Stange: Griff quer zum Unterarm geneigt */let weg=[0,0,0]; /* weg = vom Unterarm zum Hohlraum der Faust */
  q[sch]=add(q.brust,app(R.brust,add(sub(J[sch],J.brust),[0,A.hub||0,0])));R[sch]=R.brust;const d0=nrm(sub(J[ua],J[oa])),f0=nrm(sub(J[ha],J[ua])),ach0=nrm(cross(d0,f0));let E,H,d,f;
  for(let i=0;i<6;i++){q[oa]=add(q[sch],app(R[sch],sub(J[oa],J[sch])));
   if(!ziel){d=nrm(rel(w(s,'oa')));f=nrm(rel(w(s,'ua')));E=add(q[oa],d,L[oa]);H=add(E,f,L[ua])}
   else{const G=sub(last&&A.gx!=null?[A.gx*m,last[1],last[2]]:sp(w(s,'g')),weg),t=zwei(q[oa],G,L[oa],L[ua]+(offen?0:GRIFF),sp(pol));E=t.m;d=nrm(sub(E,q[oa]));f=nrm(sub(t.e,E));H=add(E,f,L[ua]);if(!offen){const quer=qr(f),g=gerade(f,quer);weg=add(mul(add(g,f,-1),GRIFF),innen(g,quer,m))}}
   R[sch]=mm(slerp(EINS,kurz(app(R.brust,d0),d),.24),R.brust)}
  let ach=cross(d,f);if(len(ach)<.12){const v=!ziel?cross(d,add(f,R.brust[2],.5)):cross(d,sub(d,nrm(sp(pol))));ach=add(ach,nrm(v),.12-len(ach))}
  q[ua]=E;q[ha]=H;const voll=von(d0,ach0,d,ach),mini=mm(kurz(app(R[sch],d0),d),R[sch]);R['oa1'+s]=slerp(mini,voll,.45);R['oa2'+s]=voll;
  const quer=qr(f),F2=hf?nrm(rel(hf)):gerade(f,quer),hr=von(f0,J['quer'+s],f,quer);R['ua1'+s]=slerp(von(f0,ach0,f,ach),hr,.25);R['ua2'+s]=slerp(von(f0,ach0,f,ach),hr,.7);R[ha]=von(f0,J['quer'+s],F2,quer);
  hz.push({p:add(add(H,F2,GRIFF),innen(F2,quer,m)),q:nrm(add(quer,F2,-dot(quer,F2))),f:F2});
  /* Bein */
  const os='os'+s,us='us'+s,fu='fuss'+s;q[os]=add(q.becken,app(R.becken,sub(J[os],J.becken)));
  const F=w(s,'frel')?add(q.becken,sp(w(s,'frel'))):sp(w(s,'f')),b=zwei(q[os],F,L[os],L[us],sp(w(s,'kn',[.1,0,1])));q[us]=b.m;q[fu]=b.e;
  const o0=nrm(sub(J[us],J[os])),u0=nrm(sub(J[fu],J[us])),o1=nrm(sub(b.m,q[os])),u1=nrm(sub(b.e,b.m)),kn=nrm(sp(w(s,'kn',[.1,0,1]))),X2=nrm(sub(b.e,q[os])),so=nrm(cross(x3(kn,X2),X2)); /* Knieachse: senkrecht zu Ober- und Unterschenkel */
  R['os2'+s]=von(o0,[1,0,0],o1,so);R['os1'+s]=slerp(mm(kurz(app(R.becken,o0),o1),R.becken),R['os2'+s],.5);R['us1'+s]=R['us2'+s]=von(u0,[1,0,0],u1,so);
  /* Fuß: am = folgt dem Schienbein, fk = folgt dem Becken, sonst flach am Boden. fp = Spitze nach unten, zh = Zehen dagegen angehoben */
  const fp=w(s,'fp',0),aus=w(s,'aus',P.aus||0)*m,fuss=x=>w(s,'fk')?mm(R.becken,rx(x)):w(s,'am')||w(s,'frel')?mm(R['us2'+s],rx(x)):mm(ry(aus),rx(x));
  R[fu]=fuss(fp);R['zehen'+s]=fuss(fp-w(s,'zh',0));q['zehen'+s]=add(q[fu],app(R[fu],sub(J['zehen'+s],J[fu])))}
 /* auf:'hand' = die Stange liegt in den nach oben gedrehten Handflächen, passt so zu jeder Figur */
 if(A.auf=='hand'){last=mul(add(hz[0].p,hz[1].p),.5);last[0]=0}
 return{q,R,hz,last,A}}
/* Knierichtung senkrecht zum Knochen */
const x3=(k,d)=>nrm(add(k,d,-dot(k,d)));
const ORT={becken:'becken',bauch:'bauch',brust:'brust',hals:'hals',kopf:'kopf'};for(const s of'LR')Object.assign(ORT,{['schulter'+s]:'schulter'+s,['oa1'+s]:'oa'+s,['oa2'+s]:'oa'+s,['ua1'+s]:'ua'+s,['ua2'+s]:'ua'+s,['hand'+s]:'hand'+s,['os1'+s]:'os'+s,['os2'+s]:'os'+s,['us1'+s]:'us'+s,['us2'+s]:'us'+s,['fuss'+s]:'fuss'+s,['zehen'+s]:'zehen'+s});
function matrizen(st){const o=new Float32Array(KN.length*12);KN.forEach((n,i)=>{const h=HALB[n],k=h?h[1]:n,R=h?slerp(st.R[h[0]],st.R[k],.5):st.R[k],p=J[ORT[k]],t=sub(st.q[ORT[k]],app(R,p));for(let r=0;r<3;r++)o.set([R[0][r],R[1][r],R[2][r],t[r]],i*12+r*4)});return o}

/* ---------- Netz und Bilder aus dem Modell ---------- */
const roh=s=>Uint8Array.from(atob(s),c=>c.charCodeAt()).buffer;let NETZ;
/* Hand- und Sprunggelenk knicken weit ab. Dazwischen liegt je ein halb gedrehter Knochen, sonst wird die Haut im Knick flach */
const HALB={};for(const s of'LR'){HALB['handH'+s]=['ua2'+s,'hand'+s];HALB['fussH'+s]=['us2'+s,'fuss'+s]}
const KN=[...K.knochen,...Object.keys(HALB)];
function zwischen(BI,BW){for(const[m,[,ziel]]of Object.entries(HALB)){const z=KN.indexOf(ziel),mi=KN.indexOf(m);for(let i=0;i<BI.length;i+=4){let k=-1,S=0;for(let j=0;j<4;j++){S+=BW[i+j];if(BW[i+j]&&BI[i+j]==z)k=j}
  if(k<0||BW[i+k]>=S||[0,1,2,3].some(j=>BW[i+j]&&K.knochen[BI[i+j]].startsWith('zehen')))continue;const h=BW[i+k]/S,o=[0,1,2,3].filter(j=>j!=k&&BW[i+j]);if(h<=.5){const f=(1-2*h)/(1-h);for(const j of o)BW[i+j]=Math.round(BW[i+j]*f);BI[i+k]=mi;BW[i+k]=Math.round(2*h*S)}else{for(const j of o)BW[i+j]=0;BI[i+o[0]]=mi;BW[i+o[0]]=Math.round(2*(1-h)*S);BW[i+k]=Math.round((2*h-1)*S)}}}
 return{BI,BW}}
function netz(){if(NETZ)return NETZ;const p=new Int16Array(roh(K.pos)),q=new Int8Array(roh(K.nor)),n=K.n,P=new Float32Array(n*3),NO=new Int8Array(n*4),uv=new Uint16Array(roh(K.uv));for(let i=0;i<n;i++)for(let d=0;d<3;d++){P[i*3+d]=p[i*3+d]/32767*K.skala;NO[i*4+d]=q[i*3+d]}
 return NETZ={P,NO,uv,...zwischen(new Uint8Array(roh(K.bi)),new Uint8Array(roh(K.bw))),I:new Uint16Array(roh(K.drei))}}
/* richtung: Oberfläche mit Fasern. flaeche: Furchen, Schatten, Ton von Haar und Augen. muskel: Nummer je Bildpunkt */
let BILDER=null,NR;{const B={};let n=3;for(const[k,t]of[['richtung','jpeg'],['flaeche','jpeg'],['muskel','webp']]){const b=new Image;b.onload=()=>{B[k]=b;if(!--n){const c=document.createElement('canvas'),h=1024;c.width=c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.imageSmoothingEnabled=false;x.drawImage(b,0,0,h,h);const d=x.getImageData(0,0,h,h).data;NR=new Uint8Array(h*h);for(let i=0;i<NR.length;i++)NR[i]=d[i*4];BILDER=B}};b.onerror=console.error;b.src=`data:image/${t};base64,`+K[k]}}
function norm(P,I){const o=new Float32Array(P.length);for(let t=0;t<I.length;t+=3){const[a,b,c]=[I[t]*3,I[t+1]*3,I[t+2]*3],u=[0,1,2].map(d=>P[b+d]-P[a+d]),v=[0,1,2].map(d=>P[c+d]-P[a+d]),x=cross(u,v);for(const i of[a,b,c])for(let d=0;d<3;d++)o[i+d]+=x[d]}for(let i=0;i<o.length;i+=3){const l=Math.hypot(o[i],o[i+1],o[i+2])||1;o[i]/=l;o[i+1]/=l;o[i+2]/=l}return o}
/* ---------- Geräte: Drehkörper um die x-Achse und Quader mit runden Kanten ---------- */
function koerper(){const P=[],I=[],C=[];const g={
 dreh(M,prof,far,n=36){for(let k=0;k<prof.length-1;k++){const b=P.length/3;for(let i=0;i<=n;i++)for(const[x,r]of[prof[k],prof[k+1]]){const w=i/n*2*Math.PI;P.push(...M([x,r*Math.cos(w),r*Math.sin(w)]));C.push(...far)}for(let i=0;i<n;i++){const a=b+i*2;I.push(a,a+2,a+1,a+1,a+2,a+3)}}},
 quader(M,h,far,r=.02){const n=6,sg=(v,h)=>Math.sign(v)*Math.max(0,h-r);for(let s=0;s<6;s++){const b=P.length/3,ax=s>>1,vz=s&1?1:-1;for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){const t=k=>k==0?-1:k==n?1:k==1?-.999:k==n-1?.999:(k/n*2-1)*.99,p=[0,0,0];p[ax]=vz;p[(ax+1)%3]=t(i);p[(ax+2)%3]=t(j);const e=[0,1,2].map(d=>Math.abs(p[d])==1&&d!=ax?p[d]*h[d]:p[d]*(d==ax?h[d]:Math.max(0,h[d]-r))),in_=[0,1,2].map(d=>Math.max(-h[d]+r,Math.min(h[d]-r,e[d]))),q=nrm(sub(e,in_));P.push(...M(add(in_,q,r)));C.push(...far)}for(let i=0;i<n;i++)for(let j=0;j<n;j++){const a=b+i*(n+1)+j,c=a+n+1;I.push(a,c,a+1,a+1,c,c+1)}}},
 fertig(){const p=new Float32Array(P),i=new Uint32Array(I);return{P:p,I:i,NO:norm(p,i),C:new Float32Array(C)}}};return g}
const STAHL=[.17,.18,.19,.5],GUMMI=[.10,.12,.135,.25],POLSTER=[.11,.12,.13,.2],RAHMEN=[.74,.75,.76,.25],HELL=[.93,.93,.94,.1];
const scheibe=(x,r,d)=>{const s=Math.sign(x);return[[x-s*d,.0],[x-s*d,r*.93],[x-s*d*.6,r],[x+s*d*.6,r],[x+s*d,r*.93],[x+s*d,r*.72],[x+s*d*.55,r*.70],[x+s*d*.55,r*.30],[x+s*d*1.1,r*.27],[x+s*d*1.1,0]]};
/* Werkzeug für die Geräte in posen.js */
function geraete(P,st){const g=koerper(),fl=(a,b)=>{const d=sub(b,a);return basis(d,Math.abs(nrm(d)[1])>.9?[1,0,0]:[0,1,0])};
 const T={...st,un:P.hand=='un',add,sub,mul,nrm,cross,lerp,app,rx,K,J,STAHL,GUMMI,POLSTER,RAHMEN,HELL,mitte:mul(add(st.hz[0].p,st.hz[1].p),.5),
  profil(c,achse,prof,far,n=28){const b=basis(achse,Math.abs(nrm(achse)[1])>.9?[1,0,0]:[0,1,0]);g.dreh(v=>add(c,app(b,v)),prof,far,n)},
  stab(a,b,r=.02,far=RAHMEN){const l=len(sub(b,a));T.profil(a,sub(b,a),[[0,0],[0,r],[l,r],[l,0]],far,18)},
  quader(c,h,far=RAHMEN,neig=0,r=.008,gier=0){const M=mm(ry(gier),rx(neig));g.quader(v=>add(c,app(M,v)),h,far,Math.min(r,...h.map(x=>x*.95)))},
  scheibe(c,achse,r=.225,d=.026){T.profil(c,achse,scheibe(1,r,d).map(([x,y])=>[x-1,y]),GUMMI,56);T.profil(c,mul(achse,-1),scheibe(1,r,d).map(([x,y])=>[x-1,y]),GUMMI,56)},
  kugel(c,r,far=GUMMI){T.profil(c,[1,0,0],Array.from({length:19},(_,i)=>{const w=i/18*Math.PI;return[-r*Math.cos(w),r*Math.sin(w)]}),far,40)},
  seil(a,b){T.stab(a,b,.006,STAHL)},beide(f){f(1);f(-1)}};
 for(const f of[...(P.ger||[]),...(st.A.ger||[])])f(T);return g.fertig()}

/* ---------- WebGL ---------- */
const VS=`#version 300 es
layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec4 bi;layout(location=3)in vec4 bw;layout(location=4)in vec2 uv;layout(location=6)in vec4 far;
uniform mat4 vp,lp;uniform vec4 B[${KN.length*3}];uniform int art;uniform vec3 schatten;out vec3 N,W,L;out vec2 st;out vec4 fa;out mat3 D;
void main(){vec4 q=vec4(p,1.);vec3 w=p,m=n;D=mat3(1.);if(art>0){vec4 r0=vec4(0),r1=r0,r2=r0;float s=bw.x+bw.y+bw.z+bw.w;for(int i=0;i<4;i++){int b=int(bi[i]+.5)*3;float g=bw[i]/s;r0+=g*B[b];r1+=g*B[b+1];r2+=g*B[b+2];}w=vec3(dot(r0,q),dot(r1,q),dot(r2,q));D=transpose(mat3(r0.xyz,r1.xyz,r2.xyz));m=D*n;}
if(schatten.y>0.)w=vec3(w.x-schatten.x*w.y,.001,w.z-schatten.z*w.y);N=m;W=w;st=uv;fa=far;L=(lp*vec4(w+normalize(m)*.004,1.)).xyz*.5+.5;gl_Position=vp*vec4(w,1.);}`;
const FS=`#version 300 es
precision highp float;precision highp int;precision highp sampler2DShadow;in vec3 N,W,L;in vec2 st;in vec4 fa;in mat3 D;uniform int art,tiefe,modus;uniform vec3 auge,haut,rot,rot2,rot3,schatten,licht;uniform float hell;uniform sampler2D ri,fl,mu;uniform sampler2DShadow sk;out vec4 o;
void main(){if(tiefe==1){o=vec4(1);return;}
if(schatten.y>0.){float d=length(W.xz-vec2(0.,-.1));o=vec4(0,0,0,.20*smoothstep(1.7,.3,d));return;}
vec3 n=normalize(N),v=normalize(auge-W),r=normalize(cross(vec3(0,1,0),v));vec3 c;float gl,rau,ao=1.,fu=1.;
if(art==0){c=fa.rgb;gl=fa.a;rau=70.;if(dot(n,v)<0.)n=-n;}
else{vec3 f=texture(fl,st).rgb,a=texture(mu,st).rgb;n=normalize(D*(texture(ri,st).rgb*2.-1.));if(modus==2){o=vec4(a.r,0.,0.,1.);return;}fu=f.r;float t=f.b/.95,x=smoothstep(.3,.7,a.r),y=smoothstep(.3,.7,a.g),z=smoothstep(.3,.7,a.b);
 ao=f.g;c=mix(haut*t,mix(mix(rot3,rot2,y),rot,x),max(max(x,y),z));gl=.10*min(t,1.);rau=22.;
 c*=mix(.55,1.,smoothstep(0.,.5,max(0.,dot(n,v))));}
/* Schatten: neun weiche Proben */
float sh=0.;if(L.x>0.&&L.x<1.&&L.y>0.&&L.y<1.){for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)sh+=texture(sk,vec3(L.xy+vec2(i,j)*1.3/1536.,L.z-.0030));sh/=9.;}else sh=1.;
float k=art==0?1.:mix(.45,1.,smoothstep(.0,.75,ao))*fu;vec3 l2=normalize(v*.3-r*1.1+vec3(0,.25,0));
float d1=max(0.,dot(n,licht))*mix(.35,1.,sh),d2=max(0.,dot(n,l2)),hm=n.y*.5+.5;
vec3 col=c*(mix(vec3(.27),vec3(.46),hm)*k+d1*vec3(1.,.985,.965)*.56*mix(.5,1.,k)+d2*.14*k);
col+=gl*pow(max(0.,dot(n,normalize(licht+v))),rau)*sh*k;
col*=smoothstep(-.05,.28,W.y)*.18+.82;o=vec4(pow(clamp(col*hell,0.,1.),vec3(1./1.12)),1.);}`;
const persp=(f,s,n,w)=>{const t=1/Math.tan(f/2);return[t/s,0,0,0,0,t,0,0,0,0,(w+n)/(n-w),-1,0,0,2*w*n/(n-w),0]},m4=(a,b)=>{const o=Array(16).fill(0);for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)o[j*4+i]+=a[k*4+i]*b[j*4+k];return o};
function neu(cv){const gl=cv.getContext('webgl2',{antialias:true,stencil:true,alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:false});if(!gl)return null;
 const pr=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,FS]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(pr,h)}gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pr));gl.useProgram(pr);
 const U=k=>gl.getUniformLocation(pr,k),u=Object.fromEntries(['vp','lp','B','art','tiefe','modus','schatten','licht','auge','haut','rot','rot2','rot3','hell','ri','fl','mu','sk'].map(k=>[k,U(k)])),Z=netz();
 const puffer=(ziel,d,nutz=gl.STATIC_DRAW)=>{const b=gl.createBuffer();gl.bindBuffer(ziel,b);gl.bufferData(ziel,d,nutz);return b},attr=(i,n,t=gl.FLOAT,no=false)=>{gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,t,no,0,0)};
 const va=gl.createVertexArray();gl.bindVertexArray(va);puffer(gl.ARRAY_BUFFER,Z.P);attr(0,3);puffer(gl.ARRAY_BUFFER,Z.NO);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,3,gl.BYTE,true,4,0);puffer(gl.ARRAY_BUFFER,Z.BI);attr(2,4,gl.UNSIGNED_BYTE);puffer(gl.ARRAY_BUFFER,Z.BW);attr(3,4,gl.UNSIGNED_BYTE,true);puffer(gl.ARRAY_BUFFER,Z.uv);attr(4,2,gl.UNSIGNED_SHORT,true);puffer(gl.ELEMENT_ARRAY_BUFFER,Z.I);
 const vg=gl.createVertexArray();gl.bindVertexArray(vg);const gp=puffer(gl.ARRAY_BUFFER,new Float32Array(3),gl.DYNAMIC_DRAW);attr(0,3);const gn=puffer(gl.ARRAY_BUFFER,new Float32Array(3),gl.DYNAMIC_DRAW);attr(1,3);const gc=puffer(gl.ARRAY_BUFFER,new Float32Array(4),gl.DYNAMIC_DRAW);attr(6,4);const gi=puffer(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(3),gl.DYNAMIC_DRAW);gl.bindVertexArray(null);
 /* Bilder: 0 = Richtung, 1 = Schattenbild, 2 = Fläche, 3 = beteiligte Muskeln (je Übung neu) */
 gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);const an=gl.getExtension('EXT_texture_filter_anisotropic'),tex=(e,q)=>{gl.activeTexture(gl.TEXTURE0+e);const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);if(an)gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,4);if(q){gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB8,gl.RGB,gl.UNSIGNED_BYTE,q);gl.generateMipmap(gl.TEXTURE_2D)}return x};
 tex(0,BILDER.richtung);tex(2,BILDER.flaeche);tex(3);gl.uniform1i(u.ri,0);gl.uniform1i(u.sk,1);gl.uniform1i(u.fl,2);gl.uniform1i(u.mu,3);
 /* Schattenbild aus Sicht des Lichts */
 const SG=1536,stx=gl.createTexture(),sfb=gl.createFramebuffer();gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,stx);gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,SG,SG);for(const[k,w]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE]])gl.texParameteri(gl.TEXTURE_2D,k,w);
 gl.bindFramebuffer(gl.FRAMEBUFFER,sfb);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,stx,0);gl.drawBuffers([gl.NONE]);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.activeTexture(gl.TEXTURE0);
 let P,mitte,gross,gier=0,neig=0;const farbe=s=>{const c=document.createElement('canvas').getContext('2d');c.fillStyle=s;c.fillRect(0,0,1,1);return[...c.getImageData(0,0,1,1).data].slice(0,3).map(x=>x/255)};
 return{uebung(id,hp,un,dr=[]){P=POSEN[id];if(!P)return false;gl.useProgram(pr);const ak=new Uint8Array(NR.length*4),ton=Array.from({length:64},(_,i)=>{const m=K.muskeln[i];return hp.includes(m)?3:un.includes(m)?2:dr.includes(m)?1:0});for(let i=0;i<NR.length;i++){const w=ton[NR[i]&63];ak[i*4]=w==3?255:0;ak[i*4+1]=w>1?255:0;ak[i*4+2]=w?255:0;ak[i*4+3]=255}gl.activeTexture(gl.TEXTURE3);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,1024,1024,0,gl.RGBA,gl.UNSIGNED_BYTE,ak);gl.generateMipmap(gl.TEXTURE_2D);[gier,neig]=P.cam;
   const pk=[];for(const t of new Set(P.zeig.map(x=>x[0]))){const s=stellung(P,t),g=geraete(P,s);pk.push(...Object.values(s.q),...s.hz.map(h=>h.p));for(let i=0;i<g.P.length;i+=15)pk.push([g.P[i],g.P[i+1],g.P[i+2]])}
   const lo=[0,1,2].map(d=>Math.min(...pk.map(p=>p[d]))),hi=[0,1,2].map(d=>Math.max(...pk.map(p=>p[d])));mitte=mul(add(lo,hi),.5);gross={lo,hi,pk};return true},
  dreh(dx,dy){gier-=dx;neig=Math.max(-10,Math.min(60,neig+dy))},winkel:()=>[gier,neig],
  bild(t,far={}){if(!P)return;const b=cv.width,h=cv.height,g=gier*rad,e=neig*rad,ri=[Math.sin(g)*Math.cos(e),Math.sin(e),Math.cos(g)*Math.cos(e)],re=[Math.cos(g),0,-Math.sin(g)],ob=cross(ri,re),fov=24*rad;
   /* Abstand so, dass die ganze Bewegung ins Bild passt */
   let a=0;const ty=Math.tan(fov/2),tx=ty*b/h;for(const p of gross.pk){const q=sub(p,mitte),tiefe=dot(q,ri);a=Math.max(a,tiefe+(Math.abs(dot(q,re))+.07)/tx,tiefe+(Math.abs(dot(q,ob))+.10)/ty)}
   const au=add(mitte,ri,a),V=[re[0],ob[0],ri[0],0,re[1],ob[1],ri[1],0,re[2],ob[2],ri[2],0,-dot(re,au),-dot(ob,au),-dot(ri,au),1],st=stellung(P,t),G=geraete(P,st);
   gl.useProgram(pr);gl.uniform4fv(u.B,matrizen(st));gl.uniform3fv(u.auge,au);const li=nrm(add(add(mul(ri,.55),re,.75),[0,1.05,0])),vp=new Float32Array(m4(persp(fov,b/h,.1,30),V));gl.uniform3fv(u.licht,li);
   /* Licht: rechtwinkliger Blick auf die ganze Figur */
   const lx=nrm(cross([0,1,0],li)),ly=cross(li,lx),g_=1.25,LP=new Float32Array([lx[0]/g_,ly[0]/g_,-li[0]/3,0,lx[1]/g_,ly[1]/g_,-li[1]/3,0,lx[2]/g_,ly[2]/g_,-li[2]/3,0,-dot(lx,mitte)/g_,-dot(ly,mitte)/g_,dot(li,mitte)/3,1]);gl.uniformMatrix4fv(u.lp,false,LP);
   gl.bindVertexArray(vg);for(const[bf,d]of[[gp,G.P],[gn,G.NO],[gc,G.C]]){gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW)}gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gi);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,G.I,gl.DYNAMIC_DRAW);
   gl.uniform3fv(u.haut,far.haut||[1.,1.,1.]);gl.uniform3fv(u.rot,far.rot||[.66,.06,.11]);gl.uniform3fv(u.rot2,far.rot2||[.94,.44,.23]);gl.uniform3fv(u.rot3,far.rot3||[1.,.77,.53]);gl.uniform1f(u.hell,far.hell||1.12);gl.uniform1i(u.modus,far.modus||0);
   const alle=()=>{gl.uniform1i(u.art,1);gl.bindVertexArray(va);gl.drawElements(gl.TRIANGLES,Z.I.length,gl.UNSIGNED_SHORT,0);gl.uniform1i(u.art,0);gl.bindVertexArray(vg);if(G.I.length)gl.drawElements(gl.TRIANGLES,G.I.length,gl.UNSIGNED_INT,0)};
   gl.uniform3f(u.schatten,0,0,0);gl.disable(gl.BLEND);gl.disable(gl.STENCIL_TEST);gl.depthMask(true);gl.enable(gl.DEPTH_TEST);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,null);
   gl.bindFramebuffer(gl.FRAMEBUFFER,sfb);gl.viewport(0,0,SG,SG);gl.clear(gl.DEPTH_BUFFER_BIT);gl.uniform1i(u.tiefe,1);gl.uniformMatrix4fv(u.vp,false,LP);alle();gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.bindTexture(gl.TEXTURE_2D,stx);gl.activeTexture(gl.TEXTURE0);
   gl.viewport(0,0,b,h);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT|gl.STENCIL_BUFFER_BIT);gl.uniform1i(u.tiefe,0);gl.uniformMatrix4fv(u.vp,false,vp);alle();
   /* Schatten: flach auf den Boden gedrückt, die Schablone verhindert doppeltes Abdunkeln */
   if(!P.frei){gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);gl.enable(gl.STENCIL_TEST);gl.stencilFunc(gl.EQUAL,0,255);gl.stencilOp(gl.KEEP,gl.KEEP,gl.INCR);gl.uniform3f(u.schatten,.25,1,.18);alle()}},
  ende(){gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
window.FIGUR={neu,muskeln:K.muskeln,kann:id=>!!BILDER&&!!POSEN[id],posen:POSEN,stellung};
})();
