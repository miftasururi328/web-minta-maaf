rest = r"""
    <!-- SECTION 4: GALLERY -->
    <section class="section section--gallery section--tint" id="gallery" aria-labelledby="gallery-title">
      <div class="wrap">
        <div class="section__head reveal">
          <p class="eyebrow">
            <span class="eyebrow__line" aria-hidden="true"></span>
            <span class="eyebrow__text">Galeri kecil</span>
            <span class="eyebrow__line" aria-hidden="true"></span>
          </p>
          <h2 class="section__title section__title--center" id="gallery-title">Little moments, special memories.</h2>
          <p class="section__lede">Sedikit bagian dari hal-hal indah yang ingin aku abadikan.</p>
        </div>

        <div class="gallery" id="galleryGrid" aria-label="Galeri foto Nanda">
          <button class="gallery__item reveal" data-index="0" aria-label="Buka foto 1 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-01.jpeg" alt="Potret Nanda mengenakan kacamata dengan senyum lembut" loading="lazy" width="3120" height="4160">
            </span>
            <span class="gallery__num" aria-hidden="true">01</span>
          </button>
          <button class="gallery__item reveal" data-index="1" aria-label="Buka foto 2 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-02.jpeg" alt="Potret Nanda yang tenang dengan cahaya lembut" loading="lazy" width="3120" height="4160">
            </span>
            <span class="gallery__num" aria-hidden="true">02</span>
          </button>
          <button class="gallery__item reveal" data-index="2" aria-label="Buka foto 3 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-03.jpeg" alt="Nanda tersenyum hangat ke arah kamera" loading="lazy" width="3120" height="4160">
            </span>
            <span class="gallery__num" aria-hidden="true">03</span>
          </button>
          <button class="gallery__item reveal" data-index="3" aria-label="Buka foto 4 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-04.jpeg" alt="Nanda dalam potret santai" loading="lazy" width="960" height="1280">
            </span>
            <span class="gallery__num" aria-hidden="true">04</span>
          </button>
          <button class="gallery__item reveal" data-index="4" aria-label="Buka foto 5 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-05.jpeg" alt="Nanda dengan ekspresi lembut" loading="lazy" width="3120" height="4160">
            </span>
            <span class="gallery__num" aria-hidden="true">05</span>
          </button>
          <button class="gallery__item reveal" data-index="5" aria-label="Buka foto 6 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-06.jpeg" alt="Potret Nanda dengan suasana hangat" loading="lazy" width="960" height="1280">
            </span>
            <span class="gallery__num" aria-hidden="true">06</span>
          </button>
          <button class="gallery__item reveal" data-index="6" aria-label="Buka foto 7 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-07.jpeg" alt="Nanda dalam momen yang tenang" loading="lazy" width="3120" height="4160">
            </span>
            <span class="gallery__num" aria-hidden="true">07</span>
          </button>
          <button class="gallery__item reveal" data-index="7" aria-label="Buka foto 8 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-08.jpeg" alt="Potret dekat Nanda dengan tatapan lembut" loading="lazy" width="3120" height="4160">
            </span>
            <span class="gallery__num" aria-hidden="true">08</span>
          </button>
          <button class="gallery__item reveal" data-index="8" aria-label="Buka foto 9 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-09.jpeg" alt="Nanda dengan senyum yang manis" loading="lazy" width="3024" height="4032">
            </span>
            <span class="gallery__num" aria-hidden="true">09</span>
          </button>
          <button class="gallery__item reveal" data-index="9" aria-label="Buka foto 10 dari 10">
            <span class="gallery__media">
              <img src="photos/photo-10.jpeg" alt="Potret Nanda yang penuh pesona" loading="lazy" width="3120" height="4160">
            </span>
            <span class="gallery__num" aria-hidden="true">10</span>
          </button>
        </div>
        <p class="gallery__hint reveal">Sentuh foto untuk melihat lebih dekat.</p>
      </div>
    </section>

    <!-- SECTION 5: WHAT I REALLY MEAN -->
    <section class="section section--mean" id="meaning" aria-labelledby="meaning-title">
      <div class="wrap">
        <div class="section__head reveal">
          <p class="eyebrow">
            <span class="eyebrow__line" aria-hidden="true"></span>
            <span class="eyebrow__text">Yang sebenarnya ingin aku sampaikan</span>
            <span class="eyebrow__line" aria-hidden="true"></span>
          </p>
          <h2 class="section__title section__title--center" id="meaning-title">What I really mean.</h2>
        </div>

        <div class="meaning reveal">
          <div class="meaning__item">
            <div class="meaning__marker">
              <span class="meaning__num">I</span>
              <span class="meaning__rule" aria-hidden="true"></span>
            </div>
            <div class="meaning__body">
              <p class="meaning__label">The past is the past</p>
              <p class="meaning__text">Aku sudah berdamai dengan apa yang pernah terjadi.</p>
            </div>
          </div>
          <div class="meaning__item">
            <div class="meaning__marker">
              <span class="meaning__num">II</span>
              <span class="meaning__rule" aria-hidden="true"></span>
            </div>
            <div class="meaning__body">
              <p class="meaning__label">I’m truly sorry</p>
              <p class="meaning__text">Maaf untuk setiap kesalahan yang pernah aku lakukan, baik yang aku sadari maupun tidak.</p>
            </div>
          </div>
          <div class="meaning__item">
            <div class="meaning__marker">
              <span class="meaning__num">III</span>
              <span class="meaning__rule" aria-hidden="true"></span>
            </div>
            <div class="meaning__body">
              <p class="meaning__label">You matter to me</p>
              <p class="meaning__text">Aku ingin kamu tahu bahwa kamu berarti dan aku benar-benar sayang sama kamu.</p>
            </div>
          </div>
        </div>

        <figure class="meaning__photo reveal">
          <div class="meaning__photo-frame">
            <img src="photos/photo-08.jpeg" alt="Potret Nanda yang hangat" loading="lazy" width="3120" height="4160">
          </div>
          <figcaption class="meaning__photo-cap">Seseorang yang berarti.</figcaption>
        </figure>
      </div>
    </section>
"""
with open('index.html','a',encoding='utf-8') as f: f.write(rest)
print('ok')
