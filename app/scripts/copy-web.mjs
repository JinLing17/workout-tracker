// Kopiert den Prototyp als einzige Quelle in die App und ersetzt die Online-Schrift durch eine lokale.
import { readFileSync, writeFileSync, mkdirSync, rmSync, copyFileSync, cpSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const app = join(dirname(fileURLToPath(import.meta.url)), '..');
const www = join(app, process.argv[2] == 'web' ? 'web' : 'www'); // web: Grundlage für web-app.mjs
const html = readFileSync(join(app, '..', 'prototype', 'index.html'), 'utf8');
const online = /<link rel="stylesheet" href="https:\/\/fonts\.googleapis\.com[^>]*>/;
if (!online.test(html)) throw new Error('Schrift-Link im Prototyp nicht gefunden');

rmSync(www, { recursive: true, force: true });
mkdirSync(www, { recursive: true });
copyFileSync(join(app, 'node_modules/@fontsource-variable/hanken-grotesk/files/hanken-grotesk-latin-wght-normal.woff2'), join(www, 'hanken.woff2'));
copyFileSync(join(app, '..', 'prototype', 'koerper.js'), join(www, 'koerper.js'));
copyFileSync(join(app, '..', 'prototype', 'en.js'), join(www, 'en.js'));
cpSync(join(app, '..', 'prototype', 'bilder'), join(www, 'bilder'), { recursive: true });
writeFileSync(join(www, 'index.html'), html.replace(online,
  '<style>@font-face{font-family:"Hanken Grotesk";src:url(hanken.woff2) format("woff2");font-weight:100 900}</style>'));
console.log(www + ' aktualisiert');
