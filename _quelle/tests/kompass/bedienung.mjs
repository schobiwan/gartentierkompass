// Bedienungstest der Kompassseiten – in allen Repositories gleich. Prüft an der gebauten Website, was man beim Benutzen merkt:
//  1. alle Seiten: keine toten Links und Sprungmarken, keine doppelten Kennungen, kein roher Verweis-Code ([[…]])
//  2. Menüs mit Maus und mit Finger, auch in niedrigen Fenstern: öffnen, offen bleiben beim Klick, jeder Eintrag erreichbar, Escape
//  3. alle Seiten bei 320, 390 und 961 px: kein seitliches Scrollen, Überschriften, Produktnamen und Tabellenzellen laufen nicht über
// Aufruf: npm test (nach dem Build). Nur ein Teil: NUR=links|menues|breiten. Anderer Ordner: DIST=…
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';

const pw = await import('playwright-core').catch(() => import('playwright'));
const chromium = pw.chromium || pw.default.chromium;
const ROOT = process.env.DIST || ['../../dist', '../../../dist'].map(p => path.resolve(import.meta.dirname, p)).find(p => fs.existsSync(p));
const JS_ZIELE = ['/quiz/#ruf']; // Sprungmarken, die erst ein Skript auswertet
const TYP = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.avif': 'image/avif', '.woff2': 'font/woff2', '.png': 'image/png' };
let fehler = 0;
const ok = (liste, name) => {
  const u = [...new Set(liste)]; if (u.length) fehler++;
  console.log(u.length ? `✗ ${name}: ${u.length}\n    ${u.slice(0, 15).join('\n    ')}` : `✓ ${name}`);
};
const teil = t => !process.env.NUR || process.env.NUR === t;

const seiten = new Map();
for (const f of fs.readdirSync(ROOT, { recursive: true }).filter(f => f.endsWith('.html'))) {
  const html = fs.readFileSync(path.join(ROOT, f), 'utf8');
  if (!/http-equiv="refresh"/.test(html)) seiten.set('/' + f.replace(/index\.html$/, ''), html);
}

if (teil('links')) {
  const ids = new Map([...seiten].map(([u, h]) => [u, [...h.replace(/<script[\s\S]*?<\/script>/g, '').matchAll(/\sid="([^"]+)"/g)].map(m => m[1])]));
  const tot = [], doppelt = [], roh = [];
  for (const [u, h] of seiten) {
    ids.get(u).forEach((id, i, a) => { if (a.indexOf(id) !== i) doppelt.push(`${u} #${id}`); });
    if (/\[\[[a-z0-9/:.-]+\|/i.test(h)) roh.push(u);
    for (const [, href] of h.replace(/<script[\s\S]*?<\/script>/g, '').matchAll(/<a\b[^>]*?\shref="([^"]*)"/g)) {
      if (/^(https?:|mailto:|tel:)/.test(href)) continue;
      const z = new URL(href, 'http://x' + u), p = decodeURIComponent(z.pathname).replace(/index\.html$/, ''), anker = decodeURIComponent(z.hash.slice(1));
      if (seiten.has(p)) { if (anker && !ids.get(p).includes(anker) && !JS_ZIELE.includes(p + z.hash)) tot.push(`${p}#${anker} (auf ${u})`); }
      else if (!fs.existsSync(path.join(ROOT, p))) tot.push(`${p} (auf ${u})`);
    }
  }
  ok(tot, 'Links und Sprungmarken'); ok(doppelt, 'keine doppelten Kennungen'); ok(roh, 'kein roher Verweis-Code');
}

const server = http.createServer((req, res) => {
  let f = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (f.startsWith(ROOT) && fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!f.startsWith(ROOT) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYP[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const B = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({ executablePath: process.env.CHROME || process.env.CHROME_PATH || process.env.CHROMIUM_PATH || undefined });

async function menues() {
  const bad = [];
  const GROESSEN = [[961, 500, false], [1280, 600, false], [1440, 900, false], [320, 568, true], [390, 844, true], [844, 390, true], [1024, 768, true]];
  for (const [w, h, finger] of GROESSEN) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, hasTouch: finger, isMobile: finger, reducedMotion: 'reduce' });
    const page = await ctx.newPage();
    for (const u of ['/', '/arten/'].filter(u => seiten.has(u))) {
      const wo = `${w}×${h} ${u}`;
      const laden = async () => { await page.mouse.move(w - 2, h - 2); await page.goto(B + u, { waitUntil: 'networkidle' }); };
      await laden();
      const klein = await page.evaluate(() => [...document.querySelectorAll('.appnav a, .appnav button')]
        .filter(e => e.checkVisibility() && !e.closest('.mpanel, .mnav') && e.getBoundingClientRect().width > 1 && e.getBoundingClientRect().height < 40)
        .map(e => e.textContent.trim().slice(0, 30) || e.className));
      klein.forEach(n => bad.push(`${wo}: „${n}“ in der Leiste ist unter 40 px hoch`));
      const knoepfe = await page.evaluate(() => [...document.querySelectorAll('[data-menu], #navmenu')].filter(e => e.checkVisibility()).map(e => e.dataset.menu ? `[data-menu="${e.dataset.menu}"]` : '#navmenu'));
      for (const sel of knoepfe) {
        await laden();
        const knopf = page.locator(sel);
        if (finger) await knopf.tap(); else { await knopf.hover(); await page.waitForTimeout(250); await knopf.click(); }
        await page.waitForTimeout(300);
        const r = await page.evaluate(sel => {
          const t = document.querySelector(sel), m = document.getElementById(t.dataset.menu ? 'menu-' + t.dataset.menu : 'mnav');
          if (!m.checkVisibility()) return ['ist nach dem Klick zu'];
          const o = [], q = m.getBoundingClientRect();
          if (q.left < -1 || q.right > document.documentElement.clientWidth + 1) o.push('ragt seitlich aus dem Bild');
          for (const a of [...m.querySelectorAll('a')].filter(a => a.checkVisibility())) {
            a.scrollIntoView({ block: 'nearest', behavior: 'instant' });
            const r = a.getBoundingClientRect(), hit = document.elementFromPoint(r.left + Math.min(r.width / 2, 40), r.top + r.height / 2);
            if (!a.contains(hit)) { o.push(`Eintrag „${a.textContent.trim().slice(0, 30)}“ nicht erreichbar`); break; }
          }
          return o;
        }, sel);
        r.forEach(x => bad.push(`${wo} ${sel}: ${x}`));
        await page.keyboard.press('Escape'); await page.waitForTimeout(100);
        if (await page.evaluate(() => [...document.querySelectorAll('.mpanel, .mnav')].some(e => e.checkVisibility()))) bad.push(`${wo} ${sel}: schließt nicht mit Escape`);
      }
    }
    await ctx.close();
  }
  ok(bad, 'Menüs mit Maus und Finger');
}

async function breiten() {
  const quer = [], text = [];
  for (const width of [320, 390, 961]) {
    const ctx = await browser.newContext({ viewport: { width, height: 700 }, reducedMotion: 'reduce' });
    const page = await ctx.newPage();
    for (const u of seiten.keys()) {
      await page.goto(B + u, { waitUntil: 'load' });
      const r = await page.evaluate(() => ({
        quer: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        text: [...document.querySelectorAll('h1, h2, h3, .pname, .cmp td')]
          .filter(e => e.checkVisibility() && !e.closest('.sr-only') && e.clientWidth > 1 && e.scrollWidth > e.clientWidth + 2)
          .map(e => e.textContent.trim().slice(0, 30)),
      }));
      if (r.quer > 1) quer.push(`${width} ${u}: ${r.quer} px`);
      r.text.forEach(t => text.push(`${width} ${u}: „${t}“`));
    }
    await ctx.close();
  }
  ok(quer, 'kein seitliches Scrollen auf allen Seiten'); ok(text, 'Überschriften, Produktnamen und Zellen passen');
}

if (teil('menues')) await menues();
if (teil('breiten')) await breiten();
await browser.close(); server.close();
console.log(fehler ? `\n${fehler} Bedienungsprüfungen fehlgeschlagen` : '\nBedienung in Ordnung');
process.exit(fehler ? 1 : 0);
