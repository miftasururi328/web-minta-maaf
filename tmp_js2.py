js = r"""
  // ---------- Gallery + Lightbox ----------
  const galleryItems = Array.from(document.querySelectorAll('.gallery__item'));
  const lightbox = document.getElementById('lightbox');
  const lightboxImg = document.getElementById('lightboxImg');
  const lightboxCap = document.getElementById('lightboxCap');
  const lightboxCounter = document.getElementById('lightboxCounter');
  const lightboxDots = document.getElementById('lightboxDots');
  const btnClose = document.getElementById('lightboxClose');
  const btnPrev = document.getElementById('lightboxPrev');
  const btnNext = document.getElementById('lightboxNext');
  const backdrop = document.getElementById('lightboxBackdrop');

  const photos = galleryItems.map((btn, i) => {
    const img = btn.querySelector('img');
    return {
      src: img.getAttribute('src'),
      alt: img.getAttribute('alt') || ('Foto ' + (i + 1)),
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
    const dots = lightboxDots.querySelectorAll('.lightbox__dot');
    dots.forEach((d, i) => d.classList.toggle('is-active', i === currentIndex));
  }

  function showPhoto(index) {
    if (!photos.length) return;
    currentIndex = (index + photos.length) % photos.length;
    const p = photos[currentIndex];
    lightboxImg.src = p.src;
    lightboxImg.alt = p.alt;
    lightboxCap.textContent = 'Momen yang indah.';
    lightboxCounter.textContent = (currentIndex + 1) + ' / ' + photos.length;
    updateDots();
    // preload neighbors
    [currentIndex + 1, currentIndex - 1].forEach((n) => {
      const idx = (n + photos.length) % photos.length;
      const pre = new Image();
      pre.src = photos[idx].src;
    });
  }

  function openLightbox(index) {
    lastFocus = document.activeElement;
    showPhoto(index);
    lightbox.classList.add('is-open');
    lightbox.setAttribute('aria-hidden', 'false');
    body.classList.add('lb-open');
    // focus close for accessibility
    requestAnimationFrame(() => { if (btnClose) btnClose.focus({ preventScroll: true }); });
  }

  function closeLightbox() {
    lightbox.classList.remove('is-open');
    lightbox.setAttribute('aria-hidden', 'true');
    body.classList.remove('lb-open');
    // stop loading big image? keep src for quick reopen
    if (lastFocus && typeof lastFocus.focus === 'function') {
      lastFocus.focus({ preventScroll: true });
    }
  }

  function nextPhoto() { showPhoto(currentIndex + 1); }
  function prevPhoto() { showPhoto(currentIndex - 1); }

  galleryItems.forEach((btn) => {
    btn.addEventListener('click', () => {
      const idx = parseInt(btn.getAttribute('data-index'), 10) || 0;
      openLightbox(idx);
    });
  });

  if (btnClose) btnClose.addEventListener('click', closeLightbox);
  if (btnNext) btnNext.addEventListener('click', nextPhoto);
  if (btnPrev) btnPrev.addEventListener('click', prevPhoto);
  if (backdrop) backdrop.addEventListener('click', closeLightbox);

  // keyboard
  document.addEventListener('keydown', (e) => {
    if (!lightbox.classList.contains('is-open')) return;
    if (e.key === 'Escape') { e.preventDefault(); closeLightbox(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); nextPhoto(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); prevPhoto(); }
    else if (e.key === 'Tab') {
      // trap focus
      const focusables = [btnPrev, btnNext, btnClose].filter(Boolean);
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  // touch swipe
  if (lightbox) {
    lightbox.addEventListener('touchstart', (e) => {
      if (!lightbox.classList.contains('is-open')) return;
      const t = e.changedTouches[0];
      touchStartX = t.clientX; touchStartY = t.clientY;
    }, { passive: true });
    lightbox.addEventListener('touchend', (e) => {
      if (!lightbox.classList.contains('is-open')) return;
      const t = e.changedTouches[0];
      touchEndX = t.clientX; touchEndY = t.clientY;
      const dx = touchEndX - touchStartX;
      const dy = touchEndY - touchStartY;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.2) {
        if (dx < 0) nextPhoto();
        else prevPhoto();
      }
    }, { passive: true });
  }

  buildDots();
"""
with open('script.js', 'a', encoding='utf-8') as f: f.write(js)
print('ok')
