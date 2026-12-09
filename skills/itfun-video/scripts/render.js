// Rendu itfun-video.
//   node render.js <dossier_projet> --preview 2.5,8,14   -> preview/sheet.png (planche contact) + erreurs console
//   node render.js <dossier_projet>                      -> video_silent.mp4 (1080x1920, 30 i/s)
// Nécessite : playwright (préinstallé ou npm i playwright), ffmpeg. Lit video.json et timeline.json.
// Playwright local, sinon installation globale (npm i -g playwright)
let chromium;
try { ({ chromium } = require('playwright')); }
catch { const g = require('child_process').execSync('npm root -g').toString().trim(); ({ chromium } = require(require('path').join(g, 'playwright'))); }
const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');

const proj = path.resolve(process.argv[2] || '.');
const pi = process.argv.indexOf('--preview');
const preview = pi > 0 ? process.argv[pi + 1].split(',').map(Number) : null;
const FPS = 30;

const video = JSON.parse(fs.readFileSync(path.join(proj, 'video.json'), 'utf8'));
const tl = fs.readFileSync(path.join(proj, 'timeline.json'), 'utf8');
// Chromium de Playwright ne lit pas le H.264 : convertir les clips .mp4/.mov en .webm (VP9).
for (const sc of video.scenes) {
  const m = sc.media; if (!m || !/\.(mp4|mov)$/i.test(m.src)) continue;
  const src = path.resolve(proj, m.src), webm = src.replace(/\.(mp4|mov)$/i, '.webm');
  if (!fs.existsSync(webm)) execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', src, '-an', '-c:v', 'libvpx-vp9', '-b:v', '4M', '-deadline', 'realtime', '-cpu-used', '8', webm]);
  m.src = path.relative(proj, webm);
}
const engine = fs.readFileSync(path.join(__dirname, 'engine.html'), 'utf8');
const cartoon = fs.readFileSync(path.join(__dirname, 'cartoon.js'), 'utf8');
fs.writeFileSync(path.join(proj, '.index.html'), engine.replace('<!--CARTOON-->',
  () => `<script>window.__VIDEO=${JSON.stringify(video)};window.__TL=${tl};</script>\n<script>${cartoon}</script>`));

(async () => {
  // Chromium de Playwright, sinon Google Chrome installé (macOS 13 et plus anciens : Chromium non pris en charge)
  let b; try { b = await chromium.launch(); } catch (e) { b = await chromium.launch({ channel: 'chrome' }); }
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const errs = []; p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.join(proj, '.index.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.querySelectorAll('video')].map(v => v.readyState >= 1 ? 0 : new Promise(r => { v.onloadedmetadata = r; v.onerror = r; }))));
  const frame = t => p.evaluate(async t => {
    window.render(t);
    await Promise.all([...document.querySelectorAll('video')].filter(v => v.seeking).map(v => new Promise(r => v.addEventListener('seeked', r, { once: true }))));
  }, t);
  const END = await p.evaluate(() => window.END);
  fs.writeFileSync(path.join(proj, 'events.json'), JSON.stringify(await p.evaluate(() => window.__events())));
  if (preview) {
    const dir = path.join(proj, 'preview'); fs.mkdirSync(dir, { recursive: true });
    const files = [];
    for (const t of preview) { await frame(t); const f = path.join(dir, `t${t}.png`); await p.screenshot({ path: f }); files.push(f); }
    const args = ['-y', '-loglevel', 'error']; files.forEach(f => args.push('-i', f));
    args.push('-filter_complex', `${files.map((_, i) => `[${i}]`).join('')}hstack=${files.length},scale=${Math.min(2400, 300 * files.length)}:-1`, path.join(dir, 'sheet.png'));
    if (files.length > 1) execFileSync('ffmpeg', args); else fs.copyFileSync(files[0], path.join(dir, 'sheet.png'));
    console.log(`preview/sheet.png (${files.length} images). Durée totale ${END.toFixed(2)} s.`);
  } else {
    const N = Math.ceil(END * FPS);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '' + FPS, '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', path.join(proj, 'video_silent.mp4')]);
    for (let i = 0; i < N; i++) {
      await frame(i / FPS);
      const buf = await p.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 300 === 0) console.log(`${i}/${N}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
    console.log(`done ${END.toFixed(2)} s -> video_silent.mp4`);
  }
  if (errs.length) console.log('ERREURS PAGE :\n' + [...new Set(errs)].join('\n'));
  await b.close();
})();
