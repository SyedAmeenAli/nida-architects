import { build } from 'esbuild'; import fs from 'node:fs'; import { wordSvg, I, ROOF } from './src/logo.js'; import { EARTH, HOUR_TEXT } from './src/copy.js';
fs.mkdirSync('site', { recursive: true }); for (const f of ['index.html', 'style.css']) fs.copyFileSync('src/' + f, 'site/' + f);
await build({ entryPoints: ['src/main.js'], bundle: true, minify: true, format: 'esm', outfile: 'site/main.js', target: 'es2022', legalComments: 'none', logLevel: 'warning' });
const d = (p, x, y, k) => 'M' + p.map(([a, b]) => `${((a - 113) * k + x).toFixed(1)} ${(b * k + y).toFixed(1)}`).join('L') + 'Z'; fs.writeFileSync('site/icon.svg', `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="#2438d6" d="M0 0h64v64H0z"/><path fill="#eef1ee" d="${d(I, 25.5, 19, .42)}${d(ROOF, 25.5, 19, .42)}"/><circle cx="49" cy="53" r="6" fill="#ffc928"/></svg>`);
fs.writeFileSync('site/plain.html', fs.readFileSync('src/plain.html', 'utf8').replace('{{LOGO}}', wordSvg()).replace('{{EARTH}}', EARTH.map((p) => `<p>${p}</p>`).join('')).replace('{{HOURS}}', HOUR_TEXT.map(([h, t]) => `<li>${t}</li>`).join('')));
console.log('site', (fs.statSync('site/main.js').size / 1024 | 0) + ' KB js');
