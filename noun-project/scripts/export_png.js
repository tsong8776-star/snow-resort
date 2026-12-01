// Export each SVG in a folder to a transparent PNG (default 1000x1000) for marketplaces that want raster files.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [dir, out, size = '1000'] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(); const n = +size;
  const p = await b.newPage({ viewport: { width: n, height: n } });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg')).sort()) {
    const svg = fs.readFileSync(path.join(dir, f), 'utf8').replace('<svg ', `<svg width="${n}" height="${n}" `);
    await p.setContent(`<style>html,body{margin:0;background:transparent}</style>${svg}`);
    await p.screenshot({ path: path.join(out, f.replace('.svg', '.png')), omitBackground: true, clip: { x: 0, y: 0, width: n, height: n } });
  }
  await b.close();
})();
