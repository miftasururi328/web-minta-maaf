js = r"""
/* A Letter for Nanda - interactions */
(() => {
  'use strict';

  const body = document.body;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  // ---------- Loading / hero reveal ----------
  window.addEventListener('load', () => {
    body.classList.add('is-loaded');
  });
  // Fallback in case load is delayed
  setTimeout(() => body.classList.add('is-loaded'), 900);

  // ---------- Envelope open + scroll ----------
  const envelope = document.getElementById('envelope');
  const openBtn = document.getElementById('openLetterBtn');
  const letterBody = document.getElementById('letterBody');
  const explainSection = document.getElementById('explain');

  function openLetter() {
    if (envelope) envelope.classList.add('is-open');
    if (openBtn) {
      openBtn.setAttribute('aria-expanded', 'true');
      openBtn.querySelector('.btn-open__label').textContent = 'Surat terbuka';
    }
    // scroll after the flap/letter animation has started
    const target = explainSection || letterBody;
    if (!target) return;
    const delay = reduceMotion.matches ? 50 : 700;
    setTimeout(() => {
      target.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'start' });
    }, delay);
  }

  if (openBtn) {
    openBtn.addEventListener('click', openLetter);
  }

  // ---------- Reveal on scroll ----------
  const revealItems = Array.from(document.querySelectorAll('.reveal'));
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          // trigger handwriting when declaration revealed
          if (entry.target.id === 'declaration') {
            entry.target.classList.add('is-drawn');
          }
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });

    revealItems.forEach((el) => io.observe(el));
  } else {
    revealItems.forEach((el) => el.classList.add('is-visible'));
    const decl = document.getElementById('declaration');
    if (decl) decl.classList.add('is-drawn');
  }

  // ---------- Floating petals (subtle) ----------
  const petalField = document.getElementById('petalField');
  let petalTimer = null;
  function spawnPetal() {
    if (!petalField || reduceMotion.matches) return;
    // keep it light
    if (petalField.childElementCount > 10) return;
    const p = document.createElement('span');
    p.className = 'petal';
    const size = 10 + Math.random() * 10;
    const left = Math.random() * 100;
    const duration = 9000 + Math.random() * 7000;
    const delay = Math.random() * 1200;
    const drift = (Math.random() * 120 - 60).toFixed(0) + 'px';
    const spin = (180 + Math.random() * 360).toFixed(0) + 'deg';
    p.style.left = left + '%';
    p.style.width = size + 'px';
    p.style.height = (size * 1.3) + 'px';
    p.style.animationDuration = duration + 'ms';
    p.style.animationDelay = delay + 'ms';
    p.style.setProperty('--drift', drift);
    p.style.setProperty('--spin', spin);
    petalField.appendChild(p);
    setTimeout(() => { p.remove(); }, duration + delay + 200);
  }

  function startPetals() {
    if (reduceMotion.matches || !petalField) return;
    // a few initial petals
    for (let i = 0; i < 4; i++) setTimeout(spawnPetal, i * 700);
    petalTimer = setInterval(spawnPetal, 1800);
  }
  function stopPetals() {
    if (petalTimer) { clearInterval(petalTimer); petalTimer = null; }
  }

  startPetals();
  reduceMotion.addEventListener('change', (e) => {
    if (e.matches) { stopPetals(); if (petalField) petalField.innerHTML = ''; }
    else { startPetals(); }
  });
"""
with open('script.js', 'w', encoding='utf-8') as f: f.write(js)
print('ok')
