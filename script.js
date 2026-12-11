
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

  /* ---------- Music (premium controller) ---------- */
  const music = q('#bgMusic');
  const musicToggle = q('#musicToggle');
  const musicLabel = q('#musicLabel');
  const musicSeek = q('#musicSeek');
  const musicTime = q('#musicTime');
  const musicVolume = q('#musicVolume');
  const musicMute = q('#musicMute');
  const MUSIC_VOL_KEY = 'nanda_music_volume';
  const MUSIC_MUTE_KEY = 'nanda_music_muted';
  let musicFadeTimer = null;
  let desiredVolume = 0.4;

  function clamp(n, a, b){ return Math.min(b, Math.max(a, n)); }
  function fmtTime(sec){
    if (!isFinite(sec) || sec < 0) return '0:00';
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return m + ':' + String(s).padStart(2,'0');
  }
  function setStatus(text){ const status = q('#musicStatus'); if (status) status.textContent = text ? ('· ' + text) : ''; }
  function syncMusicUI(){
    if (!music) return;
    const hasSource = Boolean(music.currentSrc || music.getAttribute('src') || music.querySelector('source'));
    const playing = hasSource && !music.paused;
    if (musicToggle) {
      musicToggle.classList.toggle('is-playing', playing);
      musicToggle.setAttribute('aria-pressed', playing ? 'true' : 'false');
      musicToggle.setAttribute('aria-label', playing ? 'Jeda musik' : 'Putar musik');
      musicToggle.title = playing ? 'Jeda musik' : 'Putar musik';
    }
    if (musicMute) {
      const muted = music.muted || music.volume === 0;
      musicMute.classList.toggle('is-muted', muted);
      musicMute.setAttribute('aria-pressed', muted ? 'true' : 'false');
      musicMute.setAttribute('aria-label', muted ? 'Nyalakan suara' : 'Bisukan musik');
      musicMute.title = muted ? 'Unmute' : 'Mute';
    }
    if (musicVolume) {
      const v = music.muted ? 0 : Math.round(music.volume * 100);
      if (document.activeElement !== musicVolume) musicVolume.value = String(v);
    }
    if (musicSeek) {
      const dur = music.duration || 0;
      const cur = music.currentTime || 0;
      const val = dur > 0 ? Math.round((cur / dur) * 1000) : 0;
      if (document.activeElement !== musicSeek) musicSeek.value = String(val);
    }
    if (musicTime) musicTime.textContent = fmtTime(music.currentTime || 0) + ' / ' + fmtTime(music.duration || 0);
    setStatus(!hasSource ? 'audio berlisensi belum ditambahkan' : (playing ? 'sedang diputar' : (music.currentTime > 0 ? 'dijeda' : 'siap diputar')));
  }
  function stopMusicFade(){ if (musicFadeTimer) { clearInterval(musicFadeTimer); musicFadeTimer = null; } }
  function fadeVolume(target, ms, done){
    if (!music) return;
    stopMusicFade();
    target = clamp(target, 0, 1);
    if (reduceMotion.matches || ms <= 0) { music.volume = target; if (done) done(); syncMusicUI(); return; }
    const start = music.volume;
    const steps = Math.max(10, Math.round(ms / 50));
    let i = 0;
    musicFadeTimer = setInterval(() => {
      i++;
      const t = i / steps;
      music.volume = clamp(start + (target - start) * t, 0, 1);
      syncMusicUI();
      if (i >= steps) { stopMusicFade(); music.volume = target; if (done) done(); syncMusicUI(); }
    }, 50);
  }

  function loadMusicPrefs(){
    try {
      const v = sessionStorage.getItem(MUSIC_VOL_KEY);
      if (v !== null) desiredVolume = clamp(parseFloat(v), 0, 1);
      const m = sessionStorage.getItem(MUSIC_MUTE_KEY);
      if (music) {
        music.volume = desiredVolume;
        music.muted = (m === '1');
      }
      if (musicVolume) musicVolume.value = String(Math.round(desiredVolume * 100));
    } catch (e) { if (music) music.volume = desiredVolume; }
  }
  function saveMusicPrefs(){
    try {
      sessionStorage.setItem(MUSIC_VOL_KEY, String(desiredVolume));
      sessionStorage.setItem(MUSIC_MUTE_KEY, music && music.muted ? '1' : '0');
    } catch (e) {}
  }

  async function playMusicWithFade() {
    if (!music) return;
    if (!music.currentSrc && !music.getAttribute('src') && !music.querySelector('source')) { syncMusicUI(); return; }
    try {
      stopMusicFade();
      const target = desiredVolume > 0 ? desiredVolume : 0.4;
      music.muted = false;
      music.volume = 0.001;
      await music.play();
      fadeVolume(target, 1200);
      syncMusicUI();
      saveMusicPrefs();
    } catch (err) {
      if (musicLabel) {
        setStatus('audio berlisensi belum ditambahkan');
        syncMusicUI();
      }
    }
  }
  function pauseMusicWithFade() {
    if (!music || music.paused) return;
    const current = music.volume;
    fadeVolume(0, 450, () => {
      music.pause();
      music.volume = current;
      syncMusicUI();
    });
  }
  async function toggleMusic() {
    if (!music) return;
    if (music.paused) await playMusicWithFade(); else pauseMusicWithFade();
  }

  loadMusicPrefs();
  syncMusicUI();
  on(musicToggle, 'click', toggleMusic);

  on(musicSeek, 'input', () => {
    if (!music || !isFinite(music.duration) || music.duration <= 0) return;
    const ratio = clamp(parseInt(musicSeek.value, 10) / 1000, 0, 1);
    music.currentTime = ratio * music.duration;
    syncMusicUI();
  });
  on(musicVolume, 'input', () => {
    if (!music) return;
    desiredVolume = clamp(parseInt(musicVolume.value, 10) / 100, 0, 1);
    music.volume = desiredVolume;
    if (desiredVolume > 0) music.muted = false;
    saveMusicPrefs();
    syncMusicUI();
  });
  on(musicMute, 'click', () => {
    if (!music) return;
    music.muted = !music.muted;
    if (!music.muted && music.volume === 0) { music.volume = desiredVolume > 0 ? desiredVolume : 0.4; }
    saveMusicPrefs();
    syncMusicUI();
  });

  if (music) {
    music.addEventListener('loadedmetadata', syncMusicUI);
    music.addEventListener('timeupdate', syncMusicUI);
    music.addEventListener('play', syncMusicUI);
    music.addEventListener('pause', syncMusicUI);
    music.addEventListener('ended', () => { syncMusicUI(); });
    music.addEventListener('error', () => {
      // no illegal download; user can provide a legal local file
      setStatus('audio berlisensi belum ditambahkan');
    });
  }

  // start music on "Buka Suratku" / Open Our Story (user interaction)
  on(openBtn, 'click', () => {
    if (music && music.paused) { playMusicWithFade(); }
  });

  // track selector (local files only)
  const musicTrack = q('#musicTrack');
  function applyTrack(){
    if (!music || !musicTrack) return;
    const opt = musicTrack.options[musicTrack.selectedIndex];
    const src = musicTrack.value;
    const title = opt ? (opt.getAttribute('data-title') || 'Musik') : 'Musik';
    const artist = opt ? (opt.getAttribute('data-artist') || 'Instrumental') : 'Instrumental';
    const wasPlaying = !music.paused;
    const titleEl = q('#musicTitle');
    if (titleEl) titleEl.textContent = title;
    if (musicLabel) musicLabel.innerHTML = artist + ' <span class="music-status" id="musicStatus">· ' + (wasPlaying ? 'memuat...' : 'siap diputar') + '</span>';
    music.pause();
    music.src = src;
    music.load();
    syncMusicUI();
    if (wasPlaying) { playMusicWithFade(); }
  }
  on(musicTrack, 'change', applyTrack);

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
