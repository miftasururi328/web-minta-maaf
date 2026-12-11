css = r'''
/* =========================
   REVEAL ANIMATIONS
========================= */
.reveal {
  opacity: 0;
  transform: translateY(22px);
  transition: opacity 800ms cubic-bezier(0.22, 1, 0.36, 1), transform 800ms cubic-bezier(0.22, 1, 0.36, 1);
  will-change: opacity, transform;
}
.reveal.is-visible {
  opacity: 1;
  transform: translateY(0);
}
/* stagger gallery a bit */
.gallery .gallery__item.reveal:nth-child(2) { transition-delay: 40ms; }
.gallery .gallery__item.reveal:nth-child(3) { transition-delay: 80ms; }
.gallery .gallery__item.reveal:nth-child(4) { transition-delay: 120ms; }
.gallery .gallery__item.reveal:nth-child(5) { transition-delay: 60ms; }
.gallery .gallery__item.reveal:nth-child(6) { transition-delay: 100ms; }
.gallery .gallery__item.reveal:nth-child(7) { transition-delay: 40ms; }
.gallery .gallery__item.reveal:nth-child(8) { transition-delay: 80ms; }
.gallery .gallery__item.reveal:nth-child(9) { transition-delay: 120ms; }
.gallery .gallery__item.reveal:nth-child(10){ transition-delay: 60ms; }

/* hero stagger */
[data-reveal] {
  opacity: 0;
  transform: translateY(18px);
  transition: opacity 900ms cubic-bezier(0.22, 1, 0.36, 1), transform 900ms cubic-bezier(0.22, 1, 0.36, 1);
}
body.is-loaded [data-reveal] { opacity: 1; transform: translateY(0); }
body.is-loaded .hero__eyebrow[data-reveal] { transition-delay: 150ms; }
body.is-loaded .envelope-scene[data-reveal] { transition-delay: 350ms; transform: translateY(0); }
body.is-loaded .hero__kicker[data-reveal] { transition-delay: 650ms; }
body.is-loaded .hero__title[data-reveal] { transition-delay: 800ms; }
body.is-loaded .hero__sub[data-reveal] { transition-delay: 1000ms; }
body.is-loaded .hero__actions[data-reveal] { transition-delay: 1200ms; }

/* petal */
.petal {
  position: absolute;
  top: -10%;
  width: 14px;
  height: 18px;
  background: radial-gradient(ellipse at 30% 30%, #e8cfd3 0%, #d2aeb6 60%, #c79aa4 100%);
  border-radius: 70% 10% 70% 10%;
  opacity: 0;
  transform: translate3d(0,0,0) rotate(0deg);
  animation: petalFall linear forwards;
  will-change: transform, opacity;
}
@keyframes petalFall {
  0% { opacity: 0; transform: translate3d(0, -10px) rotate(0deg) scale(0.9); }
  10% { opacity: 0.55; }
  90% { opacity: 0.35; }
  100% { opacity: 0; transform: translate3d(var(--drift, 40px), 110vh) rotate(var(--spin, 180deg)) scale(0.75); }
}

/* responsive */
@media (max-width: 1120px) {
  .gallery { grid-auto-rows: 48px; gap: 14px; }
}
@media (max-width: 980px) {
  .split,
  .split--reverse {
    grid-template-columns: minmax(0, 1fr);
    gap: 28px;
  }
  .split--reverse .split__media,
  .split--reverse .split__content { order: initial; }
  .split__media { max-width: 640px; margin: 0 auto; width: 100%; }
  .split__content { padding-top: 0; max-width: 680px; }
  .love__layout {
    grid-template-columns: minmax(0, 1fr);
    gap: 28px;
    max-width: 680px;
    margin-left: auto;
    margin-right: auto;
  }
  .love__photo-col { max-width: 480px; margin: 0 auto; }
  .love__text-col .letter-copy { max-width: 100%; }
}
@media (max-width: 860px) {
  .gallery { grid-auto-rows: 44px; gap: 12px; }
  .gallery__item:nth-child(1) { grid-column: span 6; grid-row: span 7; }
  .gallery__item:nth-child(2) { grid-column: span 6; grid-row: span 5; }
  .gallery__item:nth-child(3) { grid-column: span 6; grid-row: span 6; }
  .gallery__item:nth-child(4) { grid-column: span 6; grid-row: span 6; }
  .gallery__item:nth-child(5) { grid-column: span 7; grid-row: span 7; }
  .gallery__item:nth-child(6) { grid-column: span 5; grid-row: span 5; }
  .gallery__item:nth-child(7) { grid-column: span 5; grid-row: span 7; }
  .gallery__item:nth-child(8) { grid-column: span 7; grid-row: span 5; }
  .gallery__item:nth-child(9) { grid-column: span 6; grid-row: span 6; }
  .gallery__item:nth-child(10){ grid-column: span 6; grid-row: span 6; }
}
@media (max-width: 680px) {
  .wrap { width: min(100% - 40px, var(--max)); }
  .wrap--narrow { width: min(100% - 40px, var(--max-narrow)); }
  .section { padding: 72px 0; }
  .section--explain { padding-top: 84px; }
  .hero { padding: 78px 20px 68px; min-height: 94svh; }
  .envelope-scene { width: min(300px, 80vw); height: min(205px, 56vw); }
  .gallery {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    grid-auto-rows: 28px;
    gap: 10px;
  }
  .gallery__item:nth-child(1) { grid-column: 1; grid-row: span 7; }
  .gallery__item:nth-child(2) { grid-column: 2; grid-row: span 5; }
  .gallery__item:nth-child(3) { grid-column: 2; grid-row: span 7; }
  .gallery__item:nth-child(4) { grid-column: 1; grid-row: span 5; }
  .gallery__item:nth-child(5) { grid-column: 1; grid-row: span 7; }
  .gallery__item:nth-child(6) { grid-column: 2; grid-row: span 5; }
  .gallery__item:nth-child(7) { grid-column: 1 / span 2; grid-row: span 6; }
  .gallery__item:nth-child(8) { grid-column: 1; grid-row: span 6; }
  .gallery__item:nth-child(9) { grid-column: 2; grid-row: span 6; }
  .gallery__item:nth-child(10){ grid-column: 1 / span 2; grid-row: span 6; }

  .meaning__item {
    grid-template-columns: 64px minmax(0, 1fr);
    gap: 12px;
    padding: 22px 0;
  }
  .meaning__num { font-size: 24px; min-width: 28px; }
  .lightbox__stage { grid-template-columns: 44px minmax(0, 1fr) 44px; gap: 8px; }
  .lightbox__nav { width: 44px; height: 44px; }
  .moment__btn { width: 100%; justify-content: center; }
  .moment__actions { flex-direction: column; }
  .footer__inner { flex-direction: column; align-items: flex-start; }
}
@media (max-width: 420px) {
  .hero__title-line--main { font-size: clamp(3.4rem, 17vw, 5.2rem); }
  .lightbox { padding: 10px; }
  .lightbox__stage { grid-template-columns: 1fr 1fr; grid-template-areas: "fig fig" "prev next"; gap: 10px; }
  .lightbox__figure { grid-area: fig; }
  .lightbox__nav--prev { grid-area: prev; justify-self: end; }
  .lightbox__nav--next { grid-area: next; justify-self: start; }
  .lightbox__img { max-height: calc(100svh - 230px); }
  .music-player { right: 12px; bottom: 12px; padding: 7px 12px 7px 7px; }
  .music-label { display: none; }
  .meaning__item { grid-template-columns: 1fr; gap: 6px; }
  .meaning__marker { padding-top: 0; }
  .meaning__rule { max-width: 40px; }
  .photo-frame__tape { width: 56px; height: 22px; }
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
  .reveal, [data-reveal] { opacity: 1 !important; transform: none !important; }
  .petal { display: none !important; }
  .handwritten__stroke { stroke-dashoffset: 0 !important; transition: none !important; }
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
