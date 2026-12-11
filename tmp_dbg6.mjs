import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(1200);
await page.locator('.gallery__item').nth(3).scrollIntoViewIfNeeded();
await page.locator('.gallery__item').nth(3).click();
await page.waitForTimeout(800);
const info = await page.evaluate(() => {
  const lb = document.getElementById('lightbox');
  return {open: lb.classList.contains('is-open'), aria: lb.getAttribute('aria-hidden'), display: getComputedStyle(lb).display};
});
console.log(JSON.stringify(info));
await page.screenshot({ path: 'D:/web khusus/shots/m-lb-debug2.png', fullPage: false });
await browser.close();
