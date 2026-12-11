css = r'''
/* =========================
   LOVE / DECLARATION
========================= */
.section--love {
  background: #F5EEE5;
  padding-top: 100px;
  padding-bottom: 110px;
  overflow: hidden;
}
.love__ambient { position: absolute; inset: 0; pointer-events: none; }
.love__glow {
  position: absolute;
  width: min(700px, 80vw);
  height: min(700px, 80vw);
  left: 50%;
  top: 45%;
  transform: translate(-50%, -50%);
  background: radial-gradient(circle at 50% 50%, rgba(197, 143, 152, 0.22), rgba(197,143,152,0.0) 68%);
  filter: blur(10px);
}
.love__intro { text-align: center; margin-bottom: 40px; position: relative; z-index: 1; }
.love__layout {
  display: grid;
  grid-template-columns: minmax(0, 420px) minmax(0, 1fr);
  gap: clamp(28px, 5vw, 72px);
  align-items: center;
  margin-bottom: 56px;
  position: relative;
  z-index: 1;
}
.love__photo-col { width: 100%; }
.photo-frame--portrait .photo-frame__mat { padding: 14px; }
.love__text-col .letter-copy { max-width: 520px; }

.love__declaration {
  text-align: center;
  max-width: 920px;
  margin: 0 auto;
  padding-top: 30px;
  position: relative;
  z-index: 1;
}
.love__declaration-small {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.1rem, 2.2vw, 1.4rem);
  color: #6d5a62;
  font-style: italic;
  margin-bottom: 22px;
}
.handwritten {
  position: relative;
  padding: 10px 0 18px;
  margin: 0 auto 24px;
}
.handwritten__line { margin: 0; line-height: 1.05; }
.handwritten__line--a { margin-bottom: 6px; }
.handwritten__text {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(2.6rem, 7.2vw, 5.6rem);
  font-weight: 500;
  font-style: italic;
  color: #351B28;
  letter-spacing: -0.01em;
  display: inline-block;
  position: relative;
}
.handwritten__text--accent {
  font-size: clamp(3.4rem, 9.5vw, 7.4rem);
  color: #8f3f54;
  font-weight: 600;
  text-shadow: 0 6px 30px rgba(143, 63, 84, 0.12);
}
.handwritten__underline {
  width: min(420px, 72vw);
  margin: 16px auto 0;
  color: #C6A77B;
}
.handwritten__underline svg { width: 100%; height: 20px; display: block; }
.handwritten__stroke {
  stroke-dasharray: 900;
  stroke-dashoffset: 900;
  transition: stroke-dashoffset 1400ms cubic-bezier(0.22, 1, 0.36, 1);
}
.love__declaration.is-drawn .handwritten__stroke { stroke-dashoffset: 0; }

.love__declaration-after {
  font-family: 'DM Sans', sans-serif;
  font-size: 15px;
  line-height: 1.9;
  color: #5e4f56;
  max-width: 640px;
  margin: 0 auto 14px;
}
.love__declaration-thanks {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.2rem, 2.4vw, 1.6rem);
  color: #351B28;
  font-style: italic;
  margin-top: 10px;
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
