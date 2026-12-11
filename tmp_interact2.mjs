import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext({ viewport: { width: 1366, height: 900 } });
const page = await context.newPage();
const errs = [];
page.on('pageerror', e => errs.push(String(e)));
page.on('console', msg => { if(msg.type()==='error') errs.push('[console] '+msg.text()); });
await page.goto('http://localhost:8765/', { waitUntil: 'networkidle', timeout: 30000 });
await page.waitForTimeout(1200);

await page.locator('#openLetterBtn').click();
await page.waitForTimeout(900);
await page.locator('#meaning').scrollIntoViewIfNeeded();
await page.waitForTimeout(300);
await page.locator('#btnRead').scrollIntoViewIfNeeded();
await page.locator('#btnRead').click();
await page.waitForTimeout(300);
const readMsg = await page.locator('#momentMessage').textContent();
await page.locator('#btnHug').click();
await page.waitForTimeout(400);
const hugMsg = await page.locator('#momentMessage').textContent();

await page.locator('#gallery').scrollIntoViewIfNeeded();
await page.waitForTimeout(300);
await page.locator('.gallery__item').nth(0).click();
await page.waitForTimeout(400);
await page.locator('#lightboxNext').click();
await page.waitForTimeout(250);
await page.locator('#lightboxPrev').click();
await page.waitForTimeout(250);
await page.keyboard.press('Escape');
await page.waitForTimeout(200);
const lbOpen = await page.('#lightbox', el => el.classList.contains('is-open'));

const musicPlaying = await page.evaluate(async () => {
  const btn = document.getElementById('musicToggle');
  btn.click();
  await new Promise(r=>setTimeout(r,600));
  const audio = document.getElementById('bgMusic');
  return {playing: !audio.paused, hasSrc: !!audio.currentSrc, err: audio.error ? audio.error.code : null, ready: audio.readyState};
});

console.log(JSON.stringify({readMsg:readMsg?.trim().slice(0,60), hugMsg:hugMsg?.trim().slice(0,60), lbOpen, musicPlaying}));
console.log('---ERR---');
errs.filter(e=>!e.includes('favicon')).forEach(e=>console.log(e));
await browser.close();
