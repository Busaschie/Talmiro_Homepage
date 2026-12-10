// Bereitet die Screenshots für „Einblicke“ auf (wiederholbar):  npm run einblicke
//
//   Quellen: _entwurf/ui-hell|dunkel.png, ui-handy-hell|dunkel.jpg, verwaltung-hell|dunkel.png
//   Ausgabe: src/assets/einblicke/hell-laptop, dunkel-laptop, hell-handy, dunkel-handy, admin-hell, admin-dunkel (.webp)
//
// Oben wird die Fensterkante abgeschnitten, die Paare bekommen dieselbe Höhe (Seitenverhältnisse stehen in global.css).
// Auf den Bildern nur Testdaten und keine E-Mail-Adresse (der Benutzerblock der Verwaltung steht unten links).
import sharp from 'sharp';
import { existsSync, mkdirSync } from 'node:fs';

const QUELLE = '_entwurf';
const AUS = 'src/assets/einblicke';

const gruppen = [
  { oben: 3, hoehe: 930, bilder: [['ui-hell.png', 'hell-laptop'], ['ui-dunkel.png', 'dunkel-laptop']] },
  { oben: 4, bilder: [['ui-handy-hell.jpg', 'hell-handy'], ['ui-handy-dunkel.jpg', 'dunkel-handy']] },
  { oben: 6, bilder: [['verwaltung-hell.png', 'admin-hell'], ['verwaltung-dunkel.png', 'admin-dunkel']] },
];

mkdirSync(AUS, { recursive: true });

for (const g of gruppen) {
  const maße = [];
  for (const [quelle] of g.bilder) {
    const pfad = `${QUELLE}/${quelle}`;
    if (!existsSync(pfad)) throw new Error(`Quelle fehlt: ${pfad}`);
    maße.push(await sharp(pfad).metadata());
  }
  const hoehe = g.hoehe ?? Math.min(...maße.map((m) => m.height)) - g.oben;
  for (const [i, [quelle, ziel]] of g.bilder.entries()) {
    const pfad = `${QUELLE}/${quelle}`;
    const m = maße[i];
    await sharp(pfad).removeAlpha().extract({ left: 0, top: g.oben, width: m.width, height: hoehe }).webp({ lossless: true }).toFile(`${AUS}/${ziel}.webp`);
    console.log(`${ziel}.webp: ${m.width}x${hoehe}`);
  }
}
