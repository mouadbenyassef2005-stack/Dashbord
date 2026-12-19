# Schwerdt-Bau Website (Konzept C „Wegweiser“)

Statische Website, ohne Framework, ohne externe Dienste. Schriften (Barlow Condensed, Public Sans) liegen selbst gehostet unter `site/assets/fonts`.

## Ansehen
```bash
cd schwerdt-bau/site && python3 -m http.server 8000
# dann http://localhost:8000
```

## Neu bauen
Inhalte stehen in `build.py` (Leistungen, Stellen, Projekte, Kontaktdaten). Danach:
```bash
python3 build.py          # Vorschau, mit sichtbaren Markern „Angabe folgt“
python3 build.py --live   # Livegang: Marker ausgeblendet
```

## Noch offen (nichts davon ist erfunden, die Seite zeigt es in der Vorschau als „Angabe folgt“)
1. **Fotos** (alle Platzhalter): Udo, Team, Bohrgerät, Baustellen, 3 Projekte vorher/nachher. Projekte in `PROJECTS` in `build.py` eintragen, dann erscheinen Projektseiten und der Startseiten-Abschnitt automatisch.
2. **Adresse klären:** Orffweg 2a in Waltrop (Impressum) oder Von-Hofmann-Straße 33 in Castrop-Rauxel (Karte der alten Seite). Name, Adresse, Telefon müssen überall gleich sein, auch bei Google.
3. **Karriere:** konkrete Stellen, Lohn, Arbeitszeit, Anfahrt, Urlaub, Schlechtwetter, Weiterbildung, Team-Zitate. Danach `JobPosting`-Daten ergänzen (Google Jobs).
4. **Über uns:** Gründungsjahr, Werdegang, Teamgröße, Maschinenliste. Bestätigen, ob die Anlage GRUNDOBORE 200S dem Betrieb gehört.
5. **Einsatzgebiet** (Radius oder Orte) und der **Ablauf** (Besichtigung vor Ort ja/nein).
6. **Formulare:** Aktuell öffnet sich das E-Mail-Programm. Für echten Versand `FORM_ENDPOINT` in `build.py` auf einen Formular-Dienst setzen.
7. **E-Mail-Adresse** `info@schwerdt-bau.de` statt Gmail einrichten.
8. **Recht:** Impressum (aus der alten Seite übernommen, auf § 5 DDG angepasst) und Datenschutz (nur Gerüst, Hosting-Angaben fehlen) vor Livegang prüfen lassen.
9. **Weiterleitungen:** `site/_redirects` leitet alte Adressen um (Netlify/Cloudflare-Pages-Format). Beim anderen Hoster entsprechend umsetzen.
