// Local preview of a Markdown file, styled like GitHub's dark theme, with Mermaid diagrams drawn.
// NOT GitHub: a stand-in so the video can show the README without publishing it.
// usage: node render_md.cjs <file.md> <out.png> [width] [img-replace-from=to]
const fs = require("fs"), path = require("path");
const T = path.join(__dirname, "../tools-node/node_modules/");
const puppeteer = require('puppeteer-core');
const { marked } = require(T + "marked");
const [md, out, width = "1000", swap] = process.argv.slice(2);
let html = marked.parse(fs.readFileSync(md, "utf8"));
html = html.replace(/<pre><code class="language-mermaid">([\s\S]*?)<\/code><\/pre>/g,
                    (_, src) => `<pre class="mermaid">${src}</pre>`);
if (swap) { const [a, b] = swap.split("="); html = html.split(a).join(b); }
const page = `<!doctype html><html><head><meta charset="utf-8">
<base href="file://${path.resolve(path.dirname(md))}/">
<link rel="stylesheet" href="file://${T}github-markdown-css/github-markdown-dark.css">
<style>body{background:#0d1117;margin:0}.markdown-body{box-sizing:border-box;max-width:${width}px;margin:0 auto;padding:40px 44px}
.mermaid{background:#0d1117!important;text-align:center}</style>
<script src="file://${T}mermaid/dist/mermaid.min.js"></script></head>
<body><article class="markdown-body">${html}</article>
<script>mermaid.initialize({startOnLoad:false,theme:"dark",fontFamily:"Inter, sans-serif"});
window.done=mermaid.run().then(()=>true).catch(e=>String(e));</script></body></html>`;
const tmp = out.replace(/\.png$/, ".html");
fs.writeFileSync(tmp, page);
(async () => {
  const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", headless: "new",
                                     args: ["--no-sandbox", "--allow-file-access-from-files"] });
  const p = await b.newPage();
  await p.setViewport({ width: Number(width) + 40, height: 900, deviceScaleFactor: 1.5 });
  await p.goto("file://" + path.resolve(tmp));
  console.log("mermaid:", await p.evaluate(() => window.done));
  await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();
