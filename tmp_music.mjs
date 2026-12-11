import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 1366, height: 900 } });
const page = await context.newPage();
const errs = [];
page.on('pageerror', e => errs.push(String(e)));
page.on('console', msg => { if(msg.type()==='error') errs.push('[console] '+msg.text()); });
await page.goto('http://localhost:8765/', { waitUntil: 'networkidle', timeout: 30000 });
await page.waitForTimeout(1200);

// click open letter (should start music)
await page.locator('#openLetterBtn').click();
await page.waitForTimeout(900);
const musicState1 = await page.evaluate(() => {
  const a = document.getElementById('bgMusic');
  return {paused:a.paused, vol:a.volume, muted:a.muted, cur:a.currentTime, src:a.currentSrc};
});
// test controls
await page.locator('#musicVolume').fill('25');
await page.waitForTimeout(200);
await page.locator('#musicMute').click();
await page.waitForTimeout(200);
const musicState2 = await page.evaluate(() => {
  const a = document.getElementById('bgMusic');
  return {paused:a.paused, vol:a.volume, muted:a.muted, pressed:document.getElementById('musicMute').getAttribute('aria-pressed')};
});
await page.locator('#musicMute').click();
await page.waitForTimeout(200);
await page.locator('#musicToggle').click(); // pause
await page.waitForTimeout(500);
const musicState3 = await page.evaluate(() => {
  const a = document.getElementById('bgMusic');
  return {paused:a.paused, vol:a.volume, playingClass:document.getElementById('musicToggle').classList.contains('is-playing')};
});

await page.screenshot({ path: 'D:/web khusus/shots/up-music.png', fullPage: false });
console.log(JSON.stringify({musicState1, musicState2, musicState3}));
console.log('---ERR---');
errs.filter(e=>!e.includes('favicon') && !e.includes('ERR_ABORTED')).forEach(e=>console.log(e));
await browser.close();
