## Mitarbeit

Qaidah ist eine Lern-App für deutschsprachige Erwachsene, die Arabisch lesen lernen. Hilfe ist willkommen: bei Inhalten, Aufnahmen, Tests und Code.

## Los geht's
```bash
npm install
npm run dev          # http://localhost:3000
npm test && npm run typecheck && npm run lint && npm run build
```

## Aufbau (nach dem Vorbild von tarteel-api)
| Ordner | Rolle | Vorbild in tarteel-api |
|---|---|---|
| `qaidah/` | Projekt-Paket: Einstellungen, `.env.example` | `tarteel/` |
| `app/` | Seiten und Routen (Next.js) | `tarteel/urls.py` |
| `kurs/` | Lerninhalte: Buchstaben, Vokale, Lernpfad (`data/`), Tests | `quran/` |
| `evaluation/` | Auswertung: Aufgaben, Kompetenzen, Wiederholungsplan, Handschrift | `evaluation/` |
| `lernpfad/` | Oberfläche des Lernpfads (`views/`, `ui/`, `store.tsx`) | `restapi/` |
| `audio/` | Aufnahmen, Player, Selbstaufnahme | `iqra/` |
| `templates/` | App-Rahmen, UI-Bausteine, Design-System | `templates/` |
| `utils/` | Hilfsskripte (E2E, Einzeldatei-Build) | `utils/` |
| `docs/` | Dokumentation und Begründungen | Wiki |

Jede Fach-App hat ihre Tests im eigenen Ordner `tests/`.

## Konventionen

#### Pull Requests
Neue Branches heißen `<benutzername>/<thema>`. Schreibe verständliche Commit-Nachrichten und nenne betroffene Issues. Ein PR wird von den Maintainern geprüft und danach in `main` übernommen. Alle Prüfungen (Tests, Typen, Lint, Build) müssen grün sein, siehe `.github/workflows/ci.yml`.

#### Dokumentation
Änderungen werden in `docs/` begründet (Problem, Änderung, Grundlage, erwarteter Nutzen, Überprüfung). Fachliche Aussagen zu Arabisch, Aussprache und Aufnahmen müssen von einer arabischsprachigen Person geprüft sein, siehe `docs/PHONETIK-PRUEFLISTE.md`.

#### Fachliche Regeln
- Alif ist hier ein Dehnungsbuchstabe und Nicht-Verbinder, kein Konsonant.
- Kontextformen nie per `font-feature-settings: init/medi/fina` erzwingen.
- Der erste Lernpfad enthält keine Wörter, langen Vokale oder Verbindungsregeln (ein Test prüft das).
- Hörübungen nur mit vorhandener Aufnahme. Fehlt eine, zeigt die App „Audio noch nicht verfügbar“.
