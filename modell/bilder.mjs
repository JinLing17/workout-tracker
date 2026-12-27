// Zeichnet die Bilder der App aus der 3D-Figur: Start und Ende je Übung (prototype/bilder/) und die Muskelkarte (prototype/koerper.js).
// Aufruf: node modell/bilder.mjs   Braucht Edge oder Chrome (Pfad sonst in BROWSER angeben)
import { spawn } from 'node:child_process'; import { mkdirSync, mkdtempSync, writeFileSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { dirname, join } from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
const HIER = dirname(fileURLToPath(import.meta.url)), ZIEL = join(HIER, '..', 'prototype'), tmp = mkdtempSync(join(tmpdir(), 'figur-')), port = 9400 + process.pid % 3000;
writeFileSync(join(tmp, 'x.html'), `<!DOCTYPE html><meta charset=utf-8>${['figur-modell.js', 'figur.js'].map(f => `<script src="${pathToFileURL(join(HIER, f))}"></script>`).join('')}`);
const p = spawn(process.env.BROWSER || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', ['--headless=new', '--mute-audio', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', `--remote-debugging-port=${port}`, `--user-data-dir=${join(tmp, 'p')}`, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const wait = ms => new Promise(r => setTimeout(r, ms)); let l; for (let i = 0; i < 60 && !l; i++) { await wait(200); l = await fetch(`http://127.0.0.1:${port}/json`).then(r => r.json()).catch(() => null); }
const ws = new WebSocket(l.find(t => t.type == 'page').webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let id = 0; const op = new Map(); ws.onmessage = m => { const d = JSON.parse(m.data); op.get(d.id)?.(d); };
const cmd = (method, params = {}) => new Promise(r => { op.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const ev = async x => { const r = (await cmd('Runtime.evaluate', { returnByValue: true, awaitPromise: true, expression: `(async()=>{${x}})()` })).result; if (r.exceptionDetails) { p.kill(); throw Error(r.exceptionDetails.exception.description); } return r.result.value; };
// Welche Muskeln arbeiten, steht nur in der App (P und Q der Übung)
await cmd('Page.navigate', { url: pathToFileURL(join(ZIEL, 'index.html')).href }); await wait(300); const alle = await ev(`await new Promise(r=>setTimeout(r,500));const s=[...document.scripts].at(-1).textContent;(0,eval)(s.replace(/}\\s*$/,';window.__EX=EX}'));return Object.fromEntries(__EX.map(e=>[e.id,[e.P||[],e.Q||[]]]))`);
await cmd('Page.navigate', { url: pathToFileURL(join(tmp, 'x.html')).href }); await wait(500);
await ev(`for(let i=0;i<100&&!window.FIGUR?.kann('bank');i++)await new Promise(r=>setTimeout(r,100));window.neu=(b,h)=>{const c=document.createElement('canvas');c.width=b;c.height=h;return{c,f:FIGUR.neu(c)}};
 window.klein=(c,b,h,grund)=>{const z=document.createElement('canvas');z.width=b;z.height=h;const x=z.getContext('2d',{willReadFrequently:true});if(grund){x.fillStyle=grund;x.fillRect(0,0,b,h)}x.imageSmoothingQuality='high';x.drawImage(c,0,0,b,h);return z}`);
const M = Object.fromEntries((await ev(`return Object.keys(FIGUR.posen)`)).filter(i => alle[i]).map(i => [i, alle[i]]));
const datei = u => Buffer.from(u.split(',')[1], 'base64'); let summe = 0; mkdirSync(join(ZIEL, 'bilder'), { recursive: true });
const foto = {};
// Beide Bilder einer Übung gleich zuschneiden, damit die Figur groß ist und nicht springt
for (const [i, [a, b]] of Object.entries(M)) {
  const [h, ...z] = await ev(`window.G??=neu(1680,2100);const g=G;g.f.uebung('${i}',${JSON.stringify(a)},${JSON.stringify(b)});const L=[0,1].map(u=>{g.f.bild(u);return klein(g.c,1680,2100,'#fff')});let x0=9e9,y0=9e9,x1=0,y1=0;for(const c of L){const d=c.getContext('2d').getImageData(0,0,1680,2100).data;for(let y=0;y<2100;y+=3)for(let x=0;x<1680;x+=3)if(d[(y*1680+x)*4]<238){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}}
   const r=24;x0-=r;y0-=r;x1+=r;y1+=r;let b=x1-x0,h=y1-y0;const m=h*.62;if(b<m){x0-=(m-b)/2;b=m}const H=Math.round(560*h/b);return[H,...L.map(c=>{const z=document.createElement('canvas');z.width=560;z.height=H;const x=z.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,560,H);x.imageSmoothingQuality='high';x.drawImage(c,-x0*560/b,-y0*560/b,1680*560/b,2100*560/b);return z.toDataURL('image/webp',.86)})]`);
  foto[i] = h; z.forEach((u, k) => { const d = datei(u); writeFileSync(join(ZIEL, 'bilder', `${i}-${'ab'[k]}.webp`), d); summe += d.length; });
}
// Muskelkarte: vorn und hinten nebeneinander. form = Licht und Schatten ohne Farbe, muskel = Nummer je Bildpunkt (+64 unter der Hose, 63 = keiner)
const k = await ev(`const B=440,H=960,g=neu(B*2,H*2),aus=[];for(const seite of[0,1]){g.f.uebung('karte',[],[]);if(seite)g.f.dreh(180,0);const w=g.f.winkel();g.f.bild(0,{modus:1});const form=klein(g.c,B,H);
  const best=new Uint8Array(B*H).fill(20),nr=new Uint8Array(B*H).fill(63);let hose;FIGUR.muskeln.forEach((m,i)=>{g.f.uebung('karte',[m],[]);if(seite)g.f.dreh(180,0);g.f.bild(0,{modus:2});const d=klein(g.c,B,H).getContext('2d').getImageData(0,0,B,H).data;for(let p=0;p<nr.length;p++){if(d[p*4]>best[p]){best[p]=d[p*4];nr[p]=i}}hose??=d});aus.push({form,nr,hose})}
 const F=document.createElement('canvas'),N=document.createElement('canvas');F.width=N.width=B*2;F.height=N.height=H;const n=N.getContext('2d'),I=n.createImageData(B*2,H);aus.forEach((a,s)=>{F.getContext('2d').drawImage(a.form,s*B,0);for(let y=0;y<H;y++)for(let x=0;x<B;x++){const p=y*B+x,q=(y*B*2+x+s*B)*4;I.data[q]=I.data[q+1]=I.data[q+2]=a.nr[p]+(a.hose[p*4+1]>127?64:0);I.data[q+3]=255}});n.putImageData(I,0,0);
 return{b:B*2,h:H,muskeln:FIGUR.muskeln,form:F.toDataURL('image/webp',.88),muskel:N.toDataURL('image/png')}`);
const kopf = '/* Erzeugt von modell/bilder.mjs, nicht von Hand ändern. BodyParts3D - The Database Center for Life Science - CC-BY-SA 2.1 Japan; Z-Anatomy - The open source atlas of anatomy - CC-BY-SA 4.0; MakeHuman (CC0). Diese Datei steht unter CC-BY-SA 4.0. */\n';
writeFileSync(join(ZIEL, 'koerper.js'), kopf + 'window.KARTE=' + JSON.stringify(k) + ';\n/* Übungen mit Bildern: Höhe bei 560 Breite */\nwindow.FOTO=' + JSON.stringify(foto) + ';\n'); console.log(Object.keys(M).length, 'Übungen,', Math.round(summe / 1024), 'KB, Karte', Math.round(JSON.stringify(k).length / 1024), 'KB');
cmd('Browser.close'); await wait(300); p.kill(); process.exit(0);
