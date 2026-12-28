// Macht aus app/web (von copy-web.mjs gefüllt) eine installierbare Web-App für iPhone und andere Browser:
// Manifest, Symbole, Kopfzeilen und Service Worker für den Betrieb ohne Netz. Aufruf: npm run web
import { readFileSync, writeFileSync, readdirSync, copyFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const hier = dirname(fileURLToPath(import.meta.url)), app = join(hier, '..'), web = join(app, 'web');
const hash = (...d) => { const h = createHash('sha256'); d.forEach(x => h.update(x)); return h.digest('hex').slice(0, 12); };
const lies = p => readFileSync(join(web, p));

const symbole = ['symbol-180.png', 'symbol-192.png', 'symbol-512.png'];
symbole.forEach(s => copyFileSync(join(app, 'web-symbole', s), join(web, s)));

writeFileSync(join(web, 'manifest.webmanifest'), JSON.stringify({
  id: './', name: 'Workout-Tracker', short_name: 'Workout', lang: 'de', start_url: './', scope: './', display: 'standalone',
  background_color: '#ffffff', theme_color: '#ffffff',
  icons: [192, 512].flatMap(n => ['any', 'maskable'].map(purpose => ({ src: `symbol-${n}.png`, sizes: `${n}x${n}`, type: 'image/png', purpose })))
}, null, 1));

const kopf = `<title>Workout-Tracker</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#ffffff">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Workout">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="symbol-180.png">
<link rel="icon" href="symbol-192.png">
<script>
/* light-dark() trägt alle Farben. Ohne sie wäre die App unlesbar */
if(!window.CSS||!CSS.supports('color','light-dark(red,red)'))addEventListener('load',function(){document.body.innerHTML='<p style="padding:24px;font:18px sans-serif">Dieser Browser ist zu alt. Auf dem iPhone braucht die App iOS 17.5 oder neuer.<br><br>This browser is too old. On iPhone the app needs iOS 17.5 or later.</p>'});
else if('serviceWorker'in navigator)addEventListener('load',function(){
 /* Nachfragen, bis alle Bilder da sind: solange es vorangeht alle 2 s, sonst alle 10 s */
 var sw=navigator.serviceWorker,alt=-1,uhr;
 function frag(){clearTimeout(uhr);uhr=setTimeout(frag,10000);sw.ready.then(function(r){r.active.postMessage('bilder')})}
 sw.addEventListener('message',function(e){var d=e.data;if(!d||!d.von)return;window.OFFLINE=d;dispatchEvent(new Event('offlinestand'));
  clearTimeout(uhr);if(d.da<d.von)uhr=setTimeout(frag,d.da>alt?2000:10000);alt=d.da});
 window.OFFLINE={da:0,von:0};dispatchEvent(new Event('offlinestand'));
 sw.register('sw.js').catch(function(){});frag();addEventListener('online',frag);
 if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(function(){})});
</script>`;
const html = String(lies('index.html')), titel = /<title>[^<]*<\/title>/;
if (!titel.test(html)) throw new Error('Titel im Prototyp nicht gefunden');
writeFileSync(join(web, 'index.html'), html.replace(titel, () => kopf).replace(/<meta name="claude:search"[^>]*>\n?/, ''));

// Der Browser erlaubt nur eigene Skripte (über ihren Hash) und Verbindungen zur eigenen Adresse. Eingeschleuster Code könnte so weder laufen noch Daten abrufen oder senden
const seite = String(lies('index.html')).replaceAll('\r\n', '\n');
const hashes = [...seite.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => `'sha256-${createHash('sha256').update(m[1]).digest('base64')}'`);
if (hashes.length < 2) throw new Error('Skripte für die Sicherheitsregel nicht gefunden');
const regel = `default-src 'none'; script-src 'self' ${hashes.join(' ')}; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; manifest-src 'self'; worker-src 'self'; base-uri 'none'; form-action 'none'`;
if (!seite.includes('<meta charset="utf-8">')) throw new Error('Kopf der Seite nicht gefunden');
writeFileSync(join(web, 'index.html'), seite.replace('<meta charset="utf-8">', m => `${m}\n<meta http-equiv="Content-Security-Policy" content="${regel}">`));

const kern = ['index.html', 'en.js', 'koerper.js', 'hanken.woff2', 'manifest.webmanifest', ...symbole];
const bilder = Object.fromEntries(readdirSync(join(web, 'bilder'), { recursive: true, withFileTypes: true }).filter(d => d.isFile())
  .map(d => join(d.parentPath, d.name).slice(web.length + 1).replaceAll('\\', '/')).sort().map(p => [p, hash(lies(p))]));
const sw = readFileSync(join(hier, 'sw.js'), 'utf8');
writeFileSync(join(web, 'sw.js'), sw.replace('__STAND__', hash(sw, ...kern.map(lies))).replace('__KERN__', () => JSON.stringify(kern)).replace('__BILDER__', () => JSON.stringify(bilder)));
console.log(`Web-App in app/web: ${kern.length} Kerndateien, ${Object.keys(bilder).length} Bilder`);
