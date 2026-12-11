js = r'''
  /* ---------- Gallery + Lightbox ---------- */
  const galleryItems = qa('.gallery__item');
  const lightbox = q('#lightbox');
  const lightboxImg = q('#lightboxImg');
  const lightboxCap = q('#lightboxCap');
  const lightboxCounter = q('#lightboxCounter');
  const lightboxDots = q('#lightboxDots');
  const btnClose = q('#lightboxClose');
  const btnPrev = q('#lightboxPrev');
  const btnNext = q('#lightboxNext');
  const backdrop = q('#lightboxBackdrop');

  const photos = galleryItems.map((btn, i) => {
    const img = btn.querySelector('img');
    return {
      src: img ? img.getAttribute('src') : '',
      alt: img ? (img.getAttribute('alt') || ('Foto ' + (i + 1))) : ('Foto ' + (i + 1)),
      index: i
    };
  });

  let currentIndex = 0;
  let lastFocus = null;
  let touchStartX = 0;
  let touchStartY = 0;
  let touchEndX = 0;
  let touchEndY = 0;

  function buildDots() {
    if (!lightboxDots) return;
    lightboxDots.innerHTML = '';
    photos.forEach((_, i) => {
      const dot = document.createElement('span');
      dot.className = 'lightbox__dot' + (i === currentIndex ? ' is-active' : '');
      lightboxDots.appendChild(dot);
    });
  }
  function updateDots() {
    if (!lightboxDots) return;
    lightboxDots.querySelectorAll('.lightbox__dot').forEach((d, i) => d.classList.toggle('is-active', i === currentIndex));
  }

  function setLightboxImage(index, animate) {
    if (!photos.length || !lightboxImg) return;
    currentIndex = (index + photos.length) % photos.length;
    const p = photos[currentIndex];
    const apply = () => {
      lightboxImg.src = p.src;
      lightboxImg.alt = p.alt;
      if (lightboxCap) lightboxCap.textContent = 'Momen yang indah.';
      if (lightboxCounter) lightboxCounter.textContent = (currentIndex + 1) + ' / ' + photos.length;
      updateDots();
      [currentIndex + 1, currentIndex - 1].forEach((n) => {
        const idx = (n + photos.length) % photos.length;
        const pre = new Image();
        pre.src = photos[idx].src;
      });
      requestAnimationFrame(() => { lightboxImg.classList.remove('is-changing'); });
    };
    if (animate && !reduceMotion.matches) {
      lightboxImg.classList.add('is-changing');
      setTimeout(apply, 180);
    } else {
      lightboxImg.classList.remove('is-changing');
      apply();
    }
  }

  function openLightbox(index) {
    if (!lightbox) return;
    lastFocus = document.activeElement;
    buildDots();
    setLightboxImage(index, false);
    lightbox.style.display = 'flex';
    lightbox.setAttribute('aria-hidden', 'false');
    body.classList.add('lb-open');
    requestAnimationFrame(() => { lightbox.classList.add('is-open'); });
    requestAnimationFrame(() => { if (btnClose) btnClose.focus({ preventScroll: true }); });
  }

  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove('is-open');
    lightbox.setAttribute('aria-hidden', 'true');
    body.classList.remove('lb-open');
    const finish = () => { if (!lightbox.classList.contains('is-open')) lightbox.style.display = 'none'; };
    if (reduceMotion.matches) finish(); else setTimeout(finish, 360);
    if (lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus({ preventScroll: true });
  }

  function nextPhoto() { setLightboxImage(currentIndex + 1, true); }
  function prevPhoto() { setLightboxImage(currentIndex - 1, true); }

  galleryItems.forEach((btn) => {
    on(btn, 'click', () => { openLightbox(parseInt(btn.getAttribute('data-index'), 10) || 0); });
  });
  on(btnClose, 'click', closeLightbox);
  on(btnNext, 'click', nextPhoto);
  on(btnPrev, 'click', prevPhoto);
  on(backdrop, 'click', closeLightbox);

  document.addEventListener('keydown', (e) => {
    if (!lightbox || !lightbox.classList.contains('is-open')) return;
    if (e.key === 'Escape') { e.preventDefault(); closeLightbox(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); nextPhoto(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); prevPhoto(); }
    else if (e.key === 'Tab') {
      const focusables = [btnPrev, btnNext, btnClose].filter(Boolean);
      if (!focusables.length) return;
      const first = focusables[0]; const last = focusables[focusables.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  if (lightbox) {
    lightbox.addEventListener('touchstart', (e) => {
      if (!lightbox.classList.contains('is-open')) return;
      const t = e.changedTouches[0]; touchStartX = t.clientX; touchStartY = t.clientY;
    }, { passive: true });
    lightbox.addEventListener('touchend', (e) => {
      if (!lightbox.classList.contains('is-open')) return;
      const t = e.changedTouches[0]; touchEndX = t.clientX; touchEndY = t.clientY;
      const dx = touchEndX - touchStartX; const dy = touchEndY - touchStartY;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.2) { if (dx < 0) nextPhoto(); else prevPhoto(); }
    }, { passive: true });
  }

  /* ---------- Interactive responses ---------- */
  const btnRead = q('#btnRead');
  const btnHug = q('#btnHug');
  const msgBox = q('#momentMessage');
  function showMessage(html) {
    if (!msgBox) return;
    msgBox.classList.remove('is-visible');
    void msgBox.offsetWidth;
    msgBox.innerHTML = html;
    requestAnimationFrame(() => msgBox.classList.add('is-visible'));
  }
  on(btnRead, 'click', () => {
    showMessage('Terima kasih sudah membaca sampai akhir. <span class="msg-accent">It means a lot to me.</span>');
    btnRead.setAttribute('aria-pressed', 'true');
  });
  function spawnHugBurst() {
    const container = q('.moment'); if (!container) return;
    const rect = container.getBoundingClientRect();
    for (let i = 0; i < 7; i++) {
      const s = document.createElement('span');
      s.textContent = '·';
      s.style.position = 'fixed';
      s.style.left = (rect.left + rect.width / 2 + (Math.random() * 90 - 45)) + 'px';
      s.style.top = (rect.top + rect.height * 0.55) + 'px';
      s.style.color = i % 2 === 0 ? '#C58F98' : '#C6A77B';
      s.style.fontSize = (12 + Math.random() * 10) + 'px';
      s.style.pointerEvents = 'none'; s.style.zIndex = '650'; s.style.opacity = '0.9';
      s.style.transition = 'transform 1200ms ease, opacity 1200ms ease';
      document.body.appendChild(s);
      const dx = (Math.random() * 70 - 35); const dy = -(40 + Math.random() * 70);
      requestAnimationFrame(() => { s.style.transform = `translate(${dx}px, ${dy}px) scale(1.1)`; s.style.opacity = '0'; });
      setTimeout(() => s.remove(), 1300);
    }
  }
  on(btnHug, 'click', () => {
    showMessage('Peluk jauh untuk kamu. <span class="msg-accent">Semoga kamu selalu punya alasan untuk tersenyum.</span>');
    btnHug.setAttribute('aria-pressed', 'true');
    if (!reduceMotion.matches) spawnHugBurst();
  });

  /* ---------- Music ---------- */
  const music = q('#bgMusic');
  const musicToggle = q('#musicToggle');
  const musicLabel = q('#musicLabel');
  async function toggleMusic() {
    if (!music) return;
    try {
      if (music.paused) {
        await music.play();
        if (musicToggle) { musicToggle.classList.add('is-playing'); musicToggle.setAttribute('aria-pressed', 'true'); musicToggle.setAttribute('aria-label', 'Jeda musik'); musicToggle.title = 'Jeda musik'; }
        if (musicLabel) musicLabel.textContent = 'Sedang diputar';
      } else {
        music.pause();
        if (musicToggle) { musicToggle.classList.remove('is-playing'); musicToggle.setAttribute('aria-pressed', 'false'); musicToggle.setAttribute('aria-label', 'Putar musik'); musicToggle.title = 'Putar musik'; }
        if (musicLabel) musicLabel.textContent = 'Musik';
      }
    } catch (err) {
      if (musicLabel) { musicLabel.textContent = 'Musik tidak tersedia'; setTimeout(() => { musicLabel.textContent = 'Musik'; }, 2000); }
    }
  }
  on(musicToggle, 'click', toggleMusic);
  if (music) {
    music.addEventListener('ended', () => {
      if (musicToggle) { musicToggle.classList.remove('is-playing'); musicToggle.setAttribute('aria-pressed', 'false'); }
      if (musicLabel) musicLabel.textContent = 'Musik';
    });
  }

  /* ---------- Progressive letter reveal (gentle) ---------- */
  const letterParas = qa('.letter-copy p');
  letterParas.forEach(p => p.classList.add('letter-para'));
  if ('IntersectionObserver' in window && !reduceMotion.matches) {
    const pio = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const parent = entry.target.parentElement;
          if (parent) {
            const kids = Array.from(parent.querySelectorAll('.letter-para'));
            kids.forEach((k, i) => { k.style.transitionDelay = Math.min(i * 90, 540) + 'ms'; k.classList.add('is-shown'); });
          } else { entry.target.classList.add('is-shown'); }
          pio.unobserve(entry.target);
        }
      });
    }, { threshold: 0.2, rootMargin: '0px 0px -8% 0px' });
    qa('.letter-copy').forEach(block => { const first = block.querySelector('.letter-para'); if (first) pio.observe(first); });
  } else {
    letterParas.forEach(p => p.classList.add('is-shown'));
  }

})();
'''
with open('D:/web khusus/script.js', 'a', encoding='utf-8') as f: f.write(js)
print('ok')
