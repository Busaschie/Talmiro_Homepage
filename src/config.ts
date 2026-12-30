// Schalter der Website.
// Menüpunkt "Stellen" in der Navigation (führt zu /jobs/). Erst auf true setzen, wenn die Stellenbörse live ist.
// Gilt auch für die Stellenseiten selbst (gleiche Kopfzeile wie die Startseite).
export const STELLEN_IN_NAVIGATION = false;

// Stellenbörse als Demo (true) oder echt (false). Bei true sind /jobs/ und /jobs/en/ reine Beispielseiten: noindex/nofollow (Meta-Tag der Vorlagen,
// X-Robots-Tag in .htaccess), robots.txt ohne Sitemap-Zeile und ohne Disallow (sonst sähen Suchmaschinen das noindex nicht), sichtbarer Hinweis auf jeder Seite, Bewerben führt zum Pilot-Formular statt
// zu einer E-Mail-Adresse. Bei false (echte Stellenbörse) wie bisher. Wirkt nach `npm run build`; Umstellen siehe README „Stellenbörse als Demo“.
export const STELLEN_DEMO = true;

// Absolute Adresse der Website (Stellenseiten liegen unter /jobs/ und brauchen absolute Links), siehe scripts/make-vorlagen.mjs
export const SITE = 'https://www.talmiro.de';

// Ab 1. Januar 2027: neuer Preis statt Jahresend-Angebot. Entscheidet das Datum beim Bauen, also danach einmal `npm run build` und dist/ hochladen.
// Vorher ansehen: Umgebungsvariable STAND_2027=1 (0 = alter Stand).
export const AB_2027 = process.env.STAND_2027 ? process.env.STAND_2027 === '1' : Date.now() >= Date.parse('2027-01-01T00:00:00+01:00');
