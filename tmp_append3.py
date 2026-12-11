rest = r"""
    <!-- SECTION 6: INTERACTIVE -->
    <section class="section section--interactive section--tint" id="moment" aria-labelledby="moment-title">
      <div class="wrap wrap--narrow">
        <div class="moment reveal">
          <p class="eyebrow">
            <span class="eyebrow__line" aria-hidden="true"></span>
            <span class="eyebrow__text">Sebentar saja</span>
            <span class="eyebrow__line" aria-hidden="true"></span>
          </p>
          <h2 class="section__title section__title--center" id="moment-title">Take your time.</h2>
          <p class="moment__lede">Tidak perlu buru-buru. Baca dan rasakan pelan-pelan.</p>

          <div class="moment__actions">
            <button class="moment__btn moment__btn--primary" id="btnRead" type="button">
              <span class="moment__btn-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M20 6L9 17l-5-5"/></svg>
              </span>
              <span class="moment__btn-label">Aku sudah membaca</span>
            </button>
            <button class="moment__btn moment__btn--secondary" id="btnHug" type="button">
              <span class="moment__btn-icon" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 21s-7.5-4.35-10.2-8.7C.33 9.96 1.02 7.2 2.88 5.34A5.4 5.4 0 0112 6.24a5.4 5.4 0 019.12-.9c1.86 1.86 2.55 4.62 1.08 6.96C19.5 16.65 12 21 12 21z"/></svg>
              </span>
              <span class="moment__btn-label">Peluk jauh untuk Nanda</span>
            </button>
          </div>

          <div class="moment__response" id="momentResponse" aria-live="polite" aria-atomic="true">
            <div class="moment__message" id="momentMessage"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 7: FINAL CLOSING -->
    <section class="section section--closing" id="closing" aria-labelledby="closing-title">
      <div class="closing__ambient" aria-hidden="true">
        <div class="closing__glow closing__glow--a"></div>
        <div class="closing__glow closing__glow--b"></div>
      </div>
      <div class="wrap wrap--narrow">
        <div class="closing__inner reveal">
          <p class="eyebrow eyebrow--light">
            <span class="eyebrow__line" aria-hidden="true"></span>
            <span class="eyebrow__text">Penutup</span>
            <span class="eyebrow__line" aria-hidden="true"></span>
          </p>
          <p class="closing__name">Nanda&hellip;</p>
          <h2 class="closing__title" id="closing-title">
            <span class="closing__line">Aku hanya ingin semuanya jelas.</span>
            <span class="closing__line closing__line--soft">Aku sudah selesai dengan masa laluku, dan aku tidak ingin kesalahpahaman itu membuat kamu meragukan perasaanku.</span>
          </h2>
          <p class="closing__body">Maaf untuk semua salahku selama ini.</p>
          <p class="closing__body">Terima kasih sudah hadir.</p>

          <div class="closing__vow" aria-label="Pesan utama">
            <p class="closing__vow-line">My past is behind me.</p>
            <p class="closing__vow-line closing__vow-line--gold">You are someone I care about.</p>
          </div>

          <div class="closing__sign">
            <span class="closing__sign-rule" aria-hidden="true"></span>
            <p class="closing__sign-text">Aku sayang kamu, Nanda. Banget.</p>
            <span class="closing__sign-rule" aria-hidden="true"></span>
          </div>

          <p class="closing__from">dengan tulus, dari hati</p>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap footer__inner">
      <p class="footer__mark">A Letter for Nanda</p>
      <p class="footer__note">Dibuat dengan hati yang tulus.</p>
    </div>
  </footer>
"""
with open('index.html','a',encoding='utf-8') as f: f.write(rest)
print('ok')
