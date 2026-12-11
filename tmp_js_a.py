js = r"""
/* A Letter for Nanda - interactions (upgraded) */
(() => {
  'use strict';

  const body = document.body;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)');

  const on = (el, ev, fn, opts) => { if (el) el.addEventListener(ev, fn, opts); };
  const q = (s, ctx=document) => ctx.querySelector(s);
  const qa = (s, ctx=document) => Array.from(ctx.querySelectorAll(s));

  /* ---------- Loading / hero reveal ---------- */
  function markLoaded() { body.classList.add('is-loaded'); }
  window.addEventListener('load', markLoaded, { once: true });
  setTimeout(markLoaded, 900); // fallback

  /* ---------- Envelope open + scroll ---------- */
  const envelope = q('#envelope');
  const openBtn = q('#openLetterBtn');
  const letterBody = q('#letterBody');
  const explainSection = q('#explain');
  let letterOpened = false;

  function openLetter() {
    if (envelope) envelope.classList.add('is-open');
    if (openBtn) {
      openBtn.classList.add('is-opening');
      openBtn.setAttribute('aria-expanded', 'true');
      const label = openBtn.querySelector('.btn-open__label');
      if (label) label.textContent = 'Surat terbuka';
    }
    const target = explainSection || letterBody;
    if (!target) return;
    const delay = reduceMotion.matches ? 50 : (letterOpened ? 80 : 850);
    letterOpened = true;
    setTimeout(() => {
      target.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
    }, delay);
  }
  on(openBtn, 'click', openLetter);

  /* ---------- Scroll progress ---------- */
  const progressBar = q('#scrollProgressBar');
  let scrollTicking = false;
  function updateProgress() {
    scrollTicking = false;
    if (!progressBar) return;
    const doc = document.documentElement;
    const max = doc.scrollHeight - window.innerHeight;
    const p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    progressBar.style.transform = `scaleX(${p})`;
  }
  function requestProgress() {
    if (scrollTicking) return;
    scrollTicking = true;
    requestAnimationFrame(updateProgress);
  }
  window.addEventListener('scroll', requestProgress, { passive: true });
  window.addEventListener('resize', requestProgress);
  updateProgress();

  /* ---------- Back to top ---------- */
  const backTop = q('#backTop');
  function updateBackTop() {
    if (!backTop) return;
    const show = window.scrollY > (window.innerHeight * 0.7);
    backTop.classList.toggle('is-visible', show);
  }
  window.addEventListener('scroll', () => { requestProgress(); updateBackTop(); }, { passive: true });
  updateBackTop();
  on(backTop, 'click', () => {
    window.scrollTo({ top: 0, behavior: reduceMotion.matches ? 'auto' : 'smooth' });
  });

  /* ---------- Reveal on scroll ---------- */
  const revealItems = qa('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          if (entry.target.id === 'declaration') {
            entry.target.classList.add('is-drawn');
          }
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.14, rootMargin: '0px 0px -8% 0px' });

    revealItems.forEach((el) => io.observe(el));
  } else {
    revealItems.forEach((el) => el.classList.add('is-visible'));
    const decl = q('#declaration');
    if (decl) decl.classList.add('is-drawn');
  }

  /* ---------- Stagger setup ---------- */
  function setupStagger(selector, step, start) {
    const items = qa(selector);
    items.forEach((el, i) => {
      const delay = (start || 0) + (i * (step || 70));
      el.style.setProperty('--d', Math.min(delay, 420) + 'ms');
      el.classList.add('stagger-item');
    });
    if (!('IntersectionObserver' in window)) {
      items.forEach(el => el.classList.add('is-visible'));
      return;
    }
    const sio = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          sio.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    items.forEach(el => sio.observe(el));
  }

  // Stagger gallery items gently (they also have .reveal; we just add delay)
  qa('.gallery__item').forEach((el, i) => {
    el.style.transitionDelay = ((i % 5) * 70) + 'ms';
  });
  // Stagger meaning items
  setupStagger('.meaning__item', 120, 0);

  /* ---------- Soft highlight for key lines ---------- */
  const highlights = qa('[data-highlight]');
  if (highlights.length) {
    if ('IntersectionObserver' in window && !reduceMotion.matches) {
      const hio = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-lit');
            hio.unobserve(entry.target);
          }
        });
      }, { threshold: 0.6 });
      highlights.forEach(el => hio.observe(el));
    } else {
      highlights.forEach(el => el.classList.add('is-lit'));
    }
  }

  /* ---------- Parallax ---------- */
  const parallaxEls = qa('[data-parallax]');
  let parallaxTicking = false;
  function updateParallax() {
    parallaxTicking = false;
    if (reduceMotion.matches || !parallaxEls.length) return;
    const vh = window.innerHeight;
    parallaxEls.forEach(el => {
      const speed = parseFloat(el.getAttribute('data-parallax')) || 0.05;
      const rect = el.getBoundingClientRect();
      // only when near viewport
      if (rect.bottom < -80 || rect.top > vh + 80) return;
      const center = rect.top + rect.height / 2;
      const offset = (center - vh / 2) * speed * -0.35;
      const max = 26;
      const clamped = Math.max(-max, Math.min(max, offset));
      el.style.transform = `translate3d(0, ${clamped.toFixed(2)}px, 0)`;
    });
  }
  function requestParallax() {
    if (parallaxTicking) return;
    parallaxTicking = true;
    requestAnimationFrame(updateParallax);
  }
  if (parallaxEls.length && !reduceMotion.matches) {
    window.addEventListener('scroll', requestParallax, { passive: true });
    window.addEventListener('resize', requestParallax);
    requestParallax();
  }

  /* ---------- Floating petals (subtle) ---------- */
  const petalField = q('#petalField');
  let petalTimer = null;
  function spawnPetal() {
    if (!petalField || reduceMotion.matches) return;
    if (petalField.childElementCount > 9) return;
    const p = document.createElement('span');
    p.className = 'petal';
    const size = 10 + Math.random() * 10;
    const left = Math.random() * 100;
    const duration = 10000 + Math.random() * 7000;
    const delay = Math.random() * 800;
    const drift = (Math.random() * 120 - 60).toFixed(0) + 'px';
    const spin = (180 + Math.random() * 320).toFixed(0) + 'deg';
    p.style.left = left + '%';
    p.style.width = size + 'px';
    p.style.height = (size * 1.3) + 'px';
    p.style.animationDuration = duration + 'ms';
    p.style.animationDelay = delay + 'ms';
    p.style.setProperty('--drift', drift);
    p.style.setProperty('--spin', spin);
    petalField.appendChild(p);
    setTimeout(() => { p.remove(); }, duration + delay + 300);
  }
  function startPetals() {
    if (reduceMotion.matches || !petalField) return;
    stopPetals();
    for (let i = 0; i < 4; i++) setTimeout(spawnPetal, i * 900);
    petalTimer = setInterval(spawnPetal, 2200);
  }
  function stopPetals() {
    if (petalTimer) { clearInterval(petalTimer); petalTimer = null; }
  }
  startPetals();

  /* ---------- Ambient particles (limited) ---------- */
  const ambient = q('#ambientParticles');
  let ambientTimer = null;
  function spawnAmbient() {
    if (!ambient || reduceMotion.matches) return;
    if (ambient.childElementCount > 12) return;
    const d = document.createElement('span');
    d.className = 'ambient-particle';
    const size = 3 + Math.random() * 5;
    d.style.width = size + 'px';
    d.style.height = size + 'px';
    d.style.left = (Math.random() * 100) + '%';
    d.style.bottom = (-10 - Math.random() * 20) + 'px';
    d.style.setProperty('--px', ((Math.random() * 60) - 30) + 'px');
    const dur = 12000 + Math.random() * 10000;
    d.style.animationDuration = dur + 'ms';
    d.style.animationDelay = (Math.random() * 1200) + 'ms';
    ambient.appendChild(d);
    setTimeout(() => d.remove(), dur + 1500);
  }
  function startAmbient() {
    if (!ambient || reduceMotion.matches) return;
    for (let i = 0; i < 6; i++) setTimeout(spawnAmbient, i * 500);
    ambientTimer = setInterval(spawnAmbient, 1800);
  }
  function stopAmbient() { if (ambientTimer) { clearInterval(ambientTimer); ambientTimer = null; } }
  startAmbient();

  /* ---------- Occasional floating heart (very subtle) ---------- */
  let heartTimer = null;
  function spawnHeart() {
    if (reduceMotion.matches) return;
    const container = q('.love__layout') || q('#love');
    if (!container) return;
    const rect = container.getBoundingClientRect();
    if (rect.bottom < 0 || rect.top > window.innerHeight) return;
    const h = document.createElement('span');
    h.className = 'floating-heart';
    h.textContent = '♡';
    h.style.left = (rect.left + rect.width * (0.25 + Math.random() * 0.5)) + 'px';
    h.style.top = (rect.top + rect.height * (0.45 + Math.random() * 0.35)) + 'px';
    h.style.setProperty('--hx', ((Math.random() * 50) - 25) + 'px');
    h.style.setProperty('--hr', ((Math.random() * 40) - 20) + 'deg');
    h.style.animationDuration = (4200 + Math.random() * 2000) + 'ms';
    document.body.appendChild(h);
    setTimeout(() => h.remove(), 6500);
  }
  function startHearts() {
    if (reduceMotion.matches) return;
    heartTimer = setInterval(spawnHeart, 5200);
  }
  function stopHearts() { if (heartTimer) { clearInterval(heartTimer); heartTimer = null; } }
  startHearts();

  /* ---------- React to reduced motion changes ---------- */
  reduceMotion.addEventListener('change', (e) => {
    if (e.matches) {
      stopPetals(); stopAmbient(); stopHearts();
      if (petalField) petalField.innerHTML = '';
      if (ambient) ambient.innerHTML = '';
      parallaxEls.forEach(el => { el.style.transform = ''; });
      highlights.forEach(el => el.classList.add('is-lit'));
    } else {
      startPetals(); startAmbient(); startHearts();
      requestParallax();
    }
  });
"""
with open('D:/web khusus/script.js', 'w', encoding='utf-8') as f: f.write(js)
print('ok')
