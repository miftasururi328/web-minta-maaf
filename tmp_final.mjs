import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
for (const vp of [{width:1440,height:900,name:'desktop'},{width:390,height:844,name:'mobile'}]) {
  const context = await browser.newContext({ viewport: {width:vp.width, height:vp.height} });
  const page = await context.newPage();
  const reqFails = [];
  page.on('requestfailed', r => reqFails.push(r.url()+' :: '+(r.failure()?.errorText||'')));
  page.on('pageerror', e => reqFails.push('PAGE:'+String(e)));
  page.on('console', msg => { if(msg.type()==='error') reqFails.push('[console] '+msg.text()); });
  await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
  await page.waitForTimeout(1500);
  const data = await page.evaluate(() => {
    const broken = Array.from(document.images).filter(img => !img.complete || img.naturalWidth === 0).map(img=>img.getAttribute('src'));
    const h = document.documentElement;
    const overflow = {scrollWidth:h.scrollWidth, clientWidth:h.clientWidth, diff:h.scrollWidth-h.clientWidth};
    const ids = ['openLetterBtn','btnRead','btnHug','lightboxClose','lightboxPrev','lightboxNext','musicToggle','bgMusic','envelope'];
    const missing = ids.filter(id=>!document.getElementById(id));
    return {broken, overflow, missing, title:document.title};
  });
  console.log('=='+vp.name);
  console.log(JSON.stringify(data));
  for (const f of reqFails.filter(x=>!x.includes('favicon') && !x.includes('googleapis') && !x.includes('gstatic'))) console.log('FAIL:'+f);
  await context.close();
}
await browser.close();
