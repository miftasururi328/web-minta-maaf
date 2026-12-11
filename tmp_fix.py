path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()
old = """@media (max-width: 420px) {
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
}"""
new = """@media (max-width: 420px) {
  .hero__title-line--main { font-size: clamp(3.4rem, 17vw, 5.2rem); }
  .lightbox { padding: 10px; }
  .lightbox__stage {
    grid-template-columns: 1fr 1fr;
    grid-template-areas: "fig fig" "prev next";
    gap: 10px;
    align-items: start;
  }
  .lightbox__figure { grid-area: fig; }
  .lightbox__nav { width: 48px; height: 48px; min-width: 48px; min-height: 48px; display: inline-flex; }
  .lightbox__nav--prev { grid-area: prev; justify-self: end; align-self: center; }
  .lightbox__nav--next { grid-area: next; justify-self: start; align-self: center; }
  .lightbox__img { max-height: calc(100svh - 240px); }
  .music-player { right: 12px; bottom: 12px; padding: 7px 12px 7px 7px; }
  .music-label { display: none; }
  .meaning__item { grid-template-columns: 1fr; gap: 6px; }
  .meaning__marker { padding-top: 0; }
  .meaning__rule { max-width: 40px; }
  .photo-frame__tape { width: 56px; height: 22px; }
}"""
if old not in css:
    print('NOT FOUND')
    # debug
    import re
    idx = css.find('.lightbox__stage { grid-template-columns: 1fr 1fr;')
    print('idx', idx)
else:
    open(path,'w',encoding='utf-8').write(css.replace(old, new))
    print('ok')
