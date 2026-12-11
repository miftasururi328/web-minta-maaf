css = r'''
/* =========================
   LETTER SECTIONS
========================= */
.section--tint { background: #efe5d8; }
.section--explain { background: #F5EEE5; padding-top: 110px; }
.section--sorry { padding-top: 100px; }

.split {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: minmax(0, 0.95fr) minmax(0, 1.05fr);
  gap: clamp(32px, 5vw, 84px);
  align-items: start;
}
.split--reverse .split__media { order: 2; }
.split--reverse .split__content { order: 1; }
.split__content { padding-top: 10px; }

.letter-copy {
  max-width: 600px;
}
.letter-copy p {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.12rem, 2.1vw, 1.38rem);
  line-height: 1.9;
  color: #3f3338;
  margin-bottom: 1.05em;
}
.letter-copy p:last-child { margin-bottom: 0; }
.letter-copy__lead {
  font-size: clamp(1.28rem, 2.5vw, 1.6rem) !important;
  color: #2f2328 !important;
  line-height: 1.75 !important;
}
.letter-copy__em {
  color: #351B28 !important;
  font-style: italic;
  border-left: 2px solid #C6A77B;
  padding-left: 20px;
  margin-top: 8px;
}

/* photo frame */
.photo-frame {
  position: relative;
  margin: 0;
  width: 100%;
}
.photo-frame__mat {
  background: #fdfaf6;
  padding: 12px;
  box-shadow: 0 18px 45px rgba(48, 35, 41, 0.13), 0 2px 6px rgba(48,35,41,0.06);
  border: 1px solid rgba(53, 27, 40, 0.06);
}
.photo-frame__img {
  width: 100%;
  height: auto;
  display: block;
  filter: saturate(0.72) brightness(0.98) contrast(1.02) sepia(0.12);
  transition: transform 900ms cubic-bezier(0.2, 0.8, 0.2, 1), filter 600ms ease;
}
.photo-frame:hover .photo-frame__img {
  transform: scale(1.015);
  filter: saturate(0.82) brightness(1) contrast(1.02) sepia(0.06);
}
.photo-frame__mat { overflow: hidden; }
.photo-frame__caption {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 14px;
  padding: 0 4px;
}
.photo-frame__caption-mark {
  width: 18px;
  height: 1px;
  background: #C6A77B;
  flex-shrink: 0;
}
.photo-frame__caption-text {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 16px;
  font-style: italic;
  color: #7a6d73;
  letter-spacing: 0.01em;
}
.photo-frame__tape {
  position: absolute;
  width: 72px;
  height: 26px;
  background: rgba(245, 235, 214, 0.72);
  border: 1px solid rgba(198, 167, 123, 0.2);
  z-index: 2;
  backdrop-filter: blur(1px);
  box-shadow: 0 2px 4px rgba(0,0,0,0.04);
}
.photo-frame__tape--tl { top: 18px; left: -10px; transform: rotate(-8deg); }
.photo-frame__tape--tr { top: 18px; right: -10px; transform: rotate(7deg); }
.photo-frame--offset { transform: rotate(1.2deg); }
.photo-frame--hero { transform: rotate(-1deg); }

/* breath divider */
.breath {
  padding: 54px 24px 60px;
  background: #F5EEE5;
  text-align: center;
}
.breath__inner {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  margin-bottom: 24px;
}
.breath__line {
  width: min(120px, 18vw);
  height: 1px;
  background: linear-gradient(to right, transparent, #C6A77B);
}
.breath__line:last-child {
  background: linear-gradient(to left, transparent, #C6A77B);
}
.breath__diamond {
  width: 6px;
  height: 6px;
  border: 1px solid #C6A77B;
  transform: rotate(45deg);
  flex-shrink: 0;
}
.breath__text {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.2rem, 2.8vw, 1.8rem);
  font-style: italic;
  color: #6d5a62;
  letter-spacing: 0.01em;
  max-width: 700px;
  margin: 0 auto;
  line-height: 1.6;
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
