// Veröffentlicht die Web-App bei Cloudflare. Aufruf in app/: npm run deploy, zum Üben ohne Hochladen: npm run deploy:probe
// Gebaut wird der eingecheckte Stand von main in einem eigenen Ordner. Offene Änderungen und andere Branches kommen so nie mit
import { execFileSync, spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readdirSync, readFileSync, rmdirSync, rmSync, symlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const probe = process.argv.includes('--probe'), app = join(import.meta.dirname, '..');
const ZIEL = 'https://workout-tracker.fabiankievelitz.workers.dev/';
const git = (...a) => execFileSync('git', a, { cwd: app, encoding: 'utf8', maxBuffer: 1e9 }).trim();
const wrangler = join(app, 'node_modules/wrangler/bin/wrangler.js');
const abbruch = t => { throw new Error(t); };
let ordner, module;
const node = (was, args) => { if (spawnSync(process.execPath, args, { cwd: join(ordner, 'app'), stdio: 'inherit' }).status) abbruch(was + ' fehlgeschlagen. Es wurde nichts hochgeladen.'); };

async function vergleiche(web) {
  const alle = readdirSync(web, { recursive: true, withFileTypes: true }).filter(d => d.isFile()).map(d => join(d.parentPath, d.name).slice(web.length + 1).replaceAll('\\', '/'));
  const rest = [...alle], falsch = [];
  await Promise.all(Array.from({ length: 12 }, async () => { while (rest.length) { const f = rest.shift();
    try { const r = await fetch(ZIEL + (f == 'index.html' ? '' : encodeURI(f)), { cache: 'no-store' }); if (!r.ok || !Buffer.from(await r.arrayBuffer()).equals(readFileSync(join(web, f)))) falsch.push(f); } catch { falsch.push(f); } } }));
  return { alle: alle.length, falsch };
}

try {
  if (!existsSync(wrangler)) abbruch('Wrangler fehlt. Einmal in app/ ausführen: npm install');
  if (!probe && !/"loggedIn":\s*true/.test(spawnSync(process.execPath, [wrangler, 'whoami', '--json'], { cwd: app, encoding: 'utf8' }).stdout)) abbruch('Nicht bei Cloudflare angemeldet. Einmal in app/ ausführen: npm run cloudflare:login');
  console.log(`Stand: main ${git('log', '-1', '--format=%h vom %cd, %s', '--date=format:%d.%m.%Y %H:%M', 'main')}`);
  const zweig = git('branch', '--show-current'), mehr = git('rev-list', '--count', 'main..HEAD');
  if (git('status', '--porcelain') || mehr != '0') console.log(`Hinweis: offene Änderungen und Commits auf "${zweig}", die nicht in main sind, werden nicht veröffentlicht.`);

  ordner = mkdtempSync(join(tmpdir(), 'workout-deploy-'));
  const wurzel = git('rev-parse', '--show-toplevel');
  execFileSync('tar', ['-x', '-C', '.'], { cwd: ordner, input: execFileSync('git', ['archive', 'main', 'app/scripts', 'app/web-symbole', 'app/package.json', 'app/wrangler.jsonc', 'prototype'], { cwd: wurzel, maxBuffer: 1e9 }) });
  module = join(ordner, 'app/node_modules'); symlinkSync(join(app, 'node_modules'), module, 'junction');

  console.log('\n1. Bauen'); node('Bauen', ['scripts/copy-web.mjs', 'web']); node('Bauen', ['scripts/web-app.mjs']);
  console.log('\n2. Prüfen'); node('Prüfung', ['scripts/web-test.mjs']);
  console.log(probe ? '\n3. Hochladen (nur Probe)' : '\n3. Hochladen'); node('Hochladen', [wrangler, 'deploy', ...probe ? ['--dry-run'] : []]);
  if (probe) console.log('\nProbe fertig. Es wurde nichts hochgeladen.');
  else {
    console.log('\n4. Veröffentlichte Dateien vergleichen'); let v;
    for (let i = 0; i < 6; i++) { v = await vergleiche(join(ordner, 'app/web')); if (!v.falsch.length) break; await new Promise(r => setTimeout(r, 5000)); }
    if (v.falsch.length) abbruch(`Hochgeladen, aber ${v.falsch.length} von ${v.alle} Dateien stimmen unter ${ZIEL} nicht, z. B. ${v.falsch.slice(0, 3).join(', ')}`);
    console.log(`Fertig: alle ${v.alle} Dateien stimmen. ${ZIEL}`);
  }
} catch (e) { console.error('\nAbgebrochen: ' + e.message); process.exitCode = 1; }
finally {
  if (module && existsSync(module)) rmdirSync(module); // nur die Verknüpfung, nicht die Pakete dahinter
  if (ordner) rmSync(ordner, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 });
}
