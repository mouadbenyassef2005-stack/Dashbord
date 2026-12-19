import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";
import { viteSingleFile } from "vite-plugin-singlefile";
import path from "node:path";

const ROOT = path.resolve(import.meta.dirname, "../..");
const here = (p: string) => path.resolve(import.meta.dirname, p);

/** Baut die App als eine einzige HTML-Datei (offline, per Doppelklick). `npm run build:html` */
export default defineConfig({
  root: import.meta.dirname,
  plugins: [react(), tailwindcss(), viteSingleFile()],
  resolve: {
    alias: [
      { find: "@/audio/urls", replacement: here("audio-urls.ts") },
      { find: "@", replacement: ROOT },
      { find: "next/link", replacement: here("next-link.tsx") },
      { find: "next/navigation", replacement: here("next-navigation.ts") },
    ],
  },
  build: { outDir: path.resolve(ROOT, "dist-html"), emptyOutDir: true, assetsInlineLimit: 100_000_000 },
});
