import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 390, height: 844 } });
const page = await context.newPage();
const errs = [];
page.on('pageerror', e => errs.push(String(e)));
page.on('console', msg => { if(msg.type()==='error' || msg.type()==='warning') errs.push('['+msg.type()+'] '+msg.text()); });
page.on('requestfailed', r => errs.push('[reqfail] '+r.url()+' :: '+r.failure()?.errorText));

await page.goto('http://localhost:8765/', { waitUntil: 'load', timeout: 30000 });
await page.waitForTimeout(1500);
await page.screenshot({ path: 'D:/web khusus/shots/mobile-hero.png', fullPage: false });

// open letter
await page.locator('#openLetterBtn').click();
await page.waitForTimeout(900);
await page.screenshot({ path: 'D:/web khusus/shots/mobile-opened.png', fullPage: false });

// scroll through sections
for (const id of ['explain','sorry','love','gallery','meaning','moment','closing']) {
  await page.locator('#'+id).scrollIntoViewIfNeeded();
  await page.waitForTimeout(350);
}
await page.screenshot({ path: 'D:/web khusus/shots/mobile-closing.png', fullPage: false });

// click buttons
await page.locator('#btnRead').scrollIntoViewIfNeeded();
await page.locator('#btnRead').click();
await page.waitForTimeout(300);
await page.locator('#btnHug').click();
await page.waitForTimeout(400);
await page.screenshot({ path: 'D:/web khusus/shots/mobile-moment.png', fullPage: false });

// gallery lightbox
await page.locator('.gallery__item').nth(0).scrollIntoViewIfNeeded();
await page.locator('.gallery__item').nth(0).click();
await page.waitForTimeout(400);
await page.screenshot({ path: 'D:/web khusus/shots/mobile-lightbox.png', fullPage: false });
await page.locator('#lightboxNext').click();
await page.waitForTimeout(250);
await page.locator('#lightboxNext').click();
await page.waitForTimeout(250);
await page.keyboard.press('Escape');
await page.waitForTimeout(250);

// music toggle (may not play in headless but should not error)
await page.locator('#musicToggle').click();
await page.waitForTimeout(400);
await page.screenshot({ path: 'D:/web khusus/shots/mobile-music.png', fullPage: false });

console.log('ERRORS_START');
const filtered = errs.filter(e => !e.includes('favicon') && !e.includes('ERR_ABORTED') && !e.includes('net::ERR_FAILED') && !e.toLowerCase().includes('googleapis') && !e.toLowerCase().includes('gstatic'));
filtered.forEach(e => console.log(e));
console.log('ERRORS_END');
console.log('URL:'+page.url());
await browser.close();
