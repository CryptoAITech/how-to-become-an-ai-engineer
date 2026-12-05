// End-to-end run in a real (headless) Chrome: sign in through Keycloak, ask questions, watch the stream.
// usage: node e2e/demo.cjs <username> <out-dir> [--record] [questions...]   (reads DEMO_PASSWORD from the env)
const fs = require("fs");
const puppeteer = require("puppeteer-core");
const [user, out, ...rest] = process.argv.slice(2);
const record = rest[0] === "--record";
const questions = record ? rest.slice(1) : rest;
const pause = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const browser = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", headless: "new",
                                           args: ["--no-sandbox", "--force-color-profile=srgb"] });
  const page = await browser.newPage();
  await page.setViewport({ width: Number(process.env.VW || 1280), height: Number(process.env.VH || 800),
                          deviceScaleFactor: Number(process.env.DSF || 1) });
  page.on("pageerror", (e) => console.log("PAGE ERROR:", e.message));
  await page.goto("http://localhost:5173/");
  await page.waitForSelector("button");
  const frames = [];                                               // real-time recording: frame + timestamp
  const cdp = await page.createCDPSession();
  if (record) {
    fs.mkdirSync(`${out}/frames`, { recursive: true });
    cdp.on("Page.screencastFrame", async ({ data, metadata, sessionId }) => {
      const f = `${out}/frames/f${String(frames.length).padStart(5, "0")}.jpg`;
      fs.writeFileSync(f, Buffer.from(data, "base64"));
      frames.push([f, metadata.timestamp]);
      await cdp.send("Page.screencastFrameAck", { sessionId });
    });
    await cdp.send("Page.startScreencast", { format: "jpeg", quality: 90, everyNthFrame: 1 });
  }
  await pause(1200);
  await page.click("button");                                     // "Sign in": off to Keycloak
  await page.waitForSelector("#username");
  await pause(600);
  await page.type("#username", user, { delay: 90 });
  await page.type("#password", process.env.DEMO_PASSWORD, { delay: 40 });
  await pause(400);
  await Promise.all([page.waitForNavigation(), page.click("#kc-login")]);
  await page.waitForSelector("[data-testid=usage]");               // back in the app, signed in
  await pause(1200);
  for (const [i, q] of questions.entries()) {
    await page.type("input", q, { delay: 45 });
    await page.keyboard.press("Enter");
    try {
      await page.waitForFunction((n) => document.querySelectorAll(".meta").length >= n ||
                                        document.querySelector(".notice"), { timeout: Number(process.env.WAIT_MS || 120000) }, i + 1);
    } catch (e) {
      await page.screenshot({ path: `${out}/timeout.png` });
      throw e;
    }
    await pause(1800);
    const last = await page.$$eval(".msg.assistant, .notice", (els) => els.at(-1).innerText);
    console.log(`Q: ${q}\nA: ${last.replaceAll("\n", " | ")}`);
  }
  await page.screenshot({ path: `${out}/final.png` });
  if (record) {                                                   // ffconcat list: each frame lasts until the next
    await cdp.send("Page.stopScreencast");
    const lines = ["ffconcat version 1.0"];
    frames.forEach(([f, t], i) => {
      const next = i + 1 < frames.length ? frames[i + 1][1] : t + 1.5;
      lines.push(`file '${f}'`, `duration ${(next - t).toFixed(3)}`);
    });
    fs.writeFileSync(`${out}/frames.ffconcat`, lines.join("\n") + "\n");
  }
  await browser.close();
})();
