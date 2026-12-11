import { chromium } from 'file:///C:/Users/MSI_ics/AppData/Local/npm-cache/_npx/e41f203b7505f1fb/node_modules/playwright/index.mjs';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const context = await browser.newContext();
const page = await context.newPage();
await page.goto('http://localhost:8765/', { waitUntil: 'domcontentloaded', timeout: 30000 });
const res = await page.evaluate(async () => {
  const a = document.getElementById('bgMusic');
  return await new Promise((resolve) => {
    const done = (extra={}) => resolve({ready:a.readyState, net:a.networkState, err:a.error?{code:a.error.code,message:a.error.message}:null, dur:a.duration, src:a.currentSrc, paused:a.paused, ...extra});
    a.addEventListener('error', () => done({event:'error'}), {once:true});
    a.addEventListener('loadedmetadata', () => done({event:'loadedmetadata'}), {once:true});
    a.addEventListener('canplay', () => done({event:'canplay'}), {once:true});
    a.load();
    setTimeout(() => done({event:'timeout'}), 5000);
  });
});
console.log(JSON.stringify(res));
await browser.close();
