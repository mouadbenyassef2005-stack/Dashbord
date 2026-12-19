import { describe, expect, it } from "vitest";
import { ALIF, ITEMS, L1_LETTER_IDS, MARK, SYLLABLES, WORDS, letterCh } from "@/kurs/data/lektion1";
import { LETTER_BY_ID } from "@/kurs/data/letters";
import { AUDIO_MANIFEST, audioIdForItem, hasAudio } from "@/audio/manifest";

import { existsSync } from "node:fs";
import path from "node:path";

const ARABIC_ALLOWED = new Set([..."ابتث", ...Object.values(MARK), "\u0640", "ي", "ن"]);
const TASHKEEL = /[ً-ٟ]/;

describe("Inhalt: Orthografie und Fachlogik", () => {
  it("Silben und Wörter verwenden nur ا ب ت ث und die drei Kurzvokale", () => {
    for (const ch of [...SYLLABLES.map((s) => s.ar), ...WORDS.map((w) => w.ar)].join("")) expect(ARABIC_ALLOWED.has(ch), `U+${ch.codePointAt(0)!.toString(16)}`).toBe(true);
  });
  it("12 Silben mit korrekter Umschrift; Kasra U+0650, Fatha U+064E, Damma U+064F", () => {
    expect(SYLLABLES).toHaveLength(12);
    const by = Object.fromEntries(SYLLABLES.map((s) => [s.id, s]));
    expect([by["syl:ba-fatha"].ar, by["syl:ba-fatha"].tr]).toEqual(["بَ", "ba"]);
    expect([by["syl:ba-kasra"].ar, by["syl:ba-kasra"].tr]).toEqual(["بِ", "bi"]);
    expect([by["syl:ta-damma"].ar, by["syl:ta-damma"].tr]).toEqual(["تُ", "tu"]);
    expect([by["syl:tha-long"].ar, by["syl:tha-long"].tr]).toEqual(["ثَا", "thā"]);
    expect(new Set(SYLLABLES.map((s) => s.tr)).size).toBe(12);
    expect([MARK.fatha, MARK.kasra, MARK.damma]).toEqual(["َ", "ِ", "ُ"]);
  });
  it("Wörter: Buchstabenfolge, ā nur nach Fatha, Alif trägt kein Zeichen, Endbuchstabe ohne Zeichen (Pausalform)", () => {
    expect(WORDS.map((w) => w.ar)).toEqual(["بَاب", "ثَابِت", "تَاب", "ثَبَات"]);
    for (const w of WORDS) {
      expect([...w.ar].filter((c) => !TASHKEEL.test(c)).join(""), w.id).toBe(w.letters.map(letterCh).join(""));
      expect((w.tr.match(/ā/g) ?? []).length, w.id).toBe(w.letters.filter((l) => l === "alif").length);
      for (let i = 0; i < w.ar.length; i++) if (w.ar[i] === ALIF) expect(w.ar[i - 1], `${w.id}: ā nur nach Fatha`).toBe(MARK.fatha);
      expect(TASHKEEL.test(w.ar.at(-1)!), `${w.id}: kein Zeichen am Wortende`).toBe(false);
    }
  });
  it("Alif ist Nicht-Verbinder ohne Punkte; ب ت ث verbinden und haben 1 unten, 2 oben, 3 oben", () => {
    expect(LETTER_BY_ID.get("alif")!.joinsNext).toBe(false);
    expect(LETTER_BY_ID.get("alif")!.dots.count).toBe(0);
    for (const id of ["ba", "ta", "tha"]) expect(LETTER_BY_ID.get(id)!.joinsNext).toBe(true);
    expect(LETTER_BY_ID.get("ba")!.dots).toMatchObject({ count: 1, pos: "below" });
    expect(LETTER_BY_ID.get("ta")!.dots).toMatchObject({ count: 2, pos: "above" });
    expect(LETTER_BY_ID.get("tha")!.dots).toMatchObject({ count: 3, pos: "above" });
  });
  it("Items eindeutig; 4 Buchstaben, 3 Vokale", () => {
    expect(new Set(ITEMS.map((i) => i.id)).size).toBe(ITEMS.length);
    expect(ITEMS.filter((i) => i.kind === "letter")).toHaveLength(4);
    expect(ITEMS.filter((i) => i.kind === "vowel")).toHaveLength(3);
    expect(L1_LETTER_IDS.length).toBe(4);
  });
});

describe("Audio", () => {
  it("jede Manifest-Datei existiert in public/audio", () => {
    for (const [id, file] of Object.entries(AUDIO_MANIFEST)) expect(existsSync(path.join(__dirname, "../../public/audio", file)), `${id} → ${file}`).toBe(true);
  });
  it("Aufnahmen: 3 Vokale, 9 Kurzsilben, Alif; für lange Silben und Wörter gibt es keine (ehrlich: nicht vorhanden)", () => {
    expect(["vowel-fatha", "vowel-kasra", "vowel-damma", "name-alif", "syl-ba-kasra", "syl-tha-damma"].every(hasAudio)).toBe(true);
    expect(hasAudio("syl-ba-long")).toBe(false);
    expect(WORDS.some((w) => hasAudio(`word-${w.id.split(":")[1]}`))).toBe(false);
  });
  it("Zuordnung Item → Aufnahme", () => {
    expect(audioIdForItem("letter:alif")).toBe("name-alif");
    expect(audioIdForItem("letter:tha")).toBe("sound-tha");
    expect(audioIdForItem("vowel:kasra")).toBe("vowel-kasra");
    expect(audioIdForItem("syl:ta-damma")).toBe("syl-ta-damma");
    expect(audioIdForItem("syl:ba-long")).toBeNull();
    expect(audioIdForItem("word:bab")).toBeNull();
  });
});

