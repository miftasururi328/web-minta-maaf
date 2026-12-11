import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 1366, height: 900 } });
const page = await context.newPage();
const errs = [];
page.on('pageerror', e => errs.push(String(e)));
page.on('console', msg => { if(msg.type()==='error') errs.push('[console] '+msg.text()); });
page.on('requestfailed', r => { if(!r.url().includes('favicon')) errs.push('[req] '+r.url()+' :: '+(r.failure()?.errorText||'')); });
await page.goto('http://localhost:8765/', { waitUntil: 'networkidle', timeout: 30000 });
await page.waitForTimeout(1600);
await page.screenshot({ path: 'D:/web khusus/shots/up-hero.png', fullPage: false });

await page.locator('#openLetterBtn').click();
await page.waitForTimeout(1000);
for (const id of ['explain','sorry','love','gallery','meaning','moment','closing']) {
  await page.locator('#'+id).scrollIntoViewIfNeeded();
  await page.waitForTimeout(450);
}
await page.screenshot({ path: 'D:/web khusus/shots/up-closing.png', fullPage: false });

// gallery lightbox
await page.locator('#gallery').scrollIntoViewIfNeeded();
await page.locator('.gallery__item').nth(2).click();
await page.waitForTimeout(500);
await page.screenshot({ path: 'D:/web khusus/shots/up-lightbox.png', fullPage: false });
await page.locator('#lightboxNext').click();
await page.waitForTimeout(350);
await page.keyboard.press('ArrowLeft');
await page.waitForTimeout(300);
await page.keyboard.press('Escape');
await page.waitForTimeout(300);

// moment buttons
await page.locator('#btnRead').scrollIntoViewIfNeeded();
await page.locator('#btnRead').click();
await page.waitForTimeout(300);
await page.locator('#btnHug').click();
await page.waitForTimeout(400);
const msg = (await page.locator('#momentMessage').textContent()).trim();

// back to top
await page.locator('#backTop').click();
await page.waitForTimeout(600);
const scrollY = await page.evaluate(()=>window.scrollY);

// progress width
const prog = await page.evaluate(()=>{
  const b=document.getElementById('scrollProgressBar');
  return b ? getComputedStyle(b).transform : null;
});

const report = await page.evaluate(() => {
  const imgs = Array.from(document.images).map(img => ({src:img.getAttribute('src'), ok: img.complete && img.naturalWidth>0}));
  const broken = imgs.filter(i=>!i.ok);
  return {broken, total: imgs.length, overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth};
});
console.log(JSON.stringify({report, msg:msg.slice(0,60), scrollY, prog}));
console.log('---ERR---');
errs.filter(e=>!e.includes('favicon') && !e.includes('ERR_ABORTED') && !e.includes('media') && !e.toLowerCase().includes('interrupted')).forEach(e=>console.log(e));
await browser.close();
