#!/usr/bin/env node
// HTML şablonunu tam piksel boyutunda PNG'ye çevirir.
// Kullanım: node sablon_render.js <sablon.html> <cikti.png> [GxY|-] [veri.json]
//  - Boyut verilmezse (veya "-") şablondaki <meta name="boyut" content="1080x1350"> kullanılır.
//  - veri.json verilirse şablondaki {{anahtar}} alanları doldurulur (HTML kaçışlı).
//  - Şablonda data-sayfa bölümleri varsa her biri ayrı PNG olur (carousel): cikti_1.png, cikti_2.png ...
//  - data-metin="ad" olan kutularda taşma varsa uyarı verir.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [, , sablon, cikti, boyutArg, veriYolu] = process.argv;
if (!sablon || !cikti) {
  console.error('Kullanım: node sablon_render.js sablon.html cikti.png [GxY|-] [veri.json]');
  process.exit(1);
}
const kac = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

let html = fs.readFileSync(sablon, 'utf8');
if (veriYolu && veriYolu !== '-') {
  const veri = JSON.parse(fs.readFileSync(veriYolu, 'utf8'));
  html = html.replace(/\{\{\s*([\w.-]+)\s*\}\}/g, (m, k) => (k in veri ? kac(veri[k]) : m));
}
const eksik = [...new Set([...html.matchAll(/\{\{\s*([\w.-]+)\s*\}\}/g)].map((m) => m[1]))];
if (eksik.length) console.error('UYARI: doldurulmamış alanlar: ' + eksik.join(', '));

const meta = html.match(/<meta name="boyut" content="(\d+)x(\d+)"/);
const boyut = boyutArg && boyutArg !== '-' ? boyutArg : meta ? `${meta[1]}x${meta[2]}` : '1080x1080';
const [w, h] = boyut.split('x').map(Number);

(async () => {
  const tarayici = await chromium.launch();
  const sayfa = await tarayici.newPage({ viewport: { width: w, height: h } });
  // Göreli varlık yolları (logo, görsel) şablonun klasörüne göre çözülsün diye geçici dosyadan aç
  const gecici = path.join(path.dirname(path.resolve(sablon)), `.render_${process.pid}.html`);
  fs.writeFileSync(gecici, html);
  try {
    await sayfa.goto('file://' + gecici, { waitUntil: 'networkidle' });
    await sayfa.evaluate(() => document.fonts.ready);
    const ext = path.extname(cikti) || '.png';
    const kok = cikti.slice(0, cikti.length - path.extname(cikti).length);
    const adet = await sayfa.evaluate(() => document.querySelectorAll('[data-sayfa]').length);
    const tasmaKontrol = () => sayfa.evaluate(() =>
      [...document.querySelectorAll('[data-metin]')]
        .filter((e) => e.offsetParent !== null && (e.scrollHeight > e.clientHeight + 12 || e.scrollWidth > e.clientWidth + 4))
        .map((e) => e.dataset.metin));
    const tasanlar = [];
    if (adet) {
      for (let i = 0; i < adet; i++) {
        await sayfa.evaluate((i) => document.querySelectorAll('[data-sayfa]').forEach((el, j) => { el.style.display = j === i ? '' : 'none'; }), i);
        const yol = `${kok}_${i + 1}${ext}`;
        await sayfa.screenshot({ path: yol, clip: { x: 0, y: 0, width: w, height: h } });
        (await tasmaKontrol()).forEach((t) => tasanlar.push(`${i + 1}. sayfa: ${t}`));
        console.log(yol);
      }
    } else {
      await sayfa.screenshot({ path: cikti, clip: { x: 0, y: 0, width: w, height: h } });
      tasanlar.push(...(await tasmaKontrol()));
      console.log(cikti);
    }
    if (tasanlar.length) console.error('UYARI: metin taşıyor -> ' + tasanlar.join(', '));
  } finally {
    fs.unlinkSync(gecici);
    await tarayici.close();
  }
})();
