css = r'''
/* =========================
   MUSIC PLAYER
========================= */
.music-player {
  position: fixed;
  right: 18px;
  bottom: 18px;
  z-index: 700;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 8px 14px 8px 8px;
  background: rgba(251, 247, 242, 0.92);
  border: 1px solid rgba(53, 27, 40, 0.12);
  border-radius: 999px;
  box-shadow: 0 8px 28px rgba(48, 35, 41, 0.1);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  transition: transform 320ms cubic-bezier(0.2, 0.8, 0.2, 1), box-shadow 320ms cubic-bezier(0.2, 0.8, 0.2, 1);
}
.music-player:hover { transform: translateY(-2px); box-shadow: 0 12px 32px rgba(48,35,41,0.14); }
.music-toggle {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: #351B28;
  color: #F5EEE5;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: background-color 320ms cubic-bezier(0.2, 0.8, 0.2, 1), transform 160ms ease;
}
.music-toggle:hover { background: #4a2638; }
.music-toggle:active { transform: scale(0.96); }
.music-toggle:focus-visible,
.btn-open:focus-visible,
.moment__btn:focus-visible,
.gallery__item:focus-visible,
.lightbox__close:focus-visible,
.lightbox__nav:focus-visible,
.scroll-cue:focus-visible {
  outline: 2px solid #C6A77B;
  outline-offset: 3px;
}
.music-icon { display: inline-flex; align-items: center; justify-content: center; }
.music-icon--pause { display: none; }
.music-toggle.is-playing .music-icon--play { display: none; }
.music-toggle.is-playing .music-icon--pause { display: inline-flex; }
.music-label {
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #5e4f56;
  white-space: nowrap;
}

/* =========================
   HERO / OPENING
========================= */
.hero {
  position: relative;
  min-height: 100svh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 88px 24px 72px;
  background-color: #25111c;
  background-image:
    radial-gradient(ellipse 900px 500px at 20% 20%, rgba(198, 167, 123, 0.16), transparent 70%),
    radial-gradient(ellipse 700px 600px at 78% 75%, rgba(197, 143, 152, 0.18), transparent 70%),
    linear-gradient(180deg, #2a121f 0%, #3a1d2c 45%, #2c1522 100%);
  color: #F5EEE5;
  overflow: hidden;
}
.hero__ambient { position: absolute; inset: 0; pointer-events: none; }
.hero__glow { position: absolute; border-radius: 50%; filter: blur(2px); }
.hero__glow--a {
  width: min(520px, 60vw); height: min(520px, 60vw); top: -8%; right: 8%;
  background: radial-gradient(circle at 30% 30%, rgba(198,167,123,0.28), rgba(198,167,123,0.0) 70%);
}
.hero__glow--b {
  width: min(420px, 50vw); height: min(420px, 50vw); bottom: 10%; left: 5%;
  background: radial-gradient(circle at 40% 40%, rgba(197,143,152,0.2), rgba(197,143,152,0.0) 72%);
}
.hero__inner {
  position: relative; z-index: 2; width: min(100%, 860px); margin: 0 auto;
  text-align: center; display: flex; flex-direction: column; align-items: center;
}
.hero__eyebrow { color: #d8c39f; margin-bottom: 28px; }
.hero__eyebrow .eyebrow__line { background: rgba(198, 167, 123, 0.6); }
.hero__kicker {
  font-size: 12px; font-weight: 400; letter-spacing: 0.22em; text-transform: uppercase;
  color: rgba(245, 238, 229, 0.68); margin-top: 28px; margin-bottom: 14px;
}
.hero__title {
  font-family: 'Playfair Display', Georgia, serif; font-weight: 400; line-height: 0.95;
  letter-spacing: -0.02em; margin: 0; color: #f8f2ea;
}
.hero__title-line { display: block; }
.hero__title-line--soft {
  font-family: 'Cormorant Garamond', 'Times New Roman', serif; font-size: clamp(2rem, 6vw, 4rem);
  font-style: italic; font-weight: 400; color: #d9b4bb; letter-spacing: 0.01em; margin-bottom: 6px; line-height: 1.1;
}
.hero__title-line--main {
  font-size: clamp(3.8rem, 12vw, 8.6rem); color: #f9f3eb; text-shadow: 0 8px 40px rgba(0,0,0,0.18);
}
.hero__sub {
  font-family: 'Cormorant Garamond', 'Times New Roman', serif; font-size: clamp(1.15rem, 2.6vw, 1.65rem);
  line-height: 1.75; color: rgba(245, 238, 229, 0.82); max-width: 560px; margin: 28px auto 0; text-wrap: balance;
}
.hero__actions { margin-top: 38px; display: flex; flex-direction: column; align-items: center; gap: 18px; }
.hero__note {
  font-family: 'Cormorant Garamond', 'Times New Roman', serif; font-size: 17px; letter-spacing: 0.02em;
  color: rgba(245, 238, 229, 0.58); font-style: italic;
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
