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
  // check parent sizes
  const stage = document.querySelector('.lightbox__stage');
  const sr = stage.getBoundingClientRect();
  const cr = document.querySelector('.lightbox__chrome').getBoundingClientRect();
  return {
    btn: {w:s.width,h:s.height,minH:s.minHeight,display:s.display,alignSelf:s.alignSelf,justifySelf:s.justifySelf,overflow:s.overflow,gridColumn:s.gridColumn,gridRow:s.gridRow},
    stageRect:{x:sr.x,y:sr.y,w:sr.width,h:sr.height},
    chromeRect:{x:cr.x,y:cr.y,w:cr.width,h:cr.height},
    stageInnerHTML: stage.children.length
  };
});
console.log(JSON.stringify(info));
await browser.close();
