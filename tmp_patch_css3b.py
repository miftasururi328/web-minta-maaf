css = r"""
/* =========================
   ANIMATION UPGRADE LAYER
========================= */
.hero__glow { filter: blur(6px); will-change: transform; }
.hero__glow--a { animation: glowDrift 14s ease-in-out infinite alternate; }
.hero__glow--b { animation: glowDrift 16s ease-in-out infinite alternate-reverse; }
@keyframes glowDrift {
  0% { transform: translate3d(0,0,0) scale(1); }
  100% { transform: translate3d(22px, -18px, 0) scale(1.06); }
}

/* hero cinematic opening */
.hero::after {
  content: '';
  position: absolute;
  inset: 0;
  background: radial-gradient(ellipse 60% 45% at 50% 40%, rgba(246, 236, 223, 0.06), transparent 70%);
  pointer-events: none;
}
.hero__title-line--soft,
.hero__title-line--main {
  display: block;
  overflow: visible;
}
.hero__title-line--main {
  background: linear-gradient(180deg, #fbf5ee 0%, #e7d7bf 55%, #d7c3a3 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  text-shadow: none;
}
.hero__title { filter: drop-shadow(0 10px 30px rgba(0,0,0,0.22)); }

/* button micro interaction */
.btn-open {
  position: relative;
  overflow: hidden;
  isolation: isolate;
}
.btn-open::before {
  content: '';
  position: absolute;
  top: 0;
  left: -130%;
  width: 70%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(245,238,229,0.18), transparent);
  transform: skewX(-18deg);
  transition: left 650ms ease;
  z-index: -1;
}
.btn-open:hover::before { left: 140%; }
.btn-open:active { transform: translateY(0) scale(0.985); }
.btn-open.is-opening .btn-open__icon { transform: translateX(8px); }

/* scroll reveal variants */
.reveal {
  opacity: 0;
  transform: translateY(26px);
  transition: opacity 900ms cubic-bezier(0.22, 1, 0.36, 1), transform 900ms cubic-bezier(0.22, 1, 0.36, 1), filter 900ms ease;
  filter: blur(3px);
}
.reveal.is-visible {
  opacity: 1;
  transform: translateY(0);
  filter: blur(0);
}
.split__media.reveal { transform: translateY(26px) scale(0.985); }
.split__media.reveal.is-visible { transform: translateY(0) scale(1); }
.section__head.reveal .eyebrow { transition-delay: 0ms; }

/* stagger helpers (JS also sets --d) */
.stagger-item {
  opacity: 0;
  transform: translateY(20px);
  transition: opacity 800ms cubic-bezier(0.22,1,0.36,1), transform 800ms cubic-bezier(0.22,1,0.36,1);
  transition-delay: var(--d, 0ms);
}
.stagger-item.is-visible { opacity: 1; transform: translateY(0); }

/* gallery upgrade */
.gallery__item.reveal { transform: translateY(28px) scale(0.97); filter: blur(2px); }
.gallery__item.reveal.is-visible { transform: translateY(0) scale(1); filter: blur(0); }
.gallery__item { will-change: transform; }
.gallery__media img { transform: scale(1.01); }
.gallery__item.is-visible .gallery__media img { animation: gallerySettle 1200ms cubic-bezier(0.22,1,0.36,1) both; }
@keyframes gallerySettle {
  from { transform: scale(1.06); filter: saturate(0.55) brightness(0.92) sepia(0.16); }
  to { transform: scale(1.01); filter: saturate(0.68) brightness(0.97) contrast(1.02) sepia(0.1); }
}

/* lightbox transitions */
.lightbox {
  opacity: 0;
  transition: opacity 360ms ease;
}
.lightbox.is-open { opacity: 1; }
.lightbox__img {
  opacity: 1;
  transform: scale(1);
  transition: opacity 320ms ease, transform 420ms cubic-bezier(0.22,1,0.36,1);
}
.lightbox__img.is-changing {
  opacity: 0;
  transform: scale(0.985);
}
.lightbox__figure { transition: transform 320ms ease, opacity 320ms ease; }

/* letter highlight */
[data-highlight] {
  transition: background-size 900ms ease, color 500ms ease;
  background-image: linear-gradient(transparent 55%, rgba(198, 167, 123, 0.28) 55%);
  background-repeat: no-repeat;
  background-size: 0% 100%;
}
[data-highlight].is-lit { background-size: 100% 100%; }

/* meaning & moment micro interactions */
.meaning__item {
  transition: transform 320ms ease, background-color 320ms ease;
}
.meaning__item:hover { transform: translateX(4px); }
.moment { transition: transform 400ms ease, box-shadow 400ms ease; }
.moment:hover { box-shadow: 0 16px 44px rgba(48, 35, 41, 0.08); }
.moment__btn { position: relative; overflow: hidden; }
.moment__btn::after {
  content: '';
  position: absolute; inset: 0;
  background: radial-gradient(circle at center, rgba(198,167,123,0.25), transparent 60%);
  opacity: 0; transform: scale(0.2);
  transition: opacity 350ms ease, transform 450ms ease;
}
.moment__btn:active::after { opacity: 1; transform: scale(1.8); transition-duration: 0ms; }

/* floating heart (rare) */
.floating-heart {
  position: absolute;
  color: rgba(197, 143, 152, 0.55);
  font-size: 14px;
  pointer-events: none;
  animation: heartFloat linear forwards;
  text-shadow: 0 4px 12px rgba(53,27,40,0.12);
}
@keyframes heartFloat {
  0% { opacity: 0; transform: translate3d(0,0,0) scale(0.8) rotate(0deg); }
  15% { opacity: 0.55; }
  100% { opacity: 0; transform: translate3d(var(--hx, 20px), -140px, 0) scale(1.1) rotate(var(--hr, 20deg)); }
}

/* parallax targets */
[data-parallax] { will-change: transform; }

/* section depth */
.section--explain, .section--gallery, .section--mean {
  background-image: radial-gradient(ellipse 60% 50% at 50% 0%, rgba(255,252,247,0.8), rgba(245,238,229,0) 70%);
}
.section--tint { background-image: radial-gradient(ellipse 60% 50% at 50% 0%, rgba(255,250,244,0.65), rgba(239,229,216,0) 75%); }

/* backtop safe area on mobile */
@media (max-width: 680px) {
  .back-top { left: 12px; bottom: 12px; width: 44px; height: 44px; }
  .music-player { right: 12px; bottom: 12px; }
}
@media (prefers-reduced-motion: reduce) {
  .ambient-particle, .floating-heart { display: none !important; animation: none !important; }
  .hero__glow--a, .hero__glow--b { animation: none !important; }
  .gallery__item.is-visible .gallery__media img { animation: none !important; }
  .reveal { filter: none !important; }
}
"""
with open('D:/web khusus/styles.css','a',encoding='utf-8') as f: f.write(css)
print('ok')
