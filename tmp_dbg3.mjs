import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(1200);
await page.locator('.gallery__item').nth(3).scrollIntoViewIfNeeded();
await page.locator('.gallery__item').nth(3).click();
await page.waitForTimeout(400);
const info = await page.evaluate(() => {
  const n = document.getElementById('lightboxNext');
  const s = getComputedStyle(n);
  const r = n.getBoundingClientRect();
  const stage = getComputedStyle(document.querySelector('.lightbox__stage'));
  return {r:{x:r.x,y:r.y,w:r.width,h:r.height}, d:s.display, v:s.visibility, o:s.opacity, z:s.zIndex, pe:s.pointerEvents, gridArea: s.gridArea, stage:{d:stage.display, gtc:stage.gridTemplateColumns, gta:stage.gridTemplateAreas}};
});
console.log(JSON.stringify(info));
await browser.close();
