// Қолдану: npm run episode -- <бөлім-атауы>
// src/episodes/<атауы>.json файлынан out/<атауы>.mp4 видеосын жасайды.
import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";

const name = process.argv[2];
if (!name) {
  console.error("Бөлім атауын жазыңыз: npm run episode -- aibek-01");
  process.exit(1);
}
const props = `src/episodes/${name}.json`;
if (!existsSync(props)) {
  console.error(`Табылмады: ${props}`);
  process.exit(1);
}
execFileSync("npx", ["remotion", "render", "QiyalLabShort", `out/${name}.mp4`, `--props=${props}`], {
  stdio: "inherit",
});
console.log(`Дайын: out/${name}.mp4`);
