import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 1366, height: 900 } });
const page = await context.newPage();
const errs = [];
page.on('pageerror', e => errs.push(String(e)));
page.on('console', msg => { if(msg.type()==='error') errs.push('[console] '+msg.text()); });
page.on('requestfailed', r => { const u=r.url(); if(!u.includes('favicon')) errs.push('[req] '+u+' :: '+(r.failure()?.errorText||'')); });
await page.goto('http://localhost:8765/', { waitUntil: 'networkidle', timeout: 30000 });
await page.waitForTimeout(1200);

// click open
await page.locator('#openLetterBtn').click();
await page.waitForTimeout(1000);

// scroll through all sections to trigger reveals/lazy loads
const ids = ['explain','sorry','love','gallery','meaning','moment','closing'];
for (const id of ids) {
  await page.locator('#'+id).scrollIntoViewIfNeeded();
  await page.waitForTimeout(400);
}
// back to top and scroll down slowly for lazy images
await page.evaluate(() => window.scrollTo(0,0));
await page.waitForTimeout(200);
for (let y=0; y<12000; y+=500) { await page.evaluate((yy)=>window.scrollTo(0,yy), y); await page.waitForTimeout(120); }
await page.waitForTimeout(800);

const report = await page.evaluate(() => {
  const imgs = Array.from(document.images).map(img => ({src: img.getAttribute('src'), complete: img.complete, natW: img.naturalWidth, ok: img.complete && img.naturalWidth > 0}));
  const broken = imgs.filter(i=>!i.ok);
  const h = document.documentElement;
  return {
    broken,
    totalImgs: imgs.length,
    overflow: h.scrollWidth - h.clientWidth,
    title: document.title,
    music: !!document.getElementById('bgMusic'),
  };
});
console.log(JSON.stringify(report));
console.log('---ERR---');
errs.filter(e=>!e.includes('ERR_ABORTED') && !e.includes('media')).forEach(e=>console.log(e));
await browser.close();
