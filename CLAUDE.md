# Gartentierkompass – Arbeitsregeln für Claude

Website gartentierkompass.de (statisch). Der Python-Generator liegt in `_quelle/`, die fertige Website in `dist/`. Schwesterseite von vogelkompass.de; Neuerungen dort werden auf Wunsch übernommen, wenn sie hier sinnvoll sind.

## Gemeinsame Regeln aller Kompassseiten
Gilt gleich für Vogel-, Waldtier-, Meeres- und Gartentierkompass. Dieser Abschnitt ist in allen vier Repositories identisch; Änderungen in alle vier übernehmen.

- Betreiber: Nico Schober. Antworten auf Deutsch, Anrede „Nico“.
- Kein Entwurf: Änderungen direkt umsetzen, testen und auf `main` pushen. Erst dann „live“ melden, wenn die Änderung wirklich online ist (z. B. `/version.txt` oder die geänderte Seite abrufen), nicht schon nach dem Push.
- **Bedienbarkeit (UX/UI) ist Nico sehr wichtig** und wird bei jeder Änderung geprüft, auch bei reinen Text- oder CSS-Änderungen: `npm test` enthält `tests/kompass/bedienung.mjs` (in allen Repositories gleich: Links und Sprungmarken, Menüs mit Maus, Tastatur und Finger auch in niedrigen Fenstern, echte Bedienwege samt „Zurück“ und Suche, alle Seiten bei 320, 390 und 961 px). Nichts „live“ melden, solange er rot ist. Eine Korrektur an Navigation oder Layout immer in allen Kompassseiten prüfen und übernehmen.
- **Modellempfehlung zu Beginn:** Vor jeder Umsetzung Nico sagen, welches Modell dafür am besten und am effizientesten ist, mit kurzer Begründung (Richtwert: Sonnet für einzelne Text- und CSS-Änderungen, Opus für knifflige Bedienlogik, Fehlersuche und Arbeiten über mehrere Seiten).
- Bei jeder Änderung Barrierefreiheit (WCAG AA, axe hell und dunkel) und PageSpeed prüfen – das muss immer sein. **PageSpeed darf sich nie verschlechtern.**
- Barrierefreiheit (a11y) und UX sind bei jeder Änderung ganz wichtig. **In den DevTools dürfen keine Probleme zu finden sein:** keine Fehler oder Warnungen in der Konsole, keine Einträge unter „Probleme“ (Issues), keine fehlgeschlagenen Anfragen im Netzwerk, keine Beanstandungen von Lighthouse bei Barrierefreiheit und Best Practices. Deckt ein Test davon etwas nicht ab, im Browser von Hand prüfen und sagen, was nicht geprüft wurde.
- Design nur auf ausdrücklichen Wunsch ändern. Keine neuen Einblende-Animationen beim Laden (PageSpeed wertet ausgeblendeten Inhalt als nicht sichtbar); Vogel- und Meereskompass haben keine, Wald- und Gartentierkompass blenden ihre Tierkarten noch ein.
- Nie Dateien von Nico löschen. Dateien für Nico gehen in Google Drive.
- Tonalität: Tiere beobachten und ihnen helfen, nie „anlocken“.
- Werbung: Amazon-Partner-Tag `schobiwan-21`, Werbelinks mit * gekennzeichnet. Feedback nur per E-Mail-Link an info@nicoschober.com, kein Kontaktformular. Keine Cookies, kein Tracking.
- Commit als Nico: `git -c user.name="Nico Schober" -c user.email="info@nicoschober.com" commit …`
- Veröffentlicht wird nur `dist/` (`statichost.yml`: `public: dist`), Quellcode bleibt privat.
- Strukturdaten: Nico Schober überall mit derselben Kennung `https://nicoschober.com/#person`. Über-Seite nach dem Muster „Über den …: Macher, Quellen, Finanzierung“.
- Monatlicher Neubau am 1. jedes Monats per GitHub Actions (`.github/workflows/monatlich.yml`).
- Werbelinks und Bilder immer prüfen: richtiges Produkt, lieferbar, echtes Cover zur verlinkten Auflage. Nicht Prüfbares Nico nennen.
- Spartipp für Nico: zu jedem Prompt und am Ende jeder Aufgabe sagen, welches Modell reicht und wie er ohne Qualitätsverlust spart.

### Tests (gleicher Umfang auf allen vier Seiten)
- `npm test`: Seitentest mit echtem Browser über alle Seiten, hell und dunkel: Statuscode, Titel höchstens 70 Zeichen und keiner doppelt, Beschreibung 50–160 Zeichen, genau eine h1, Bilder, JSON-LD, interne Links, Skriptfehler, axe; außerdem kein seitliches Scrollen bei 320–1280 px. Dazu die eigenen Prüfungen der Seite.
- `npm run perf`: Leistungsbudget mit Lighthouse (Handy, wie PageSpeed Insights), 5 Seitentypen, Median aus 3 Läufen. Ziel wie beim Vogelkompass: 95 Punkte, LCP 2,5 s, Speed Index 2 s, Blockierzeit 250 ms, CLS 0,01. Wo eine Seite heute darunter liegt, steht ihr aktueller Stand als Untergrenze in der Konfiguration.
- Wald-, Meeres- und Gartentierkompass nutzen dafür dieselben Dateien `tests/kompass/serve.mjs`, `seiten.mjs` und `perf.mjs` (nur `kompass.config.mjs` ist je Seite verschieden). Der Vogelkompass prüft dasselbe mit `tests/e2e.mjs` und `tests/perf.mjs`.

## Ablauf je Änderung (alle Befehle im Ordner `_quelle/`)
1. `npm ci` (einmalig), dann `npm run build` (schreibt nach `../dist`)
2. `npm test` (Redaktionsregeln und Links mit `tools/check.py`, dann der gemeinsame Seitentest; Chrome-Pfad bei Bedarf über `CHROME=…`)
3. `npm run perf` (Leistungsbudget, Seiten und Grenzen in `tests/kompass/kompass.config.mjs`). Zum Vergleich auch den Stand vor der Änderung messen, die Punkte schwanken um etwa ±3.
4. Commit als Nico, dann `git push origin main`; `dist/` wird mit eingecheckt
5. Prüfen, dass die Änderung live ist (`https://gartentierkompass.de/version.txt`)

## Nützliches
- Automatische Prüfung: `.github/workflows/pruefung.yml` läuft bei jedem Push auf `main` (und bei Pull Requests) mit `npm test` und `npm run perf`. Ein roter Lauf heißt: Barrierefreiheit oder PageSpeed-Budget verletzt – vor weiteren Änderungen beheben. Die Veröffentlichung bei statichost hält er nicht auf. Auf GitHub gilt beim Leistungsbudget ein kleiner Messspielraum (`PERF_TOLERANZ`: 3 Punkte, 10 % Zeit, 0,01 CLS), lokal bleibt `npm run perf` streng. Läuft nur, wenn sich `dist/`, Tests oder Prüfskripte ändern (spart GitHub-Minuten).
- Aufbau und Redaktionsregeln: siehe `_quelle/README.md`.
- Gestaltung: `_quelle/css/site.css` bearbeiten, dann `npm --prefix tools/css run build` und neu bauen.
- Nach inhaltlichen Änderungen `STAND_ISO` und `STAND_DE` in `_quelle/gtk/config.py` anpassen.
- Startseite auf dem Handy (bis 760 px): Ohne Suche und Filter stehen nur 12 Arten da, der Rest kommt über „Alle … Arten anzeigen“. Der Verlaufseintrag (`history.state.alle`) merkt sich die offene Liste für „Zurück“. „Weiter entdecken“ zeigt dort nur Einträge mit `data-top` (6 Stück), der Rest kommt per Knopf; bei Saisonwechsel die Auswahl prüfen.
- Fotos werden als AVIF ausgeliefert (WebP als Rückfall). Nach neuen oder geänderten Fotos in `_quelle/`: `python3 -m tools.avif`.
- `tools/assets.py` nicht komplett ausführen: `main()` überschreibt die echten Fotos mit Platzhaltern.
