// Exporta los instantes de tecleo (window.KEYS) a out/keys.json para la banda sonora.
import fs from "node:fs"; import path from "node:path"; import puppeteer from "puppeteer-core";
const ROOT = path.dirname(new URL(import.meta.url).pathname);
const b = await puppeteer.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", headless: true, args: ["--allow-file-access-from-files"] });
const p = await b.newPage(); await p.goto("file://" + path.join(ROOT, "index.html"));
const d = await p.evaluate(() => ({ keys: window.KEYS, dur: window.DURATION }));
fs.writeFileSync(path.join(ROOT, "out/keys.json"), JSON.stringify(d)); console.log(d.keys.length, "teclas,", d.dur, "s"); await b.close();
