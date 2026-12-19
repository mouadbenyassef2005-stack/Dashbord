# utils

Hilfsskripte, die nicht zur App selbst gehören (entspricht `utils/` in tarteel-api).

| Datei | Zweck |
|---|---|
| `e2e-lektion.mjs` | Browser-Durchlauf des gesamten Lernpfads (Playwright). `npm run e2e` gegen den laufenden Server, oder gegen die Einzeldatei: `node utils/e2e-lektion.mjs "file:///pfad/arabisch-lektion-1.html" ./screenshots hash` |
| `standalone/` | Baut die App als **eine** HTML-Datei (offline, Aufnahmen eingebettet): `npm run build:html` |
