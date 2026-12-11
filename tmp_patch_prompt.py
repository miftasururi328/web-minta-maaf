path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()

# Update opening copy/button per prompt
html = html.replace(
'''      <p class="eyebrow hero__eyebrow" data-reveal>
        <span class="eyebrow__line" aria-hidden="true"></span>
        <span class="eyebrow__text">A Little Letter</span>
        <span class="eyebrow__line" aria-hidden="true"></span>
      </p>''',
'''      <p class="eyebrow hero__eyebrow" data-reveal>
        <span class="eyebrow__line" aria-hidden="true"></span>
        <span class="eyebrow__text">Something Special For You</span>
        <span class="eyebrow__line" aria-hidden="true"></span>
      </p>''')

html = html.replace(
'''      <p class="hero__kicker" data-reveal>Untuk seseorang yang berarti.</p>
      <h1 class="hero__title" data-reveal>
        <span class="hero__title-line hero__title-line--soft">For</span>
        <span class="hero__title-line hero__title-line--main">Nanda.</span>
      </h1>
      <p class="hero__sub" data-reveal>Ada beberapa hal yang ingin aku sampaikan dari hati.</p>''',
'''      <p class="hero__kicker" data-reveal>A love story, an apology, and a promise to be better.</p>
      <h1 class="hero__title" data-reveal>
        <span class="hero__title-line hero__title-line--soft">Maaf &amp; Cinta untuk</span>
        <span class="hero__title-line hero__title-line--main">Nanda <span class="hero__heart" aria-hidden="true">♡</span></span>
      </h1>
      <p class="hero__sub" data-reveal>Ada sesuatu yang ingin aku sampaikan, bukan hanya melalui kata-kata, tetapi juga melalui setiap kenangan yang pernah kita lewati.</p>''')

html = html.replace(
'''      <div class="hero__actions" data-reveal>
        <button class="btn-open" id="openLetterBtn" aria-controls="letterBody" aria-expanded="false">
          <span class="btn-open__label">Buka Suratku</span>
          <span class="btn-open__icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
          </span>
        </button>
        <p class="hero__note">Dibaca pelan-pelan saja.</p>
      </div>''',
'''      <div class="hero__actions" data-reveal>
        <button class="btn-open" id="openLetterBtn" aria-controls="letterBody" aria-expanded="false">
          <span class="btn-open__label">Open Our Story ♡</span>
          <span class="btn-open__icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
          </span>
        </button>
        <p class="hero__note">Tekan untuk mulai, pelan-pelan saja.</p>
      </div>''')

# Add nav
old_nav = """  <header class="hero" id="opening">
    <div class="hero__ambient" aria-hidden="true">"""
new_nav = """  <header class="hero" id="opening">
    <nav class="hero-nav" aria-label="Navigasi utama">
      <a class="hero-nav__brand" href="#opening" aria-label="Ke awal">For Nanda</a>
      <div class="hero-nav__links">
        <a class="hero-nav__link" href="#gallery">Memories</a>
        <a class="hero-nav__link" href="#meaning">Journey</a>
        <a class="hero-nav__link" href="#explain">Letter</a>
        <a class="hero-nav__link" href="#closing">Forever</a>
      </div>
    </nav>
    <div class="hero__ambient" aria-hidden="true">"""
if old_nav not in html:
    print('NOT FOUND NAV')
else:
    html = html.replace(old_nav, new_nav)

# Add an explore button below actions? keep simple: add secondary link
html = html.replace(
'''        <p class="hero__note">Tekan untuk mulai, pelan-pelan saja.</p>
      </div>''',
'''        <a class="hero__explore" href="#gallery" id="exploreStoryBtn">Explore Our Story</a>
        <p class="hero__note">Tekan untuk mulai, pelan-pelan saja.</p>
      </div>''')

# music player: add track selector
html = html.replace(
'''    <div class="music-meta">
      <span class="music-title" id="musicTitle">Komang</span>
      <span class="music-label" id="musicLabel">Raim Laode <span class="music-status" id="musicStatus">· siap diputar</span></span>
    </div>''',
'''    <div class="music-meta">
      <span class="music-title" id="musicTitle">Komang</span>
      <span class="music-label" id="musicLabel">Raim Laode <span class="music-status" id="musicStatus">· siap diputar</span></span>
      <select class="music-track" id="musicTrack" aria-label="Pilih lagu">
        <option value="music.mp3" data-title="Komang" data-artist="Raim Laode" selected>Komang — Raim Laode</option>
        <option value="sempurna.mp3" data-title="Sempurna" data-artist="Andra and The Backbone">Sempurna — Andra and The Backbone</option>
      </select>
    </div>''')

# final closing add requested lines
html = html.replace(
'''          <p class="closing__name">Nanda&hellip;</p>
          <h2 class="closing__title" id="closing-title">
            <span class="closing__line">Aku hanya ingin semuanya jelas.</span>
            <span class="closing__line closing__line--soft">Aku sudah selesai dengan masa laluku, dan aku tidak ingin kesalahpahaman itu membuat kamu meragukan perasaanku.</span>
          </h2>''',
'''          <p class="closing__name">Nanda&hellip;</p>
          <h2 class="closing__title" id="closing-title">
            <span class="closing__line">Thank You For Being Part Of My Story.</span>
            <span class="closing__line closing__line--soft">Semoga kita bisa terus belajar memahami, memperbaiki, dan menjaga apa yang sedang kita jalani.</span>
          </h2>
          <p class="closing__body closing__body--soft">Aku hanya ingin semuanya jelas. Aku sudah selesai dengan masa laluku, dan aku tidak ingin kesalahpahaman itu membuat kamu meragukan perasaanku.</p>''')

open(path,'w',encoding='utf-8').write(html)
print('ok')
