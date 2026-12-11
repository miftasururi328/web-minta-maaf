import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
const errs = [];
page.on('pageerror', e => errs.push(String(e)));
page.on('console', msg => { if(msg.type()==='error') errs.push('[console] '+msg.text()); });
page.on('requestfailed', r => errs.push('[req] '+r.url()+' :: '+r.failure()?.errorText));
await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(1500);

await page.locator('.gallery__item').nth(3).scrollIntoViewIfNeeded();
await page.waitForTimeout(200);
await page.locator('.gallery__item').nth(3).click();
await page.waitForTimeout(500);

const info = await page.evaluate(() => {
  const lb = document.getElementById('lightbox');
  const next = document.getElementById('lightboxNext');
  const r = next.getBoundingClientRect();
  return {
    open: lb.classList.contains('is-open'),
    display: getComputedStyle(lb).display,
    next: {x:r.x,y:r.y,w:r.width,h:r.height},
    counter: document.getElementById('lightboxCounter').textContent,
    src: document.getElementById('lightboxImg').getAttribute('src')
  };
});
console.log(JSON.stringify(info));
await page.screenshot({ path: 'D:/web khusus/shots/m-lb-ok.png', fullPage: false });

// navigate
await page.locator('#lightboxNext').click();
await page.waitForTimeout(250);
await page.screenshot({ path: 'D:/web khusus/shots/m-lb-ok2.png', fullPage: false });
await page.keyboard.press('ArrowLeft');
await page.waitForTimeout(250);
await page.keyboard.press('Escape');
await page.waitForTimeout(250);

const afterClose = await page.evaluate(() => {
  const lb = document.getElementById('lightbox');
  return {open: lb.classList.contains('is-open'), disp: getComputedStyle(lb).display};
});
console.log('AFTER_CLOSE='+JSON.stringify(afterClose));

console.log('---ERR---');
errs.filter(e=>!e.includes('favicon') && !e.includes('ERR_ABORTED')).forEach(e=>console.log(e));
await browser.close();
