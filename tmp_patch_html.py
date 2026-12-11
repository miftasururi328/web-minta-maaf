path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()

old = """<body>
  <!-- ambient grain -->
  <div class="grain" aria-hidden="true"></div>"""
new = """<body>
  <!-- scroll progress -->
  <div class="scroll-progress" aria-hidden="true">
    <span class="scroll-progress__bar" id="scrollProgressBar"></span>
  </div>

  <!-- ambient grain -->
  <div class="grain" aria-hidden="true"></div>
  <div class="ambient-particles" id="ambientParticles" aria-hidden="true"></div>"""
assert old in html
html = html.replace(old, new)

old2 = """  <!-- music player -->
  <div class="music-player" id="musicPlayer">
    <button class="music-toggle" id="musicToggle" aria-label="Putar musik" aria-pressed="false" title="Putar musik">
      <span class="music-icon music-icon--play" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M8 5.5v13l11-6.5L8 5.5z"/></svg>
      </span>
      <span class="music-icon music-icon--pause" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M7 5h3v14H7V5zm7 0h3v14h-3V5z"/></svg>
      </span>
    </button>
    <span class="music-label" id="musicLabel">Musik</span>
    <audio id="bgMusic" preload="none" loop>
      <source src="music.mp3" type="audio/mpeg">
    </audio>
  </div>"""
new2 = """  <!-- music player -->
  <div class="music-player" id="musicPlayer">
    <button class="music-toggle" id="musicToggle" aria-label="Putar musik" aria-pressed="false" title="Putar musik">
      <span class="music-icon music-icon--play" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M8 5.5v13l11-6.5L8 5.5z"/></svg>
      </span>
      <span class="music-icon music-icon--pause" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M7 5h3v14H7V5zm7 0h3v14h-3V5z"/></svg>
      </span>
      <span class="music-eq" aria-hidden="true"><span></span><span></span><span></span></span>
    </button>
    <span class="music-label" id="musicLabel">Musik</span>
    <audio id="bgMusic" preload="none" loop>
      <source src="music.mp3" type="audio/mpeg">
    </audio>
  </div>"""
assert old2 in html
html = html.replace(old2, new2)

old3 = """  <footer class="footer">
    <div class="wrap footer__inner">
      <p class="footer__mark">A Letter for Nanda</p>
      <p class="footer__note">Dibuat dengan hati yang tulus.</p>
    </div>
  </footer>"""
new3 = """  <footer class="footer">
    <div class="wrap footer__inner">
      <p class="footer__mark">A Letter for Nanda</p>
      <p class="footer__note">Dibuat dengan hati yang tulus.</p>
    </div>
  </footer>

  <button class="back-top" id="backTop" aria-label="Kembali ke atas" type="button">
    <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>
  </button>"""
assert old3 in html
html = html.replace(old3, new3)

# add parallax attributes on some elements
html = html.replace('<div class="hero__glow hero__glow--a"></div>', '<div class="hero__glow hero__glow--a" data-parallax="0.12"></div>', 1)
html = html.replace('<div class="hero__glow hero__glow--b"></div>', '<div class="hero__glow hero__glow--b" data-parallax="0.08"></div>', 1)
html = html.replace('<div class="section__watermark" aria-hidden="true">01</div>', '<div class="section__watermark" aria-hidden="true" data-parallax="0.05">01</div>', 1)
html = html.replace('<div class="section__watermark section__watermark--right" aria-hidden="true">02</div>', '<div class="section__watermark section__watermark--right" aria-hidden="true" data-parallax="0.05">02</div>', 1)
html = html.replace('<div class="love__glow"></div>', '<div class="love__glow" data-parallax="0.06"></div>', 1)
html = html.replace('<div class="closing__glow closing__glow--a"></div>', '<div class="closing__glow closing__glow--a" data-parallax="0.07"></div>', 1)
html = html.replace('<div class="closing__glow closing__glow--b"></div>', '<div class="closing__glow closing__glow--b" data-parallax="0.05"></div>', 1)

# mark important lines for soft highlight
html = html.replace('<p class="letter-copy__em">Aku berharap kamu bisa memahami maksudku, bukan hanya dari kata-kata ini, tetapi juga dari bagaimana aku bersikap.</p>',
'''<p class="letter-copy__em" data-highlight>Aku berharap kamu bisa memahami maksudku, bukan hanya dari kata-kata ini, tetapi juga dari bagaimana aku bersikap.</p>''', 1)
html = html.replace('<p class="letter-copy__em">Aku hanya ingin mengakui semuanya dan meminta maaf dengan sungguh-sungguh.</p>',
'''<p class="letter-copy__em" data-highlight>Aku hanya ingin mengakui semuanya dan meminta maaf dengan sungguh-sungguh.</p>''', 1)

open(path,'w',encoding='utf-8').write(html)
print('ok')
