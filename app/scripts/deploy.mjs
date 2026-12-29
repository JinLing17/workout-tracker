// Publishes the web app on Cloudflare. Usage in app/: npm run deploy, to practice without uploading: npm run deploy:dry-run
// Builds the committed state of main in a folder of its own. Uncommitted changes and other branches never slip in
import { execFileSync, spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readdirSync, readFileSync, rmdirSync, rmSync, symlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const probe = process.argv.includes('--dry-run'), app = join(import.meta.dirname, '..');
const ZIEL = 'https://workout-tracker.fabiankievelitz.workers.dev/';
const git = (...a) => execFileSync('git', a, { cwd: app, encoding: 'utf8', maxBuffer: 1e9 }).trim();
const wrangler = join(app, 'node_modules/wrangler/bin/wrangler.js');
const abbruch = t => { throw new Error(t); };
let ordner, module;
const node = (was, args) => { if (spawnSync(process.execPath, args, { cwd: join(ordner, 'app'), stdio: 'inherit' }).status) abbruch(was + ' failed. Nothing was uploaded.'); };

async function vergleiche(web) {
  const alle = readdirSync(web, { recursive: true, withFileTypes: true }).filter(d => d.isFile()).map(d => join(d.parentPath, d.name).slice(web.length + 1).replaceAll('\\', '/'));
  const rest = [...alle], falsch = [];
  await Promise.all(Array.from({ length: 12 }, async () => { while (rest.length) { const f = rest.shift();
    try { const r = await fetch(ZIEL + (f == 'index.html' ? '' : encodeURI(f)), { cache: 'no-store' }); if (!r.ok || !Buffer.from(await r.arrayBuffer()).equals(readFileSync(join(web, f)))) falsch.push(f); } catch { falsch.push(f); } } }));
  return { alle: alle.length, falsch };
}

try {
  if (!existsSync(wrangler)) abbruch('Wrangler is missing. Run once in app/: npm ci');
  if (!probe && !/"loggedIn":\s*true/.test(spawnSync(process.execPath, [wrangler, 'whoami', '--json'], { cwd: app, encoding: 'utf8' }).stdout)) abbruch('Not logged in to Cloudflare. Run once in app/: npm run cloudflare:login');
  console.log(`State: main ${git('log', '-1', '--format=%h of %cd, %s', '--date=format:%Y-%m-%d %H:%M', 'main')}`);
  const zweig = git('branch', '--show-current'), mehr = git('rev-list', '--count', 'main..HEAD');
  if (git('status', '--porcelain') || mehr != '0') console.log(`Note: uncommitted changes and commits on "${zweig}" that are not in main will not be published.`);

  ordner = mkdtempSync(join(tmpdir(), 'workout-deploy-'));
  const wurzel = git('rev-parse', '--show-toplevel');
  execFileSync('tar', ['-x', '-C', '.'], { cwd: ordner, input: execFileSync('git', ['archive', 'main', 'app/scripts', 'app/web-icons', 'app/package.json', 'app/wrangler.jsonc', 'prototype', 'CHANGELOG.md', 'CHANGELOG.de.md'], { cwd: wurzel, maxBuffer: 1e9 }) });
  module = join(ordner, 'app/node_modules'); symlinkSync(join(app, 'node_modules'), module, 'junction');

  console.log('\n1. Build'); node('Build', ['scripts/copy-web.mjs', 'web']); node('Build', ['scripts/web-app.mjs']);
  console.log('\n2. Test'); node('Test', ['scripts/web-test.mjs']);
  console.log(probe ? '\n3. Upload (dry run)' : '\n3. Upload'); node('Upload', [wrangler, 'deploy', ...probe ? ['--dry-run'] : []]);
  if (probe) console.log('\nDry run finished. Nothing was uploaded.');
  else {
    console.log('\n4. Compare the published files'); let v;
    // Cloudflare can take longer than half a minute until every new file is there
    for (let i = 0; i < 36; i++) { v = await vergleiche(join(ordner, 'app/web')); if (!v.falsch.length) break; await new Promise(r => setTimeout(r, 5000)); }
    if (v.falsch.length) abbruch(`Uploaded, but ${v.falsch.length} of ${v.alle} files differ at ${ZIEL}, e.g. ${v.falsch.slice(0, 3).join(', ')}`);
    console.log(`Done: all ${v.alle} files match. ${ZIEL}`);
  }
} catch (e) { console.error('\nAborted: ' + e.message); process.exitCode = 1; }
finally {
  if (module && existsSync(module)) rmdirSync(module); // only the link, not the packages behind it
  if (ordner) rmSync(ordner, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 });
}
