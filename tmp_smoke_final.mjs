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
const state = await page.evaluate(() => ({
  title: document.title,
  openBtn: document.getElementById('openLetterBtn')?.textContent.trim().slice(0,30),
  musicTitle: document.getElementById('musicTitle')?.textContent,
  musicPaused: document.getElementById('bgMusic')?.paused,
  hasNav: !!document.querySelector('.hero-nav'),
  hasTrack: !!document.getElementById('musicTrack'),
  overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth
}));
console.log(JSON.stringify(state));
console.log('---ERR---');
errs.filter(e=>!e.includes('favicon') && !e.includes('ERR_ABORTED')).forEach(e=>console.log(e));
await browser.close();
