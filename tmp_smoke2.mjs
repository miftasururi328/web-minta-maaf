import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
const errs = [];
page.on('pageerror', e => errs.push(String(e)));
page.on('console', msg => { if(msg.type()==='error') errs.push('[error] '+msg.text()); });
page.on('requestfailed', r => errs.push('[reqfail] '+r.url()+' :: '+r.failure()?.errorText));

await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(1500);
await page.screenshot({ path: 'D:/web khusus/shots/m-hero.png', fullPage: false });

await page.locator('#openLetterBtn').click();
await page.waitForTimeout(900);
await page.screenshot({ path: 'D:/web khusus/shots/m-opened.png', fullPage: false });

await page.locator('#gallery').scrollIntoViewIfNeeded();
await page.waitForTimeout(400);
await page.screenshot({ path: 'D:/web khusus/shots/m-gallery.png', fullPage: false });

await page.locator('.gallery__item').nth(3).click();
await page.waitForTimeout(400);
await page.screenshot({ path: 'D:/web khusus/shots/m-lightbox.png', fullPage: false });
await page.locator('#lightboxNext').click();
await page.waitForTimeout(250);
await page.screenshot({ path: 'D:/web khusus/shots/m-lightbox2.png', fullPage: false });
await page.keyboard.press('Escape');
await page.waitForTimeout(200);

await page.locator('#btnRead').scrollIntoViewIfNeeded();
await page.locator('#btnRead').click();
await page.waitForTimeout(300);
await page.locator('#btnHug').click();
await page.waitForTimeout(400);
await page.screenshot({ path: 'D:/web khusus/shots/m-moment.png', fullPage: false });

await page.locator('#closing').scrollIntoViewIfNeeded();
await page.waitForTimeout(300);
await page.screenshot({ path: 'D:/web khusus/shots/m-closing.png', fullPage: false });

const brokenImgs = await page.evaluate(() => Array.from(document.images).filter(img => !img.complete || img.naturalWidth === 0).map(img => img.getAttribute('src')));
const hOverflow = await page.evaluate(() => {
  const el = document.documentElement;
  return {scrollWidth: el.scrollWidth, clientWidth: el.clientWidth, diff: el.scrollWidth - el.clientWidth};
});
const btns = await page.evaluate(() => {
  const ids = ['openLetterBtn','btnRead','btnHug','lightboxClose','lightboxPrev','lightboxNext','musicToggle'];
  return ids.map(id => ({id, exists: !!document.getElementById(id)}));
});

console.log('BROKEN='+JSON.stringify(brokenImgs));
console.log('OVERFLOW='+JSON.stringify(hOverflow));
console.log('BTNS='+JSON.stringify(btns));
console.log('ERRORS_START');
errs.filter(e => !e.includes('favicon') && !e.includes('ERR_ABORTED')).forEach(e => console.log(e));
console.log('ERRORS_END');
await browser.close();
