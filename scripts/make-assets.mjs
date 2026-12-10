// Erzeugt die Favicons aus src/assets/logo-favicon.svg (Quelle: logo-entwuerfe/final.py).
// Aufruf: npm run assets   (nur nötig, wenn sich das Logo ändert)
import sharp from 'sharp';
import { readFileSync, writeFileSync } from 'node:fs';

// Favicons: Kleinversion des Zeichens, schwarz auf weißem, abgerundetem Grund.
const logo = readFileSync('src/assets/logo-favicon.svg', 'utf8');
const inhalt = logo.slice(logo.indexOf('</title>') + 8, logo.lastIndexOf('</svg>'));
const favicon = (px) =>
  `<svg xmlns="http://www.w3.org/2000/svg" width="${px}" height="${px}" viewBox="-12 -12 280 280">` +
  `<rect x="-12" y="-12" width="280" height="280" rx="50" fill="#ffffff"/>${inhalt}</svg>`;
const png = (s) => sharp(Buffer.from(favicon(s))).png().toBuffer();
const p16 = await png(16), p32 = await png(32), p48 = await png(48), p180 = await png(180);
writeFileSync('public/favicon-32.png', p32);
writeFileSync('public/apple-touch-icon.png', p180);
writeFileSync('public/favicon.svg', favicon(64) + '\n');

// favicon.ico mit PNG-Einträgen 16/32/48
const imgs = [[16, p16], [32, p32], [48, p48]];
const head = Buffer.alloc(6); head.writeUInt16LE(1, 2); head.writeUInt16LE(imgs.length, 4);
let offset = 6 + 16 * imgs.length;
const dirs = imgs.map(([s, b]) => {
  const d = Buffer.alloc(16);
  d[0] = s; d[1] = s; d.writeUInt16LE(1, 4); d.writeUInt16LE(32, 6);
  d.writeUInt32LE(b.length, 8); d.writeUInt32LE(offset, 12);
  offset += b.length; return d;
});
writeFileSync('public/favicon.ico', Buffer.concat([head, ...dirs, ...imgs.map(([, b]) => b)]));
console.log('Assets erzeugt.');
