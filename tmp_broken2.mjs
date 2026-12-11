import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(2000);
const broken = await page.evaluate(() => Array.from(document.images).map(img => ({
  src: img.getAttribute('src'),
  complete: img.complete,
  natW: img.naturalWidth,
  ok: img.complete && img.naturalWidth > 0,
  loading: img.loading
})).filter(x=>!x.ok));
console.log(JSON.stringify(broken));
await browser.close();
