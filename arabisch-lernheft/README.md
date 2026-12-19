# Arabisch-Lernheft (Qurʾān-Wortschatz)

Erzeugt zwei PDFs: `output/Schuelerheft.pdf` und `output/Lehrerheft.pdf`.

- Inhalte: `src/vocab_*.txt`, `sentences.txt`, `dictation.txt`, `listening.txt`, `translate.txt`, `spelling.txt`, `grammar_data.py`
- Qurʾān-Prüfung: `src/check_quran.py` (Verse aus `cache/`, Quelle Quran.com-API)
- Bauen: `cd src && python3 build.py && python3 render.py` (benötigt Node + Playwright/Chromium und `pdftotext`)
