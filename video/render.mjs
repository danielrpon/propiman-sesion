// Render cuadro a cuadro con Chrome headless → MP4 (H.264, 60 fps).
// Uso:
//   node render.mjs video   [--workers 4]        → out/video-mudo.mp4 (sin audio; el audio lo pone audio.mjs)
//   node render.mjs stills  12.5 22.3 ...        → out/stills/t-12.50.png
//   node render.mjs poster                       → out/propiman-poster.png
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";
import puppeteer from "puppeteer-core";

const ROOT = path.dirname(new URL(import.meta.url).pathname);
const OUT = path.join(ROOT, "out");
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const FPS = 30;
const VERT = false;
const W = VERT ? 1080 : 1920, H = VERT ? 1920 : 1080;
const SUF = "";
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".jpg": "image/jpeg", ".png": "image/png", ".ttf": "font/ttf" };

function serve() {
  const srv = http.createServer((req, res) => {
    const p = path.join(ROOT, decodeURIComponent(new URL(req.url, "http://x").pathname));
    if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404).end(); return; }
    res.writeHead(200, { "content-type": TYPES[path.extname(p)] ?? "application/octet-stream" });
    fs.createReadStream(p).pipe(res);
  });
  return new Promise((r) => srv.listen(0, "127.0.0.1", () => r(srv)));
}

async function openPage(browser, port, query = "") {
  const page = await browser.newPage();
  await page.setViewport({ width: W, height: H, deviceScaleFactor: 1 });
  page.on("pageerror", (e) => console.error("pageerror:", e.message));
  await page.goto(`http://127.0.0.1:${port}/index.html${VERT ? "?v" : query}`, { waitUntil: "networkidle0" });
  await page.evaluate(() => window.ready);
  return page;
}

const shot = (page, type = "jpeg") =>
  page.screenshot({ type, ...(type === "jpeg" ? { quality: 95 } : {}), clip: { x: 0, y: 0, width: W, height: H } });

async function renderRange(browser, port, from, to, file) {
  const page = await openPage(browser, port);
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
    "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-r", String(FPS), file], { stdio: ["pipe", "inherit", "inherit"] });
  for (let f = from; f < to; f++) {
    await page.evaluate((t) => window.seek(t), f / FPS);
    const buf = await shot(page);
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
    if ((f - from) % 300 === 0) console.log(`  ${path.basename(file)}: cuadro ${f}`);
  }
  ff.stdin.end();
  await new Promise((r) => ff.on("close", r));
  await page.close();
}

const [mode = "video", ...rest] = process.argv.slice(2).filter((a) => a !== "--vertical");
fs.mkdirSync(OUT, { recursive: true });
const srv = await serve();
const port = srv.address().port;
const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, args: ["--force-color-profile=srgb", "--hide-scrollbars"] });

try {
  if (mode === "stills") {
    fs.mkdirSync(path.join(OUT, "stills"), { recursive: true });
    const page = await openPage(browser, port);
    for (const t of rest.map(Number)) {
      await page.evaluate((x) => window.seek(x), t);
      fs.writeFileSync(path.join(OUT, "stills", `t${SUF}-${t.toFixed(2)}.png`), await shot(page, "png"));
    }
  } else if (mode === "poster") {
    const page = await openPage(browser, port);
    await page.evaluate(() => window.seek(window.DURATION - 1));
    fs.writeFileSync(path.join(OUT, `propiman-poster${SUF}.png`), await shot(page, "png"));
  } else {
    const workers = Number(rest[rest.indexOf("--workers") + 1] || 4);
    const total = Math.round((await (await openPage(browser, port)).evaluate(() => window.DURATION)) * FPS);
    const per = Math.ceil(total / workers);
    const parts = Array.from({ length: workers }, (_, i) => path.join(OUT, `part${SUF}${i}.mp4`));
    console.log(`Render: ${total} cuadros en ${workers} partes`);
    await Promise.all(parts.map((file, i) => renderRange(browser, port, i * per, Math.min(total, (i + 1) * per), file)));
    const list = path.join(OUT, `parts${SUF}.txt`);
    fs.writeFileSync(list, parts.map((p) => `file '${p}'`).join("\n"));
    const final = path.join(OUT, `video-mudo${SUF}.mp4`);
    await new Promise((r) => spawn("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", list, "-c", "copy", "-movflags", "+faststart", final], { stdio: "inherit" }).on("close", r));
    parts.concat(list).forEach((p) => fs.unlinkSync(p));
    console.log("Listo:", final);
  }
} finally {
  await browser.close();
  srv.close();
}
