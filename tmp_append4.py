rest = r"""
  <!-- LIGHTBOX -->
  <div class="lightbox" id="lightbox" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Foto diperbesar">
    <div class="lightbox__backdrop" id="lightboxBackdrop"></div>
    <div class="lightbox__chrome">
      <div class="lightbox__topbar">
        <p class="lightbox__counter" id="lightboxCounter" aria-live="polite">1 / 10</p>
        <button class="lightbox__close" id="lightboxClose" aria-label="Tutup foto" type="button">
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
        </button>
      </div>
      <div class="lightbox__stage">
        <button class="lightbox__nav lightbox__nav--prev" id="lightboxPrev" aria-label="Foto sebelumnya" type="button">
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>
        </button>
        <figure class="lightbox__figure">
          <div class="lightbox__img-wrap">
            <img class="lightbox__img" id="lightboxImg" src="" alt="" width="3120" height="4160">
          </div>
          <figcaption class="lightbox__cap" id="lightboxCap">A little moment.</figcaption>
        </figure>
        <button class="lightbox__nav lightbox__nav--next" id="lightboxNext" aria-label="Foto berikutnya" type="button">
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>
        </button>
      </div>
      <div class="lightbox__dots" id="lightboxDots" aria-hidden="true"></div>
    </div>
  </div>

  <script src="script.js"></script>
</body>
</html>
"""
with open('index.html','a',encoding='utf-8') as f: f.write(rest)
print('ok')
