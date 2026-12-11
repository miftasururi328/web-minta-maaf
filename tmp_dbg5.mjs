import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(1200);
await page.locator('.gallery__item').nth(3).scrollIntoViewIfNeeded();
await page.locator('.gallery__item').nth(3).click();
await page.waitForTimeout(500);
const info = await page.evaluate(() => {
  const lb = document.getElementById('lightbox');
  const stage = document.querySelector('.lightbox__stage');
  const next = document.getElementById('lightboxNext');
  return {
    lbOpen: lb.classList.contains('is-open'),
    lbDisplay: getComputedStyle(lb).display,
    stageR: stage.getBoundingClientRect().toJSON(),
    nextR: next.getBoundingClientRect().toJSON(),
    nextOffsetParent: next.offsetParent ? next.offsetParent.className : null,
    nextClient: {w: next.clientWidth, h: next.clientHeight, ow: next.offsetWidth, oh: next.offsetHeight}
  };
});
console.log(JSON.stringify(info));
await browser.close();
