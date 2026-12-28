// Prüft die fertige Web-App in einem stummen, unsichtbaren Edge: Start, Offline-Betrieb, Sicherheitsregel, Import.
// Aufruf: node scripts/web-test.mjs [Ordner]. Endet mit Fehlercode 1, wenn etwas nicht stimmt.
import { spawn, spawnSync } from 'node:child_process';
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { extname, join, resolve } from 'node:path';

const web = resolve(process.argv[2] || join(import.meta.dirname, '..', 'web'));
const EDGE = process.env.EDGE || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
if (!existsSync(join(web, 'sw.js')) || !existsSync(EDGE)) { console.error('Web-App oder Edge nicht gefunden:', web, EDGE); process.exit(1); }
const ART = { '.html': 'text/html', '.js': 'text/javascript', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2' };
// Die Liste im Service Worker zählt, nicht der Ordner: fehlt eine Datei, wird der Download nie fertig
const bilder = Object.keys(JSON.parse(readFileSync(join(web, 'sw.js'), 'utf8').match(/BILDER = (\{.*?\})/)[1])).length;
const warte = ms => new Promise(r => setTimeout(r, ms));

// Wie Cloudflare: /index.html wird auf / umgeleitet. Daran ist der Offline-Betrieb schon einmal gescheitert
const server = createServer(async (q, a) => {
  const p = decodeURIComponent(new URL(q.url, 'http://x').pathname);
  if (p == '/index.html') return a.writeHead(307, { Location: '/' }).end();
  try { const inhalt = await readFile(join(web, p == '/' ? 'index.html' : p));
    a.writeHead(200, { 'Content-Type': ART[extname(p) || '.html'] || 'application/octet-stream' }).end(inhalt); }
  catch { a.writeHead(404).end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const adresse = `http://127.0.0.1:${server.address().port}/`;

const profil = mkdtempSync(join(tmpdir(), 'workout-test-'));
const edge = spawn(EDGE, ['--headless=new', '--mute-audio', '--remote-debugging-port=0', '--user-data-dir=' + profil, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
let fehler = 0, seite = [];
async function ende() {
  spawnSync('taskkill', ['/pid', String(edge.pid), '/T', '/F']);
  await warte(300);
  try { rmSync(profil, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 }); } catch { /* räumt Windows später auf */ }
  process.exit(fehler ? 1 : 0);
}
setTimeout(() => { console.log('FEHLER  Zeit abgelaufen'); fehler++; ende(); }, 90000);
const pruefe = (was, gut, sonst = '') => { console.log(gut ? 'ok     ' : 'FEHLER ', was, gut ? '' : sonst); if (!gut) fehler++; };

try {
  const portdatei = join(profil, 'DevToolsActivePort');
  for (let i = 0; i < 60 && !existsSync(portdatei); i++) await warte(250);
  await warte(300);
  const port = readFileSync(portdatei, 'utf8').split('\n')[0].trim();
  const ziel = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x => x.type == 'page');
  const ws = new WebSocket(ziel.webSocketDebuggerUrl); await new Promise(r => { ws.onopen = r; });
  let nr = 0; const offen = new Map();
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { offen.get(d.id)(d); offen.delete(d.id); }
    else if (d.method == 'Runtime.exceptionThrown') seite.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); };
  const cdp = (method, params = {}) => new Promise(r => { offen.set(++nr, r); ws.send(JSON.stringify({ id: nr, method, params })); });
  const js = async e => { const r = await cdp('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true, userGesture: true });
    if (r.result.exceptionDetails) throw new Error(e.slice(0, 80) + ': ' + r.result.exceptionDetails.exception?.description); return r.result.result.value; };
  const bis = async (e, ms) => { const t = Date.now(); while (Date.now() - t < ms) { if (await js(e).catch(() => false)) return true; await warte(200); } return false; };
  const tippe = a => js(`(()=>{const d=document.querySelector('#dlg'),b=document.createElement('button');b.dataset.a='${a}';(d.open?d:document.body).append(b);b.click();b.remove()})()`);
  const START = `document.querySelector('#main')?.innerText.includes('Leeres Workout starten')`;

  await cdp('Page.enable'); await cdp('Runtime.enable');
  await cdp('Emulation.setDeviceMetricsOverride', { width: 390, height: 844, deviceScaleFactor: 1, mobile: true });
  await cdp('Emulation.setUserAgentOverride', { userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1' });
  await cdp('Page.addScriptToEvaluateOnNewDocument', { source: `window.__csp=[];document.addEventListener('securitypolicyviolation',e=>__csp.push(e.effectiveDirective+' '+e.blockedURI));if(localStorage.home)navigator.standalone=true` });

  await cdp('Page.navigate', { url: adresse });
  pruefe('Startet', await bis(START, 10000));
  pruefe('Hinweis zum Home-Bildschirm in Safari', await js(`document.body.innerText.includes('Erst zum Home-Bildschirm')`));
  pruefe(`Alle ${bilder} Bilder für offline gespeichert`, await bis(`caches.open('bilder').then(c=>c.keys()).then(k=>k.length==${bilder})`, 40000));
  await js(`localStorage.home=1;localStorage['wt-proto-1']=JSON.stringify({hist:[],own:[],bw:[],gr:[],rest:{},w:null,set:{fertig:true}})`);
  await cdp('Page.reload'); await warte(500);
  pruefe('Öffnet ein zweites Mal', await bis(START, 8000));
  pruefe('Kein Verstoß gegen die Sicherheitsregel', !(await js('__csp.length')), await js('__csp.join()'));
  pruefe('Verbindung zu fremden Adressen gesperrt', await js(`fetch('https://example.com/',{mode:'no-cors'}).then(()=>false,()=>true)`));
  pruefe('Fremdes Skript gesperrt', await js(`(()=>{const s=document.createElement('script');s.textContent='window.__boese=1';document.body.append(s);return!window.__boese})()`));

  server.closeAllConnections(); await new Promise(r => server.close(r));
  await cdp('Page.reload'); await warte(500);
  pruefe('Öffnet ohne Netz', await bis(START, 8000));
  await tippe('opt');
  pruefe('Meldet "Offline bereit"', await bis(`document.querySelector('#dlg').innerText.includes('Offline bereit')`, 15000));
  const boese = JSON.stringify({ hist: [{ id: 'w1', d: '2026-01-05', dur: 60, items: [{ e: 'o1', sets: [{ k: 'a', kg: 50, r: 5 }] }] }], own: [{ id: 'o1', n: '<img src=x onerror=window.__boese=1>', t: 'wr', g: 'Brust' }] });
  await js(`(()=>{const d=new DataTransfer;d.items.add(new File([${JSON.stringify(boese)}],'x.json'));const i=document.querySelector('#impf');i.files=d.files;i.dispatchEvent(new Event('change',{bubbles:true}))})()`);
  await bis(`!!document.querySelector('[data-a=sichdo]')`, 5000); await js(`document.querySelector('[data-a=sichdo]').click()`);
  await cdp('Page.reload'); await warte(500); await bis(START, 8000);
  pruefe('Export eingelesen und nach Neustart da', await js(`JSON.parse(localStorage['wt-proto-1']).hist.length==1`));
  await tippe('info:o1'); await warte(300);
  pruefe('Text aus Dateien bleibt Text', await js(`document.querySelector('#dlg').innerText.includes('<img')&&!document.querySelector('img[src=x]')&&!window.__boese`));
  await cdp('Page.reload'); await warte(500); await bis(START, 8000);
  await tippe('start'); await warte(300); await tippe('tog:bank'); await tippe('addpick'); await warte(300); await tippe('chk:0:0');
  pruefe('Workout: Satz abhaken startet die Pause', await bis(`/\\d:\\d\\d/.test(document.querySelector('[data-rt]')?.textContent||'')`, 5000));
  pruefe('Keine Fehler in der Seite', !seite.length, seite[0]);
} catch (e) { console.log('FEHLER  Prüfung abgebrochen:', e.message); fehler++; }
await ende();
