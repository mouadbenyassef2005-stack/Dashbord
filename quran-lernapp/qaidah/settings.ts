/**
 * Projekt-Einstellungen (entspricht `tarteel/settings.py`). Alles, was nicht zu einer einzelnen App gehört,
 * steht hier: Namen, Speicherschlüssel und Schwellenwerte, die mehrere Apps teilen.
 * Werte aus `qaidah/.env.example` können über `NEXT_PUBLIC_*`-Variablen überschrieben werden.
 */
/** `process.env.NEXT_PUBLIC_*` muss statisch geschrieben sein, damit Next.js den Wert beim Bauen einsetzt. Im Einzeldatei-Build gibt es kein `process`. */
const pick = (read: () => string | undefined, fallback: string) => { try { return read() || fallback; } catch { return fallback; } };

export const SITE = {
  name: "Qaidah",
  claim: "Arabisch lesen",
  locale: "de",
};

/** Browser-Speicher (entspricht `tarteel/storage_backends.py`). Der Lernstand liegt nur lokal im Browser. */
export const STORAGE = {
  key: pick(() => process.env.NEXT_PUBLIC_STORAGE_KEY, "qaidah.lektion.v3"),
};

/** Aufnahmen liegen in `public/audio` und werden unter diesem Pfad ausgeliefert. */
export const AUDIO = {
  basePath: pick(() => process.env.NEXT_PUBLIC_AUDIO_BASE, "/audio"),
};

/** Lernlogik-Schwellen, die mehrere Apps betreffen (Startwerte, nicht kalibriert). */
export const LEARNING = {
  confusionThreshold: 2,
  drillPassShare: 0.75,
  lessonGoodShare: 0.7,
};
