# Talmiro – Produktwebsite (talmiro.de)

Statische Website für die Software Talmiro (sprachgesteuertes CRM für Headhunter).
Eigenes Projekt, unabhängig von crm_agenten.

## Repository
- GitHub: https://github.com/Busaschie/Talmiro_Homepage.git (Remote `origin`, Branch `main`).
- Lokaler Ordner `homepage` ist das Arbeitsverzeichnis dieses Repos.
- Nicht ins Repo: `node_modules/`, `dist/`, `kontakt.config.php`, Zugangsdaten, `.env*`
  (über `.gitignore`).
- Pushen nur auf ausdrücklichen Auftrag von Niko.

## Technik
- Astro, statischer Build (`npm run build` → `dist/`), kein CMS, kein Tracking, keine Cookies.
- Schriften lokal (Josefin Sans), kein Google-Fonts-CDN.
- Einziges Server-Skript: `public/kontakt.php` (Formular → Mail). Konfiguration in
  `kontakt.config.php`, nie im Repo; Vorlage `kontakt.config.example.php`.
- Hosting: febas (statische Dateien + PHP). Upload von `dist/` per SFTP, Zugangsdaten nie im Projekt.

## Gestaltung
- Vorlage: `_entwurf/talmiro_entwurf.dc.html` (Aufbau und Texte verbindlich).
- Farben: fast schwarz-weiß. Grund #EFEDE8, Fläche #F8F7F4, Karten weiß, Titel und
  Knöpfe #141413; Petrol #0B6666 nur als sparsamer Akzent (Links, Fokus).
  Logo „T mit Kopf“ einfarbig #141413 (auf dunklem Grund #FFFFFF), Quelle `logo-entwuerfe/final.py`,
  Varianten und Regeln in `logo/`; Schriftzug-Verlauf #8A8780 → #141413 (dunkel → #FFFFFF).
- Barrierefreiheit: Kontrast ≥ 4.5:1, Fokus sichtbar, echte Buttons/Links/Labels,
  Handy ab 360 px ohne waagerechtes Scrollen.

## Texte
- Anrede durchgehend „Sie“, Deutsch, kurze klare Sätze.
- Nur Funktionen nennen, die es in Talmiro wirklich gibt; Geplantes als „in Vorbereitung“.
- Keine erfundenen Zahlen, Kundenstimmen oder Logos. Fehlende Angaben als [PLATZHALTER]
  und in `PLATZHALTER.md` pflegen.
- Datenschutz-/Rechtsaussagen nur nach Klärung; Impressum und Datenschutz vor dem
  Livegang rechtlich prüfen lassen.

## Arbeitsweise
- `stand.md` ist das Sitzungsprotokoll des Planungs-Chats; nur oben ergänzen, nichts löschen.
- Bestehenden, funktionierenden Code nicht neu aufbauen, nur ändern, was beauftragt ist.
- Vor jedem Commit: `npm run build` fehlerfrei, `php -l public/kontakt.php`.
- Commits mit klarer Nachricht; nicht pushen und nicht hochladen ohne ausdrücklichen Auftrag.
- Am Ende jedes Auftrags kurzer Bericht: was geändert, was offen, was Niko tun muss.
