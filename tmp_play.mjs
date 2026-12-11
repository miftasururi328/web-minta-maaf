import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext();
const page = await context.newPage();
await page.goto('http://localhost:8765/', { waitUntil: 'domcontentloaded', timeout: 30000 });
await page.locator('#openLetterBtn').click();
await page.waitForTimeout(1500);
const res = await page.evaluate(() => {
  const a = document.getElementById('bgMusic');
  return {paused:a.paused, cur:a.currentTime, dur:a.duration, ready:a.readyState, net:a.networkState, err:a.error?{code:a.error.code,message:a.error.message}:null, src:a.currentSrc, vol:a.volume, muted:a.muted};
});
console.log(JSON.stringify(res));
await browser.close();
