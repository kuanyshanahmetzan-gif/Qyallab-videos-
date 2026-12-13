import { existsSync } from "node:fs";
import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setCodec("h264");
Config.setOverwriteOutput(true);

// Claude бұлт сессиясында remotion.media сайтына қол жетпейді,
// сондықтан ондағы дайын headless Chromium-ды қолданамыз.
// Басқа компьютерде бұл файл жоқ болса, Remotion браузерді өзі жүктейді.
const CLOUD_CHROME = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const browser = process.env.REMOTION_BROWSER ?? (existsSync(CLOUD_CHROME) ? CLOUD_CHROME : undefined);
if (browser) {
  Config.setBrowserExecutable(browser);
}
