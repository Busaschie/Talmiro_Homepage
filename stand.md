# Stand – Talmiro-Website

> Sitzungsprotokoll des Planungs-Chats. Neue Einträge oben, alte nie überschreiben.

## 2026-12-07 (Mo), zweiter Teil – Sitzung: Anmutung hell, schwarz-weiß

### Erledigt
- Neue Anmutung (Unterinstanz, danach mehrere Änderungsrunden), committet und gepusht (`71d2e56`, `cdd34f5`): warme Grau-Palette, weiße Karten mit 1-px-Linie und leichtem Schatten, schwarze vollrunde Knöpfe, „So funktioniert es“ und Footer neutral schwarz, Schrittnummern hellgrau, dunkler Modus ohne Blau, grauer Schimmer in Hero und FAQ.
- Logo und Schriftzug Grau → Schwarz (Logo-Datei selbst umgefärbt), Logo größer (72 × 52 px) bei gleicher Kopfzeilenhöhe; Icons, Navi-Unterstrich und gewählte Stufe schwarz.
- Hintergründe abwechselnd: Agenten und Pilot wie Kontrolle, FAQ auf Seitengrund. Video-Auswahl im Hero als flache Pille (30 px, Klickfläche 44 px).
- Favicon neu: nur Kopf mit Headset, schwarz auf Weiß (`?v=3`); `scripts/make-assets.mjs` erzeugt es aus `logo-talmiro.svg`.
- Stellenvorlagen fürs CRM neu erzeugt (letzte Sicherung `jobs/_vorlagen.bak-2026-12-07-161741`). `CLAUDE.md`: Farben angepasst.
- talmiro.de war während des Uploads kurz leer, danach mit Stand `71d2e56` wieder erreichbar.

### Entscheidungen
- Fast schwarz-weiß statt Navy/Petrol; Petrol nur noch als sparsamer Akzent (Links, Fokus, schwach im Rauch).
- `dist/_astro` ist nach jedem Build sauber; die Größe kommt von den Bildvarianten (PNG ca. 9 MB). Verkleinern auf WebP-Ersatz angeboten, nicht beauftragt.

### Offen
- Niko: Inhalt von `homepage/dist` erneut hochladen (Favicon, flachere Pille, schwächere Schatten fehlen live noch), danach Stellen im CRM „Erneut hochladen“; prüfen, ob `kontakt.config.php` noch auf dem Server liegt und das Formular sendet.
- Ordner `homepage/new` (ca. 2,5 GB) kann gelöscht werden (Verwechslungsgefahr mit `dist`).
- Screenshots unter „Einblicke“ noch cremefarben; Vorschaubild für soziale Netzwerke noch farbig; Stellenseiten wirken eckiger als die Startseite.
- Nicht geprüft: Lighthouse, axe, dunkler Modus nach den letzten Änderungsrunden, andere Browser.
- Evtl. läuft noch ein Vorschauserver auf Port 4321 (`npx astro preview stop`).
- `stand.md` (dieser Eintrag) und `jobs_ausgabe/` sind uncommittet.

## 2026-12-07 (Mo) – Sitzung (Planungs-Chat, Nachmittag)

### Erledigt
- Design-Ideen im Stil der Claude-App als Canvas „Talmiro Startseite Ideen im Claude-App-Stil“ erstellt (A Hero mit Vorschau-Karte, B Seite als Gespräch, C Stufen als Auswahl-Karte; Schrift Josefin Sans, warmgrauer Grund, schwarze Pillen-Knöpfe, petrolfarbener Schimmer unten). Nur Entwürfe, nichts an der Seite geändert.
- Auftrag für Claude Code geschrieben (Anmutung hell, schwarz-weiß wie die App, Layout unverändert); umgesetzt in `71d2e56` und `cdd34f5` (siehe Eintrag „zweiter Teil“ darüber).

### Entscheidungen
- Anordnung von Hero und übrigen Elementen bleibt wie jetzt; geändert wird nur die Anmutung (Farben, Knopfform, Rahmen, Schimmer).
- Schrift bleibt Josefin Sans (Noto Sans wurde nicht übernommen).
- Petrol nur noch als sparsamer Akzent (Fokus, Links, Icons, Schimmer); Wortmarke behält den Teal-Verlauf (Vorschlag, nicht bestätigt).

### Offen
- Umsetzung (`71d2e56`, `cdd34f5`) ansehen (Hell/Dunkel, Mobil, Kontrast); Radien und neutraler Dunkelmodus laut Eintrag darüber prüfen.
- Upload von `dist/` aus dem Eintrag „Gestaltung überarbeitet“ und weitere Punkte dort.
- Weiter: rechtliche Prüfung Impressum/Datenschutz, Untertitel, SVG-Logo, B-184, B-171, Lighthouse/axe.

## 2026-12-07 (Mo) – Sitzung: Gestaltung überarbeitet und ins Original übernommen

### Erledigt
- Stufen-Videos und Import-Text committet und gepusht (`cad5e6f`).
- Entwurf in `homepage/new` gebaut (per `.gitignore` ausgeschlossen), als Vorschau unter `/neu/` angesehen, dann ins Original übernommen, committet und gepusht (`a216a86`). `dist` war identisch mit der geprüften Vorschau.
- Schrift Josefin Sans (lokal), Überschriften einfarbig, helle Palette Navy/Petrol, Eckenradien halbiert (Handy-Rahmen, Kreise, Pillen unverändert), Abschnittsüberschriften 1000 px breit.
- Abschnittsüberschriften fahren beim Scrollen von links ein, der Text darunter 0,25 s später; Hero mit eigener Ladesequenz. Übrige Einblendungen entfernt.
- Hero: links nur Botschaft und Knöpfe; Video-Auswahl „Ein Ja · Auftrag · Absage · Vertrag“ am Handy (Desktop darüber, mobil darunter), Handygröße nach Fensterhöhe.
- Stufen als Umschalter (reines CSS, Radios) statt Karten; „ohne Neustart“ gestrichen.
- Preise 59 € / 109 € in Pilot und FAQ. `CLAUDE.md` Schriftzeile angepasst.
- Stellenvorlagen fürs CRM neu erzeugt (`npm run vorlagen`), alte in `jobs/_vorlagen.bak-2026-12-07`; Platzhalter und verlinkte Dateien geprüft, keine Stelle testveröffentlicht.

### Entscheidungen
- Josefin Sans statt Noto Sans; Poiret One probiert und verworfen (ein dünner Schnitt, klein schwer lesbar).
- Stufen sind drei wählbare Einstellungen, keine Abfolge: Umschalter statt verbundener Skala.

### Offen
- Niko: Inhalt von `homepage/dist` hochladen (nicht `new/dist-neu`), unter `/stabil/` auf dem Server nichts löschen; danach veröffentlichte Stellen im CRM „Erneut hochladen“; `/neu/` auf dem Server löschen.
- `jobs.css` wird ein Jahr gecacht: wiederkehrende Besucher der Stellenseiten sehen evtl. noch das alte Aussehen.
- Ordner `homepage/new` (ca. 2,5 GB) kann gelöscht werden.
- Autonomie: laut `autonomy.py` wirkt ein Stufenwechsel ohne Neustart, Niko sieht einen Neustart als nötig. Klären, was neu gestartet werden muss.
- Nicht geprüft: Lighthouse, axe, `prefers-reduced-motion`, andere Browser, mehrere Unterseiten. Bei sehr niedrigen Fenstern (ca. 620 px) wird das Hero-Handy unten angeschnitten. Screenshots unter „Einblicke“ haben noch cremefarbenen Hintergrund.
- `stand.md` (dieser Eintrag) und `jobs_ausgabe/` sind uncommittet.

## 2026-12-07 (Mo) – Sitzung (Planungs-Chat)

### Erledigt
- Seite mit dem Skill „Frontend Design“ durchgesehen (Live, hell und dunkel; Hero bis Pilot). Vorschläge: Verlauf-Wörter in Überschriften weg, helle Palette aus der Marke statt Creme/Terrakotta, Einblendungen nur im Hero, Stufen als zusammenhängende Darstellung. Umgesetzt in Claude Code (siehe Eintrag darüber, `a216a86`).
- Preis-Widerspruch (Pilot 59/109 € vs. FAQ 129/79 €) gefunden; im Commit `a216a86` in Pilot und FAQ auf 59/109 € vereinheitlicht.

### Entscheidungen
- Schrift: gewünscht war Noto Sans; Claude Code hat Josefin Sans gewählt (siehe Eintrag darüber). Falls Noto Sans doch gewollt ist, offen.

### Offen
- Hell-Modus: Mobil, Einblicke, Kontrolle, FAQ, Footer im Chat nicht angesehen; Nachfassen (Stufe 3) in der FAQ gegen die Stufenbeschreibung prüfen.
- Weiteres siehe Eintrag darüber.

## 2026-12-06 (So) – Sitzung: Import-Text und Stufen-Videos

### Erledigt
- Import-Text: FAQ „Kann ich meine bestehenden Kontakte übernehmen?“ nennt Kandidaten, Firmen und Ansprechpartner zusammen (CSV/Excel, Spaltenzuordnung, Probelauf, Dublettenprüfung, rückgängig); LinkedIn-Satz („folgt“) bleibt, Kennzeichen „In Vorbereitung“ entfällt. `Funktionen.astro`: Zeile „Bestand übernehmen“ unter „Kandidaten und Lebensläufe“. `PLATZHALTER.md`/`CLAUDE.md`: nichts zu ändern.
- Stufen-Videos (`Stufen.astro`, `global.css`): Knopf „Demo-Video ansehen (2 min 45 s / 2 min 14 s)“ nur bei Stufe 1 und 3; öffnet ein `<dialog>` im Handy-Rahmen (Seitenverhältnis wie Hero, oben abgeschnitten), Start mit Ton, Datei erst beim ersten Öffnen geladen, Schließen per X/Esc/Klick daneben pausiert, immer nur ein Video gleichzeitig (auch Hero-Vollfassung). Gebündeltes Skript, keine Inline-Skripte/-Styles.
- Dateien in `public/media/`: `stufe-1-voll.mp4` 27,1 → 3,7 MB, `stufe-3-voll.mp4` 23,4 → 3,0 MB (H.264 CRF 28, AAC 64k, faststart), Poster `stufe-1/3-poster.webp` (je ca. 14 KB).
- Hero: viertes Video „Ein Ja“ (Stufe 3) an erster Stelle; neu `stufe-3-vorschau.mp4/.webm` (je ca. 320 KB, 20 s stumm ab Sekunde 25, von Hand mit ffmpeg, nicht über `npm run video`); `.hero-video` mit `object-position: center bottom`. Hero wird auf Desktop nur ca. 17 px höher.
- Geprüft im Browser (gegen `dist`): Start mit Ton, Pause beim Schließen, Hero-Pause, 360 px ohne waagerechtes Scrollen, Konsole ohne Fehler; Build und `php -l` ok.

### Entscheidungen
- Video öffnet im eigenen Fenster (`<dialog>`) statt inline, auf Wunsch von Niko; damit gilt Esc = Schließen, Knopf mit `aria-haspopup="dialog"`.
- Stufen-Videos und Hero-Video „Ein Ja“ nutzen dieselbe Vollfassung und dasselbe Poster; nur die Vorschau ist eigen. Titel „Ein Ja“ ist ein Vorschlag.

### Offen
- Nicht committet, nicht gepusht: `Faq.astro`, `Funktionen.astro`, `Hero.astro`, `Stufen.astro`, `global.css` und sechs neue Dateien in `public/media/` (`stufe-1-voll.mp4`, `stufe-1-poster.webp`, `stufe-3-voll.mp4`, `stufe-3-poster.webp`, `stufe-3-vorschau.mp4`, `stufe-3-vorschau.webm`).
- Lighthouse (mobil/Desktop) und axe nicht gelaufen (nicht installiert, axe per CDN abgelehnt); CSP nicht gegen den echten Server getestet; Hell/Dunkel des Dialogs nicht geprüft.
- Niko: `dist/` hochladen inklusive der sechs neuen Dateien in `/media`; danach Lighthouse/axe auf der Live-Seite.
- Testserver auf Port 4399 (Python, `dist`) läuft noch.
- Offene Frage: Hero ohne eigene Vorschau (nur Poster, Vollfassung auf Klick)? Bisher nicht gewünscht, Skriptumbau nötig.

## 2026-12-06 (So) – Sitzung (Chat)

### Erledigt
- Stand geprüft: Repo (`main` = `origin/main`, letzter Commit `59f7a36` vom 03.12.) und Live-Seite talmiro.de im Browser; Live enthält den Stand vom 03.12. (drei Hero-Videos mit „Stufe 1“, Autonomiestufen, Agenten, Einblicke, Pilot, FAQ). `/media/auftrag-voll.mp4` ist nur der Download-Link, kein Fehler.
- `stand.md` um den Nachtrag 22.11.–03.12. ergänzt (siehe Eintrag darunter).
- Auftrag für Claude Code geschrieben; Umsetzung dort (siehe Eintrag darüber), uncommittet.

### Entscheidungen
- Import Firmen und Ansprechpartner läuft wie bei Kandidaten: CSV/Excel, Spaltenzuordnung, Probelauf, Dublettenprüfung, rückgängig machbar, Übernahme bei der Einrichtung. LinkedIn-Import folgt weiterhin.
- Stufen-Videos: Knopf nur bei Stufe 1 und 3, Start sofort mit Ton, Vollfassung erst beim Öffnen; geplant war ein eingeblendeter Bereich, umgesetzt wurde ein Dialogfenster (Entscheidung im Eintrag darüber).

### Offen
- Umsetzung aus Claude Code prüfen (Hell/Dunkel, Lighthouse, axe), dann committen, pushen, `dist/` hochladen (nur auf ausdrücklichen Auftrag).
- Uncommittet: `jobs_ausgabe/jobs/index.html`, `jobs/en/index.html`, `sitemap-jobs.xml` (kleine Änderungen, vermutlich CRM-Ausgabe).
- FAQ „Nachfassen beim Kunden (Stufe 3)“ gegen Stufenbeschreibung prüfen (Antworten live nicht aufgeklappt geprüft); Mobilansicht live nicht geprüft.
- Weiter von 20.11.: rechtliche Prüfung Impressum/Datenschutz, Untertitel, SVG-Logo, B-184, B-171.

## 2026-12-06 (So) – Nachtrag 22.11.–03.12. (aus dem Git-Verlauf)

### Erledigt
- 22.11.: Abschnitt „Agenten, die mitdenken“ (`e940670`); FAQ „Wo liegen meine Daten?“ wieder eingeblendet, Serverstandort/Datenfrage in PLATZHALTER.md erledigt (`1b9c512`); neues Logo (Bildmarke, Wasserzeichen, Favicons, OG-Bild) (`72aed04`); Stellenbörse mit Liste, Suche, Chips, Vorschau und Detailseite (`596caad`).
- 24.11.: Warmes Design (`93262a8`); README-Updates.
- 30.11.: Neues Hero-Video mit Erklärtext, FAQ zu Störungen und Import, zwei Kontroll-Karten, Instagram-Links, Datenschutz Abschnitt 5 (`c3351b2`, `d6f291f`).
- 01.–02.12.: Hero mit drei Videos zur Auswahl im Handy, Video-Knöpfe überarbeitet; Abgleich bei Neuzugang und Tageshinweis unter „Schon heute“, Funktionsliste ergänzt, Agenten-Raster zweispaltig (`95f59da`, `a0df975`, `50c3318`, `fe1f5f6`).
- 03.12.: Abschnitt Autonomiestufen, Texte zu Kontrolle und FAQ ans CRM-Verhalten angeglichen, Stufe 3 positiver formuliert, Demo-Videos als Stufe 1 gekennzeichnet (`0a6d9bd`, `9089280`, `63b1f29`, `59f7a36`). Alles gepusht.

### Entscheidungen
- Keine neuen belegt (Nachtrag nur aus Commit-Nachrichten).

### Offen
- Uncommittet: `jobs_ausgabe/jobs/index.html`, `jobs/en/index.html`, `sitemap-jobs.xml` (kleine Änderungen, vermutlich CRM-Ausgabe).
- Live-Abgleich 06.12. (Browser): talmiro.de enthält den Stand vom 03.12. (drei Videos mit „Stufe 1“, Autonomiestufen, Agenten, Einblicke, Pilot/FAQ). `/media/auftrag-voll.mp4` ist nur der Download-Link, kein Fehler. FAQ „Nachfassen (Stufe 3)“ nicht geprüft (Antworten eingeklappt).
- Offene Punkte vom 20.11. prüfen (Rechtsprüfung Impressum/Datenschutz, Untertitel, SVG-Logo, B-184, B-171).

## 2026-11-20 (Fr) – Sitzung 3

### Erledigt
- `1e0cf0c`: `kontakt.php` sucht die Konfiguration zuerst in `/var/www/<kunde>/priv/talmiro/` (febas), dann wie bisher. Formular live eingerichtet und getestet (PHP 8.4, `mail()` erlaubt, `log_errors` an, Config in `priv/talmiro`, Testskripte vom Server entfernt).
- Upload mit neuer Struktur: Weiterleitung `/jobs/…` → `/stelle-vergeben/` bzw. `/en/position-filled/` live geprüft, alte `vergeben.html` auf dem Server gelöscht.
- `7f556cc`: Funktionsgruppe „In Ihrem Design“ (Weboberfläche/Verwaltung mit Logo, Farben, Schriften; Stellenseiten im Design der Kunden-Website); Pilot „Einrichtung in Ihrem Design …“; FAQ: Claude-Tarife (Pro/Max, mit echten Daten Team mit Auftragsverarbeitung), neue Frage „Sieht Talmiro aus wie mein Unternehmen?“, „Wo liegen meine Daten?“ ausgeblendet; littlewebman.de in Impressum/Datenschutz verlinkt (neuer Tab). Gepusht.
- febas hat Server-Logs 7 Tage bestätigt.

### Entscheidungen
- Konfiguration des Formulars liegt in `priv/talmiro` (nicht im gemeinsamen `htdocs`); `ratelimit_dir` leer (Temp-Ordner).
- FAQ in Wir-Form; Rechtstexte in Ich-Form.

### Offen
- `7f556cc` bauen und hochladen (falls noch nicht geschehen), live ansehen.
- FAQ „Wo liegen meine Daten?“ nach Klärung Hosting/AVV wieder einblenden.
- Untertitel: wartet auf evtl. neues Video; SVG-Logo: wartet auf evtl. geändertes Logo.
- CRM-Seite: Demo-Stelle auf talmiro.de (B-184); Logo „almiro“ im hellen Admin, „CRM“ → „Talmiro“, danach Screenshots/Video neu; `BLOCKED` mit `jobs/vergeben.html`.
- Rechtliche Prüfung von Impressum/Datenschutz (empfohlen).

## 2026-11-20 (Fr) – Sitzung 2

### Erledigt
- `6764b1f`: Einblicke mit neuen Screenshots, neue Gruppe „Verwaltung“ (Admin hell/dunkel); Preise in Pilot und FAQ (129 €/Monat, Einrichtung 390 €; Pilot: Einrichtung frei, 3 Monate kostenlos, danach 79 €/Monat für 12 Monate, monatlich kündbar; Hinweis § 19 UStG).
- `9d0ad4f`: Impressum und Datenschutz in der verbindlichen Fassung (Ich-Form; Postfach bei febas, kein Drittland, localStorage-Hinweis, Ratenlimit korrekt beschrieben, Art. 22); Checkbox „zur Kenntnis genommen“; Kontakt-E-Mail auf der Fehlerseite.
- Stellenbörse `/jobs/` als Demo (`ea426ad`, `3686f4d`, `057301e`, andere Sitzung).
- `c08a2a4`: `npm run build` fasst `/jobs` nicht mehr an (Vorlagen nur mit `npm run vorlagen`); vergeben-Seiten nach `/stelle-vergeben/` und `/en/position-filled/`; Einblicke-Dialog mit unscharfem Vorschaubild und Vorladen; Preload für zwei Schriften. Alles gepusht.
- Langsame Live-Seite untersucht: Code in Ordnung, Ursache war Nikos Leitung/WLAN (mobil schnell).
- Formular-Voraussetzungen geklärt: PHP 8.4 passt (ab 8.1), `mail()` erlaubt, Konfiguration über dem Webroot.

### Entscheidungen
- Kleinunternehmer: keine USt.
- Upload mit WebStorm „Sync with Deployed“; Remote-Ordner `/jobs` ausgeschlossen; „Delete target items…“ bleibt aus, „Confirm deleting“ an.
- `/jobs/` gehört dem CRM; die Website liefert dort nichts mehr.

### Offen
- Nach dem Upload: `/jobs/gibt-es-nicht.html` und `/jobs/en/gibt-es-nicht.html` prüfen (Apache-`<If>`), danach alte `/jobs/vergeben.html` und `/jobs/en/vergeben.html` auf dem Server löschen.
- `kontakt.config.example.php` aus `public/` in den Projektstamm verschieben (Auftrag geschrieben, noch nicht umgesetzt); WebStorm: `dist` nicht mehr ausgeschlossen, Mapping auf `dist`.
- Kundenseiten und Stellenseiten im Design des Kunden: auf der Seite aufnehmen – Niko klärt, welche Seiten und was angepasst wird.
- Formular live: `kontakt.config.php` anlegen, SPF/DKIM prüfen, Testversand.
- Server-Logs 7 Tage bei febas bestätigen; Impressum/Datenschutz rechtlich prüfen lassen (empfohlen).
- CRM: Logo im hellen Admin („almiro“), Oberfläche „CRM“ → „Talmiro“, danach Screenshots/Video neu (Demo-Benutzer statt „Niko“); Sperrliste `BLOCKED` enthält noch `jobs/vergeben.html`.
- Weiterhin: Untertitel `demo-video.de.vtt`, SVG-Logo, CRM-Import (B-171).

## 2026-11-20 (Fr)

### Erledigt
- `7844aa5`: warmer heller Modus, dunkler Modus mit Umschalter, Farben als Variablen.
- `41ecf83`: „So funktioniert es“ hell #0f4747 / dunkel #1a2524; h1/h2 der Startseite mit Logo-Verlauf (nicht in „So funktioniert es“); Datenschutz: Hosting (febas, Server-Logs 7 Tage, AVV) und „Externe Dienste und Schriftarten“ (kein Tracking, Schriften lokal).
- `ea0f301`: Unterlängen bei Verlauf-Überschriften nicht mehr abgeschnitten (Polster + box-decoration-break, Hero line-height 1,1).
- `23f06f5`: fremdes Platzhalter-Video (TikTok) aus der Historie entfernt; Demo-Video mit Ton im Hero (stumme Vorschau in Schleife, „Mit Ton ansehen“ lädt Vollfassung erst bei Klick); Logo-Wasserzeichen im Hero; Abschnitt „Einblicke“.
- `e183368`: neues Demo-Video (626×1050, Handy-Bildschirm auf Videoformat), vier Screenshots in „Einblicke“ (Oberfläche hell/dunkel, Laptop/Handy; Statusleisten der Handy-Bilder abgeschnitten). Laut Niko funktioniert alles.

### Entscheidungen
- Video: Autoplay nur stumm; Ton nur auf Klick, Vollfassung mit `preload="none"`; Untertitel-Track erst ausliefern, wenn Text vorliegt.
- „Einblicke“ zeigt die Weboberfläche in Hell und Dunkel statt Admin/Oberfläche; Screenshots und Video nur mit Testdaten.
- Datenschutzseite in Ich-Form wie geliefert.

### Offen
- Uncommittet: Änderungen von Niko in `src/pages/datenschutz.astro` und `impressum.astro`.
- Push-Stand prüfen (`main` hat kein Upstream eingerichtet); vor dem Push sicherstellen, dass kein fremdes Material im Repo liegt.
- Untertitel (`public/media/demo-video.de.vtt`) mit dem gesprochenen Text füllen.
- Oberfläche zeigt noch „CRM“ statt „Talmiro“ (Änderung in der Software, danach Screenshots/Video neu).
- Performance mobil prüfen (Video + Rauch); Test auf echtem Handy, Firefox/Safari.
- Weiterhin: PLATZHALTER.md (Impressum/Datenschutz rechtlich prüfen, Preis, Tarif-Empfehlung, Formular-Empfänger, Zielpfad febas), SVG-Logo, DNS/Upload/Formular-Test, CRM-Import (B-171).

## 2026-11-19 (Do) – Sitzung 2

### Erledigt
- `d04033d` (gepusht): Hero-Text oben bündig mit Mockup; Scroll-Reveal und Rauch-Effekt (WebGL2) von littlewebman.de übernommen, Rauch in Talmiro-Farben über dem Inhalt (multiply), INTENSITY 0.10; Hero, FAQ, Kontrolle dunkler (#E9EFF4), Kicker #0B6B6B für Kontrast; Header sticky, halbtransparent mit Blur; Scroll-Spy-Unterstreichung in der Navi; Footer-Link littlewebman mit `_blank`.
- `949fba6` (noch nicht gepusht): mobiles Menü (Hamburger ≤ 640 px, sticky, barrierefrei); Inline-Script nach `public/js/reveal-init.js` ausgelagert, CSP-Hash entfernt (`script-src 'self'`); Rauch auch auf Touch mit reduzierter Auflösung (64/256/10), Pause bei unsichtbarem Tab; README-Kodierung repariert.
- Prüfungen: Build, `php -l`, Lighthouse mobil 99–100 / Desktop 100, CLS 0, axe ohne Verstöße, CSP ohne Konsolenfehler.

### Entscheidungen
- Keine Inline-Skripte und keine Inline-Styles (CSP ohne Hash).
- Rauch dezent, auf Desktop und Touch; aus bei reduzierter Bewegung und ohne WebGL2.
- Kaputte README-Fassung in der Historie von `d04033d` bleibt, keine Historien-Umschreibung.

### Offen
- Test auf echtem Handy (Menü, Wischen/Scrollen mit Rauch), danach `949fba6` pushen.
- Weiterhin: Platzhalter laut PLATZHALTER.md, SVG-Logo, DNS/Upload/Formular-Test bei febas, CRM-Import (B-171).

## 2026-11-19 (Do)

### Erledigt
- Produktname **Talmiro** festgelegt, Domain `talmiro.de` registriert; Logo (JPG) vorhanden.
- Design-Entwurf der Landingpage erstellt (Canvas „Talmiro – Landingpage Entwurf“), Vorlage in `_entwurf/`.
- Astro-Projekt gebaut (`244cd84`): Startseite, Impressum, Datenschutz (Gerüst), Danke, Fehler, 404; lokale Schriften; `kontakt.php` mit Honeypot, Ratenlimit, Prüfungen; `.htaccess` mit Security-Headern; README, PLATZHALTER.md, CLAUDE.md. Repo `Busaschie/Talmiro_Homepage`.

### Entscheidungen
- Statische Seite mit Astro, Hosting bei febas; nur das Formular läuft über PHP, kein fremder Formulardienst, kein Tracking, keine Cookies.
- Ziel der Seite: Pilotkunden gewinnen („Pilotplatz anfragen“), noch kein Verkauf.
- Anrede durchgehend „Sie“; nur vorhandene Funktionen nennen, Geplantes als „in Vorbereitung“; offene Angaben als Platzhalter.
- Befehle im Planungs-Chat: „homepage“ = Stand lesen, „stop“ = Stand schreiben.

### Offen
- Platzhalter laut PLATZHALTER.md (Impressum/Datenschutz rechtlich prüfen, Preis, Tarif-Empfehlung Claude, Hosting/Auftragsverarbeitung, Formular-Empfänger, Zielpfad febas).
- Logo als SVG mit transparentem Hintergrund.
- DNS `talmiro.de` auf febas, Upload, Testversand des Formulars.
- Import aus Fremdsystem im CRM (B-171), damit die FAQ-Antwort zur Datenübernahme stimmt.
