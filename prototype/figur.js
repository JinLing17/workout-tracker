/* 3D-Figur: Körper aus figur-modell.js, Bewegung über Gelenke, Zeichnen mit WebGL2. Kein Fremdcode.
   Achsen: x = seitlich (links +), y = oben, z = vorn. Längen in Metern, Boden bei y = 0. */
(()=>{
const K=window.KOERPER;if(!K)return;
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

/* ---------- Übungen. a = Start, b = Ende ----------
   h: Hüfte [y,z], n: Neigung des Rumpfs in Grad (− = auf dem Rücken), r: Rundung, k: Kopf gegen den Rumpf
   g: Griff [x,y,z] mit e: Richtung, in die der Ellbogen zeigt. Oder oa/ua: Richtung von Ober- und Unterarm
   f: Knöchel [x,y,z] (frel: ab der Hüfte), kn: Richtung der Knie, aus: Füße nach außen, fp: Fußspitze nach unten
   hand: ob = Obergriff, un = Untergriff, ne = neutral */
const RUECKENLAGE=y=>({n:-90,h:[y,0],f:[.21,.075,.44],kn:[.25,1,.3],k:8});
const POSEN={
bank:{ger:['lh','bank'],hand:'ob',cam:[48,20],aus:12,a:{...RUECKENLAGE(.565),g:[.42,1.165,-.48],e:[1,-.5,.6]},b:{...RUECKENLAGE(.565),g:[.42,.785,-.37],e:[1,-.8,.75]}},
knie:{ger:['lh'],hand:'ob',cam:[42,8],aus:20,auf:[0,.615,-.125],a:{h:[.942,0],n:4,f:[.2,.075,0],kn:[.35,0,1],gx:.40,e:[.25,-1,-.55]},b:{h:[.44,-.25],n:38,k:-24,f:[.2,.075,0],kn:[.5,0,1],gx:.40,e:[.25,-1,-.35]}},
curl:{ger:['kh'],hand:'un',cam:[28,6],aus:8,a:{h:[.944,0],n:0,f:[.15,.075,0],kn:[.1,0,1],oa:[.22,-1,-.02],ua:[.24,-1,.14]},b:{h:[.944,0],n:0,f:[.15,.075,0],kn:[.1,0,1],oa:[.20,-1,.12],ua:[.08,1,.60]}},
klimm:{ger:['stange'],hand:'ob',cam:[158,2],a:{h:[1.15,-.02],n:2,k:-6,g:[.42,2.2,0],e:[1,-.4,.35],frel:[.11,-.79,-.24],kn:[.1,0,1],fp:35},b:{h:[1.55,-.22],n:-12,k:-4,g:[.42,2.2,0],e:[.75,-1,.05],frel:[.11,-.76,-.28],kn:[.1,0,1],fp:35}},
seit:{ger:['kh'],hand:'ne',cam:[20,8],aus:8,a:{h:[.944,0],n:3,f:[.15,.075,0],kn:[.1,0,1],oa:[.30,-1,.02],ua:[.28,-1,.22]},b:{h:[.944,0],n:3,f:[.15,.075,0],kn:[.1,0,1],oa:[1,.02,.10],ua:[1,.0,.30]}},
rudern:{ger:['lh'],hand:'ob',cam:[134,16],aus:8,a:{h:[.85,-.21],n:60,k:-26,f:[.15,.075,0],kn:[.15,0,1],g:[.32,.50,.22],e:[.35,.3,-1]},b:{h:[.85,-.21],n:58,k:-26,f:[.15,.075,0],kn:[.15,0,1],g:[.32,.80,.06],e:[.5,1,-.55]}}
};

/* ---------- Skelett ---------- */
const J=K.gelenke,GRIFF=.085,L={};for(const s of'LR'){L['oa'+s]=len(sub(J['ua'+s],J['oa'+s]));L['ua'+s]=len(sub(J['hand'+s],J['ua'+s]));L['os'+s]=len(sub(J['us'+s],J['os'+s]));L['us'+s]=len(sub(J['fuss'+s],J['us'+s]))}
const zwei=(S,T,a,b,pol)=>{const v=sub(T,S),d=Math.min(len(v),(a+b)*.9985),x=nrm(v),c=(a*a+d*d-b*b)/(2*d),h=Math.sqrt(Math.max(0,a*a-c*c)),p=nrm(add(pol,x,-dot(pol,x)));return{m:add(add(S,x,c),p,h),e:add(S,x,d)}};
function stellung(P,u){const A=P.a,B=P.b||P.a,z=(k,d=0)=>{const a=A[k]??d,b=B[k]??d;return Array.isArray(a)?lerp(a,b,u):a+(b-a)*u},q={},R={};
 const n=z('n'),r=z('r'),k=z('k');q.becken=[0,...z('h')];
 R.becken=rx(n);R.bauch=rx(n+r*.5);R.brust=rx(n+r);R.hals=rx(n+r+k*.5);R.kopf=rx(n+r+k);
 const kette=(c,p)=>q[c]=add(q[p],app(R[p],sub(J[c],J[p])));kette('bauch','becken');kette('brust','bauch');kette('hals','brust');kette('kopf','hals');q.scheitel=add(q.kopf,app(R.kopf,sub(J.scheitel,J.kopf)));
 const last=P.auf?add(q.brust,app(R.brust,sub(P.auf,J.brust))):null,hz=[];
 for(const s of'LR'){const m=s=='L'?1:-1,sp=v=>[v[0]*m,v[1],v[2]],sch='schulter'+s,oa='oa'+s,ua='ua'+s,ha='hand'+s;
  q[sch]=add(q.brust,app(R.brust,sub(J[sch],J.brust)));R[sch]=R.brust;const d0=nrm(sub(J[ua],J[oa])),f0=nrm(sub(J[ha],J[ua])),ach0=nrm(cross(d0,f0));let E,H,d,f;
  for(let i=0;i<3;i++){q[oa]=add(q[sch],app(R[sch],sub(J[oa],J[sch])));
   if(A.oa){d=dirMix(sp(A.oa),sp(B.oa),u);f=app(slerp(EINS,kurz(sp(A.ua),sp(B.ua)),u),nrm(sp(A.ua)));E=add(q[oa],d,L[oa]);H=add(E,f,L[ua])}
   else{const G=last?[z('gx')*m,last[1],last[2]]:sp(z('g')),t=zwei(q[oa],G,L[oa],L[ua]+GRIFF,sp(z('e')));E=t.m;d=nrm(sub(E,q[oa]));f=nrm(sub(t.e,E));H=add(E,f,L[ua])}
   R[sch]=mm(slerp(EINS,kurz(app(R.brust,d0),d),.24),R.brust)}
  let ach=cross(d,f);if(len(ach)<.12){const v=A.oa?cross(d,add(f,R.brust[2],.5)):cross(d,sub(d,nrm(sp(z('e')))));ach=add(ach,nrm(v),.12-len(ach))}
  q[ua]=E;q[ha]=H;const voll=von(d0,ach0,d,ach),mini=mm(kurz(app(R[sch],d0),d),R[sch]);R['oa1'+s]=slerp(mini,voll,.45);R['oa2'+s]=voll;
  const quer={ob:[m,0,0],un:[-m,0,0],ne:[0,0,-1]}[P.hand||'ob'],hr=von(f0,J['quer'+s],f,quer);R['ua1'+s]=slerp(von(f0,ach0,f,ach),hr,.25);R['ua2'+s]=slerp(von(f0,ach0,f,ach),hr,.7);R[ha]=hr;
  hz.push({p:add(H,f,GRIFF),q:nrm(add(quer,f,-dot(quer,f))),f});
  /* Bein */
  const os='os'+s,us='us'+s,fu='fuss'+s;q[os]=add(q.becken,app(R.becken,sub(J[os],J.becken)));
  const F=A.frel?add(q.becken,sp(z('frel'))):sp(z('f')),b=zwei(q[os],F,L[os],L[us],sp(z('kn')));q[us]=b.m;q[fu]=b.e;
  const o0=nrm(sub(J[us],J[os])),u0=nrm(sub(J[fu],J[us])),o1=nrm(sub(b.m,q[os])),u1=nrm(sub(b.e,b.m)),kn=nrm(sp(z('kn'))),X=nrm(sub(b.e,q[os])),so=nrm(cross(x3(kn,X),X)),su=so; /* Knieachse: senkrecht zu Ober- und Unterschenkel */
  R['os2'+s]=von(o0,[1,0,0],o1,so);R['os1'+s]=slerp(mm(kurz(app(R.becken,o0),o1),R.becken),R['os2'+s],.5);R['us1'+s]=R['us2'+s]=von(u0,[1,0,0],u1,su);
  const fp=z('fp');R[fu]=A.frel?mm(slerp(EINS,kurz([0,-1,0],u1),.9),rx(fp)):mm(ry((P.aus||0)*m),rx(fp));q['zehen'+s]=add(q[fu],app(R[fu],sub(J['zehen'+s],J[fu])));R['zehen'+s]=R[fu]}
 return{q,R,hz,last}}
/* Knierichtung senkrecht zum Knochen */
const x3=(k,d)=>nrm(add(k,d,-dot(k,d)));
const ORT={becken:'becken',bauch:'bauch',brust:'brust',hals:'hals',kopf:'kopf'};for(const s of'LR')Object.assign(ORT,{['schulter'+s]:'schulter'+s,['oa1'+s]:'oa'+s,['oa2'+s]:'oa'+s,['ua1'+s]:'ua'+s,['ua2'+s]:'ua'+s,['hand'+s]:'hand'+s,['os1'+s]:'os'+s,['os2'+s]:'os'+s,['us1'+s]:'us'+s,['us2'+s]:'us'+s,['fuss'+s]:'fuss'+s,['zehen'+s]:'zehen'+s});
function matrizen(st){const o=new Float32Array(K.knochen.length*12);K.knochen.forEach((k,i)=>{const R=st.R[k],p=J[ORT[k]],t=sub(st.q[ORT[k]],app(R,p));for(let r=0;r<3;r++)o.set([R[0][r],R[1][r],R[2][r],t[r]],i*12+r*4)});return o}

/* ---------- Netz: verfeinern wie in modell/bauen.py ---------- */
let NETZ;
function netz(){if(NETZ)return NETZ;const roh=s=>Uint8Array.from(atob(s),c=>c.charCodeAt()).buffer,p=new Int16Array(roh(K.pos)),Q=new Uint16Array(roh(K.quads)),bi=new Uint8Array(roh(K.bi)),bw=new Uint8Array(roh(K.bw)),n=K.n,nf=Q.length/4,v=new Float64Array(p.length);p.forEach((x,i)=>v[i]=x/32767*K.skala);
 const ek=new Map,ea=[],eb=[],f1=[],f2=[],fe=new Int32Array(nf*4),fl=new Float64Array(nf*3);
 for(let f=0;f<nf;f++){for(let a=0;a<4;a++){const x=Q[f*4+a],y=Q[f*4+(a+1)%4],k=Math.min(x,y)*65536+Math.max(x,y);let e=ek.get(k);if(e==null){e=ea.length;ek.set(k,e);ea.push(Math.min(x,y));eb.push(Math.max(x,y));f1.push(f);f2.push(-1)}else f2[e]=f;fe[f*4+a]=e;for(let d=0;d<3;d++)fl[f*3+d]+=v[x*3+d]/4}}
 const m=ea.length,N=n+m+nf;if(N!=K.fein)throw Error('Netz passt nicht zum Modell');const P=new Float32Array(N*3),val=new Uint8Array(n),rand=new Uint8Array(n),F=new Float64Array(n*3),M=new Float64Array(n*3);
 for(let e=0;e<m;e++){const a=ea[e],b=eb[e];val[a]++;val[b]++;if(f2[e]<0)rand[a]=rand[b]=1;for(let d=0;d<3;d++){const h=(v[a*3+d]+v[b*3+d])/2;M[a*3+d]+=h;M[b*3+d]+=h;P[(n+e)*3+d]=f2[e]<0?h:h/2+(fl[f1[e]*3+d]+fl[f2[e]*3+d])/4}}
 for(let f=0;f<nf;f++)for(let d=0;d<3;d++){P[(n+m+f)*3+d]=fl[f*3+d];for(let a=0;a<4;a++)F[Q[f*4+a]*3+d]+=fl[f*3+d]}
 for(let i=0;i<n;i++)for(let d=0;d<3;d++){const k=i*3+d,w=val[i];P[k]=rand[i]?v[k]:(F[k]/w+2*M[k]/w+(w-3)*v[k])/w}
 const BI=new Uint8Array(N*4),BW=new Uint8Array(N*4),misch=(z,q)=>{const o=new Map;for(const i of q)for(let a=0;a<4;a++)o.set(bi[i*4+a],(o.get(bi[i*4+a])||0)+bw[i*4+a]);const l=[...o].sort((x,y)=>y[1]-x[1]).slice(0,4),s=l.reduce((t,x)=>t+x[1],0);l.forEach(([b,w],a)=>{BI[z*4+a]=b;BW[z*4+a]=Math.round(w/s*255)})};
 for(let i=0;i<n;i++)misch(i,[i]);for(let e=0;e<m;e++)misch(n+e,[ea[e],eb[e]]);const I=new Uint32Array(nf*24),UQ=new Uint16Array(roh(K.uvq)),UV=new Uint16Array(roh(K.uv)),nu=UV.length/2,von_=[],uv=[],da=new Map;let c=0;
 /* Punkt je Netzpunkt und Bildstelle */
 const pk=(i,k,x,y)=>{let p=da.get(k);if(p==null){p=von_.length;da.set(k,p);von_.push(i);uv.push(x/65535,y/65535)}return p};
 for(let f=0;f<nf;f++){misch(n+m+f,[0,1,2,3].map(a=>Q[f*4+a]));const q=[0,1,2,3].map(a=>UQ[f*4+a]),X=q.map(i=>UV[i*2]),Y=q.map(i=>UV[i*2+1]),
  C=pk(n+m+f,-1-f,(X[0]+X[1]+X[2]+X[3])/4,(Y[0]+Y[1]+Y[2]+Y[3])/4),ec=q.map((u,a)=>pk(Q[f*4+a],u,X[a],Y[a])),mi=q.map((u,a)=>{const b=(a+1)%4,w=q[b];return pk(n+fe[f*4+a],nu+Math.min(u,w)*nu+Math.max(u,w),(X[a]+X[b])/2,(Y[a]+Y[b])/2)});
  for(let a=0;a<4;a++){I.set([ec[a],mi[a],C,ec[a],C,mi[(a+3)%4]],c);c+=6}}
 /* Normalen über Nähte hinweg gemeinsam rechnen */
 const M_=von_.length,no=norm(P,I.map(i=>von_[i])),z=(A,k,T)=>{const o=new T(M_*k);for(let i=0;i<M_;i++)for(let d=0;d<k;d++)o[i*k+d]=A[von_[i]*k+d];return o};
 return NETZ={N:M_,P:z(P,3,Float32Array),BI:z(BI,4,Uint8Array),BW:z(BW,4,Uint8Array),NO:z(no,3,Float32Array),I,uv:new Float32Array(uv)}}
/* Oberfläche: Bild: R = Muskel (+64 Hose), G = Höhe, B = Vertiefung. Zeichnung: Fasern, Sehnen, Haar in Grau */
let FLAECHE=null,ZEICHNUNG,NR;const laden=(art,d)=>new Promise((ja,nein)=>{const b=new Image;b.onload=()=>ja(b);b.onerror=nein;b.src='data:image/'+art+';base64,'+d});
Promise.all([laden('png',K.bild),laden('webp',K.zeichnung)]).then(([b,z])=>{const c=document.createElement('canvas');c.width=b.width;c.height=b.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(b,0,0);const d=x.getImageData(0,0,c.width,c.height).data;NR=new Uint8Array(c.width*c.height);for(let i=0;i<NR.length;i++)NR[i]=d[i*4];ZEICHNUNG=z;FLAECHE=b},console.error);
function norm(P,I){const o=new Float32Array(P.length);for(let t=0;t<I.length;t+=3){const[a,b,c]=[I[t]*3,I[t+1]*3,I[t+2]*3],u=[0,1,2].map(d=>P[b+d]-P[a+d]),v=[0,1,2].map(d=>P[c+d]-P[a+d]),x=cross(u,v);for(const i of[a,b,c])for(let d=0;d<3;d++)o[i+d]+=x[d]}for(let i=0;i<o.length;i+=3){const l=Math.hypot(o[i],o[i+1],o[i+2])||1;o[i]/=l;o[i+1]/=l;o[i+2]/=l}return o}
/* Farbbild einer Übung in halber Größe, weich auslaufend: R = Hauptmuskeln, G = alle beteiligten, B = Hose */
function farbbild(hp,un){const B=FLAECHE.width,H=B/2,o=new Uint8Array(H*H*4),tab=[...Array(256)].map((_,i)=>{const m=K.muskeln[i&63];return[hp.includes(m)?1:0,hp.includes(m)||un.includes(m)?1:0,i>63?1:0]});
 for(let c=0;c<3;c++){let a=new Float32Array(H*H),b=new Float32Array(H*H);for(let y=0;y<B;y++)for(let x=0;x<B;x++)if(tab[NR[y*B+x]][c])a[(y>>1)*H+(x>>1)]+=.25;
  for(let k=0;k<(c<2?2:1);k++)for(const s of[1,H]){for(let i=2*s;i<H*H-2*s;i++)b[i]=(a[i-2*s]+a[i+2*s]+2*(a[i-s]+a[i+s])+2*a[i])/8;[a,b]=[b,a]}
  for(let i=0;i<H*H;i++)o[i*4+c]=Math.round(a[i]*255)}
 return{H,o}}

/* ---------- Geräte: Drehkörper um die x-Achse und Quader mit runden Kanten ---------- */
function koerper(){const P=[],I=[],C=[];const g={
 dreh(M,prof,far,n=36){for(let k=0;k<prof.length-1;k++){const b=P.length/3;for(let i=0;i<=n;i++)for(const[x,r]of[prof[k],prof[k+1]]){const w=i/n*2*Math.PI;P.push(...M([x,r*Math.cos(w),r*Math.sin(w)]));C.push(...far)}for(let i=0;i<n;i++){const a=b+i*2;I.push(a,a+2,a+1,a+1,a+2,a+3)}}},
 quader(M,h,far,r=.02){const n=6,sg=(v,h)=>Math.sign(v)*Math.max(0,h-r);for(let s=0;s<6;s++){const b=P.length/3,ax=s>>1,vz=s&1?1:-1;for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){const t=k=>k==0?-1:k==n?1:k==1?-.999:k==n-1?.999:(k/n*2-1)*.99,p=[0,0,0];p[ax]=vz;p[(ax+1)%3]=t(i);p[(ax+2)%3]=t(j);const e=[0,1,2].map(d=>Math.abs(p[d])==1&&d!=ax?p[d]*h[d]:p[d]*(d==ax?h[d]:Math.max(0,h[d]-r))),in_=[0,1,2].map(d=>Math.max(-h[d]+r,Math.min(h[d]-r,e[d]))),q=nrm(sub(e,in_));P.push(...M(add(in_,q,r)));C.push(...far)}for(let i=0;i<n;i++)for(let j=0;j<n;j++){const a=b+i*(n+1)+j,c=a+n+1;I.push(a,c,a+1,a+1,c,c+1)}}},
 fertig(){const p=new Float32Array(P),i=new Uint32Array(I);return{P:p,I:i,NO:norm(p,i),C:new Float32Array(C)}}};return g}
const STAHL=[.17,.18,.19,.5],GUMMI=[.10,.12,.135,.25],POLSTER=[.11,.12,.13,.2],RAHMEN=[.74,.75,.76,.25],HELL=[.93,.93,.94,.1];
const scheibe=(x,r,d)=>{const s=Math.sign(x);return[[x-s*d,.0],[x-s*d,r*.93],[x-s*d*.6,r],[x+s*d*.6,r],[x+s*d,r*.93],[x+s*d,r*.72],[x+s*d*.55,r*.70],[x+s*d*.55,r*.30],[x+s*d*1.1,r*.27],[x+s*d*1.1,0]]};
function geraete(P,st){const g=koerper(),[l,r]=st.hz;for(const t of P.ger||[]){
 if(t=='lh'){const c=st.last||mul(add(l.p,r.p),.5),M=v=>add(v,c);g.dreh(M,[[-.92,0],[-.92,.025],[-.56,.025],[-.56,.032],[-.53,.032],[-.53,.014],[.53,.014],[.53,.032],[.56,.032],[.56,.025],[.92,.025],[.92,0]],STAHL,20);for(const x of[.60,-.60])g.dreh(M,scheibe(x,.225,.026),GUMMI,56)}
 if(t=='kh')for(const h of[l,r]){const b=basis(h.q,h.f),M=v=>add(h.p,app(b,v));g.dreh(M,[[-.07,.015],[.07,.015]],STAHL,16);for(const s of[1,-1])g.dreh(M,[[s*.066,0],[s*.066,.044],[s*.074,.052],[s*.128,.052],[s*.136,.044],[s*.136,0]],GUMMI,28)}
 if(t=='stange'){const y=P.a.g[1],M=v=>add(v,[0,y,0]);g.dreh(M,[[-.62,0],[-.62,.017],[.62,.017],[.62,0]],STAHL,20);
  /* Gestell: zwei Pfosten vor der Figur, Arme zur Stange */
  for(const x of[.52,-.52]){g.quader(v=>add(v,[x,(y+.06)/2,.62]),[.035,(y+.06)/2,.035],HELL,.006);g.quader(v=>add(v,[x,y+.01,.30]),[.018,.022,.30],HELL,.006)}}
 if(t=='bank'){const y=P.a.h[0]-.112;g.quader(v=>add(v,[0,y-.04,-.30]),[.15,.04,.56],POLSTER,.03);for(const z of[-.72,.12]){g.quader(v=>add(v,[0,(y-.08)/2,z]),[.03,(y-.08)/2,.03],RAHMEN,.008);g.quader(v=>add(v,[0,.025,z]),[.24,.025,.03],RAHMEN,.008)}}}
 return g.fertig()}

/* ---------- WebGL ---------- */
const VS=`#version 300 es
layout(location=0)in vec3 p;layout(location=1)in vec3 n;layout(location=2)in vec4 bi;layout(location=3)in vec4 bw;layout(location=4)in vec2 uv;layout(location=6)in vec4 far;
uniform mat4 vp;uniform vec4 B[${K.knochen.length*3}];uniform int art;uniform vec3 schatten;out vec3 N,W;out vec2 st;out vec4 fa;
void main(){vec4 q=vec4(p,1.);vec3 w=p,m=n;if(art==1){w=m=vec3(0);float s=bw.x+bw.y+bw.z+bw.w;for(int i=0;i<4;i++){int b=int(bi[i]+.5)*3;vec4 a=B[b],c=B[b+1],d=B[b+2];w+=bw[i]/s*vec3(dot(a,q),dot(c,q),dot(d,q));m+=bw[i]*vec3(dot(a.xyz,n),dot(c.xyz,n),dot(d.xyz,n));}}
if(schatten.y>0.)w=vec3(w.x-schatten.x*w.y,.001,w.z-schatten.z*w.y);N=m;W=w;st=uv;fa=far;gl_Position=vp*vec4(w,1.);}`;
const FS=`#version 300 es
precision highp float;precision highp int;in vec3 N,W;in vec2 st;in vec4 fa;uniform int art;uniform float relief;uniform vec3 auge,haut,rot,rot2,schatten;uniform float hell,hmax,stoff;uniform highp sampler2D fl;uniform sampler2D farb,zei;out vec4 o;
void main(){if(schatten.y>0.){float d=length(W.xz-vec2(0.,-.1));o=vec4(0,0,0,.20*smoothstep(1.7,.3,d));return;}
vec3 n=normalize(N),v=normalize(auge-W),r=normalize(cross(vec3(0,1,0),v)),up=cross(v,r);vec3 c;float gl,rau;
if(art==1){vec3 m=texture(farb,st).rgb;m=vec3(smoothstep(.12,.88,m.xy),smoothstep(.42,.58,m.z)*stoff);float ton=texture(zei,st).r;vec2 dx=dFdx(st),dy=dFdy(st);float h=texture(fl,st).g,k=texture(fl,st).b;
/* Relief: Normale nach der Höhe im Oberflächenbild kippen */
vec3 X=dFdx(W),Y=dFdy(W),r1=cross(Y,n),r2=cross(n,X);float det=dot(X,r1);vec3 gr=sign(det)*((texture(fl,st+dx).g-h)*r1+(texture(fl,st+dy).g-h)*r2)*hmax*relief;n=normalize(abs(det)*n-gr*(1.-.75*m.z));
/* Farbe liegt wie eine Lasur über den Fasern */
c=mix(haut,rot2,m.y*.85);c=mix(c,rot,m.x*.96);c*=ton*1.12*(1.-.22*k);
/* Hose: dunkler, glatter Stoff. Arbeitet ein Muskel darunter, scheint er durch */
c=mix(c,vec3(.17,.17,.175),m.z);
/* Kanten zum Umriss hin dunkel wie mit Kohle gezeichnet */
float ra=max(0.,dot(normalize(mix(normalize(N),n,.6)),v));c*=mix(.34,1.,smoothstep(0.,.62,ra));gl=mix(.10*ton,.05,m.z);rau=16.;}
else{c=fa.rgb;gl=fa.a;rau=70.;}
if(dot(n,v)<0.&&art==0)n=-n;
vec3 l1=normalize(v*.55+r*.75+vec3(0,1.05,0)),l2=normalize(v*.3-r*1.1+vec3(0,.25,0));
float d1=max(0.,dot(n,l1)*.82+.18),d2=max(0.,dot(n,l2)),hm=n.y*.5+.5,f=pow(1.-max(0.,dot(n,v)),3.);
vec3 col=c*(mix(vec3(.25),vec3(.485),hm)*.92+d1*d1*vec3(1.,.985,.965)*.68+d2*vec3(.15));
col+=gl*pow(max(0.,dot(n,normalize(l1+v))),rau)*vec3(1.,.97,.93)+f*vec3(.24)*(art==1?0.:.35)*(.4+.6*hm);
col*=smoothstep(-.05,.28,W.y)*.22+.78;o=vec4(pow(clamp(col*hell,0.,1.),vec3(1./1.12)),1.);}`;
const persp=(f,s,n,w)=>{const t=1/Math.tan(f/2);return[t/s,0,0,0,0,t,0,0,0,0,(w+n)/(n-w),-1,0,0,2*w*n/(n-w),0]},m4=(a,b)=>{const o=Array(16).fill(0);for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)o[j*4+i]+=a[k*4+i]*b[j*4+k];return o};
function neu(cv){const gl=cv.getContext('webgl2',{antialias:true,stencil:true,alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:false});if(!gl)return null;
 const pr=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,FS]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(pr,h)}gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pr));gl.useProgram(pr);
 const U=k=>gl.getUniformLocation(pr,k),u=Object.fromEntries(['vp','B','art','schatten','auge','haut','rot','rot2','hell','hmax','stoff','relief','fl','farb','zei'].map(k=>[k,U(k)])),Z=netz();
 const puffer=(ziel,d,nutz=gl.STATIC_DRAW)=>{const b=gl.createBuffer();gl.bindBuffer(ziel,b);gl.bufferData(ziel,d,nutz);return b},attr=(i,n,t=gl.FLOAT,no=false)=>{gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,t,no,0,0)};
 const va=gl.createVertexArray();gl.bindVertexArray(va);puffer(gl.ARRAY_BUFFER,Z.P);attr(0,3);puffer(gl.ARRAY_BUFFER,Z.NO);attr(1,3);puffer(gl.ARRAY_BUFFER,Z.BI);attr(2,4,gl.UNSIGNED_BYTE);puffer(gl.ARRAY_BUFFER,Z.BW);attr(3,4,gl.UNSIGNED_BYTE,true);
 puffer(gl.ARRAY_BUFFER,Z.uv);attr(4,2);puffer(gl.ELEMENT_ARRAY_BUFFER,Z.I);
 const vg=gl.createVertexArray();gl.bindVertexArray(vg);const gp=puffer(gl.ARRAY_BUFFER,new Float32Array(3),gl.DYNAMIC_DRAW);attr(0,3);const gn=puffer(gl.ARRAY_BUFFER,new Float32Array(3),gl.DYNAMIC_DRAW);attr(1,3);const gc=puffer(gl.ARRAY_BUFFER,new Float32Array(4),gl.DYNAMIC_DRAW);attr(6,4);const gi=puffer(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(3),gl.DYNAMIC_DRAW);gl.bindVertexArray(null);
 gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB8,gl.RGB,gl.UNSIGNED_BYTE,FLAECHE);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.uniform1i(u.fl,0);const ft=gl.createTexture();gl.uniform1i(u.farb,1);gl.uniform1i(u.zei,2);gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB8,gl.RGB,gl.UNSIGNED_BYTE,ZEICHNUNG);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);const af=gl.getExtension('EXT_texture_filter_anisotropic');if(af)gl.texParameteri(gl.TEXTURE_2D,af.TEXTURE_MAX_ANISOTROPY_EXT,4);gl.activeTexture(gl.TEXTURE0);
 let P,mitte,gross,stoff=1,gier=0,neig=0;const farbe=s=>{const c=document.createElement('canvas').getContext('2d');c.fillStyle=s;c.fillRect(0,0,1,1);return[...c.getImageData(0,0,1,1).data].slice(0,3).map(x=>x/255)};
 return{uebung(id,hp,un){P=POSEN[id];if(!P)return false;stoff=['gm','gd','hueftb'].some(m=>hp.includes(m))?.3:1;gl.useProgram(pr);const{H,o}=farbbild(hp,un);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,ft);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,H,H,0,gl.RGBA,gl.UNSIGNED_BYTE,o);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.activeTexture(gl.TEXTURE0);[gier,neig]=P.cam;
   const pk=[];for(const t of[0,.5,1]){const s=stellung(P,t);pk.push(...Object.values(s.q),...s.hz.map(h=>h.p));if(P.ger?.includes('lh'))for(const x of[.68,-.68])for(const y of[.2,-.2])pk.push(add(s.last||mul(add(s.hz[0].p,s.hz[1].p),.5),[x,y,0]))}
   if(!P.a.frel)pk.push([0,0,.1]);const lo=[0,1,2].map(d=>Math.min(...pk.map(p=>p[d]))),hi=[0,1,2].map(d=>Math.max(...pk.map(p=>p[d])));mitte=mul(add(lo,hi),.5);gross={lo,hi,pk};return true},
  dreh(dx,dy){gier-=dx;neig=Math.max(-10,Math.min(60,neig+dy))},winkel:()=>[gier,neig],
  bild(t,far={}){if(!P)return;const b=cv.width,h=cv.height,g=gier*rad,e=neig*rad,ri=[Math.sin(g)*Math.cos(e),Math.sin(e),Math.cos(g)*Math.cos(e)],re=[Math.cos(g),0,-Math.sin(g)],ob=cross(ri,re),fov=24*rad;
   /* Abstand so, dass die ganze Bewegung ins Bild passt */
   let a=0;const ty=Math.tan(fov/2),tx=ty*b/h;for(const p of gross.pk){const q=sub(p,mitte),tiefe=dot(q,ri);a=Math.max(a,tiefe+(Math.abs(dot(q,re))+.07)/tx,tiefe+(Math.abs(dot(q,ob))+.10)/ty)}
   const au=add(mitte,ri,a),V=[re[0],ob[0],ri[0],0,re[1],ob[1],ri[1],0,re[2],ob[2],ri[2],0,-dot(re,au),-dot(ob,au),-dot(ri,au),1],st=stellung(P,t),G=geraete(P,st);
   gl.viewport(0,0,b,h);gl.clearColor(0,0,0,0);gl.disable(gl.STENCIL_TEST);gl.depthMask(true);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT|gl.STENCIL_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);gl.useProgram(pr);
   gl.uniformMatrix4fv(u.vp,false,new Float32Array(m4(persp(fov,b/h,.1,30),V)));gl.uniform4fv(u.B,matrizen(st));gl.uniform3fv(u.auge,au);
   gl.uniform3fv(u.haut,far.haut||[1.,1.,1.]);gl.uniform3fv(u.rot,far.rot||[.95,.30,.14]);gl.uniform3fv(u.rot2,far.rot2||[.97,.66,.58]);gl.uniform1f(u.hell,far.hell||1.14);gl.uniform1f(u.hmax,K.hmax);gl.uniform1f(u.stoff,stoff);gl.uniform1f(u.relief,far.relief??1);
   gl.bindVertexArray(vg);for(const[bf,d]of[[gp,G.P],[gn,G.NO],[gc,G.C]]){gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW)}gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gi);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,G.I,gl.DYNAMIC_DRAW);
   const alle=()=>{gl.uniform1i(u.art,1);gl.bindVertexArray(va);gl.drawElements(gl.TRIANGLES,Z.I.length,gl.UNSIGNED_INT,0);gl.uniform1i(u.art,0);gl.bindVertexArray(vg);if(G.I.length)gl.drawElements(gl.TRIANGLES,G.I.length,gl.UNSIGNED_INT,0)};
   gl.uniform3f(u.schatten,0,0,0);gl.disable(gl.BLEND);alle();
   /* Schatten: flach auf den Boden gedrückt, die Schablone verhindert doppeltes Abdunkeln */
   if(!P.a.frel){gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);gl.enable(gl.STENCIL_TEST);gl.stencilFunc(gl.EQUAL,0,255);gl.stencilOp(gl.KEEP,gl.KEEP,gl.INCR);gl.uniform3f(u.schatten,.25,1,.18);alle()}},
  ende(){gl.getExtension('WEBGL_lose_context')?.loseContext()}}}
window.FIGUR={neu,kann:id=>!!FLAECHE&&!!POSEN[id],posen:POSEN,stellung};
})();
