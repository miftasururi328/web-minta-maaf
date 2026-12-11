import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(1200);
await page.locator('.gallery__item').nth(3).scrollIntoViewIfNeeded();
await page.waitForTimeout(200);
await page.locator('.gallery__item').nth(3).click();
await page.waitForTimeout(800);
const info = await page.evaluate(() => {
  const lb = document.getElementById('lightbox');
  const next = document.getElementById('lightboxNext');
  const r = next.getBoundingClientRect();
  return {
    open: lb.classList.contains('is-open'),
    display: getComputedStyle(lb).display,
    nextVisible: getComputedStyle(next).display !== 'none' && r.width > 0,
    nextR: {x:r.x,y:r.y,w:r.width,h:r.height},
    lbW: document.documentElement.clientWidth
  };
});
console.log(JSON.stringify(info));
await page.screenshot({ path: 'D:/web khusus/shots/m-lb-debug3.png', fullPage: false });
await browser.close();
