/** Auflösung Dateiname → URL. Im Einzeldatei-Build wird dieses Modul durch eine Version mit eingebetteten Daten ersetzt. */
import { AUDIO } from "@/qaidah/settings";

export const audioUrl = (file: string) => `${AUDIO.basePath}/${file}`;
