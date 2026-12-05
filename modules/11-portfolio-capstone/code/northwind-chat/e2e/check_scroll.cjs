// What does element.scrollIntoView() return in this Chrome? (It broke a React effect: see e2e/NOTES.md.)
const puppeteer = require("puppeteer-core");
(async () => {
  const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", headless: "new", args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setContent("<div id=end></div>");
  const got = await p.evaluate(() => Object.prototype.toString.call(document.getElementById("end").scrollIntoView()));
  console.log(`${await b.version()}: scrollIntoView() returns ${got}`);
  await b.close();
})();
