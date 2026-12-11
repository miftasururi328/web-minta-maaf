css = r'''
/* =========================
   LIGHTBOX
========================= */
.lightbox {
  position: fixed;
  inset: 0;
  z-index: 900;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 18px;
}
.lightbox.is-open { display: flex; }
.lightbox__backdrop {
  position: absolute;
  inset: 0;
  background: rgba(28, 16, 22, 0.92);
}
.lightbox__chrome {
  position: relative;
  z-index: 2;
  width: min(100%, 1120px);
  max-height: calc(100svh - 36px);
  display: flex;
  flex-direction: column;
  margin: 0 auto;
}
.lightbox__topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 4px 4px 14px;
  color: #F5EEE5;
  flex-shrink: 0;
}
.lightbox__counter {
  font-family: 'DM Sans', sans-serif;
  font-size: 12px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: rgba(245, 238, 229, 0.78);
  min-width: 60px;
}
.lightbox__close {
  width: 46px;
  height: 46px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: #F5EEE5;
  border: 1px solid rgba(245, 238, 229, 0.22);
  background: rgba(245, 238, 229, 0.04);
  border-radius: 50%;
  transition: background-color 220ms ease, transform 220ms ease, border-color 220ms ease;
  margin-left: auto;
}
.lightbox__close:hover {
  background: rgba(245, 238, 229, 0.1);
  border-color: rgba(245, 238, 229, 0.45);
  transform: scale(1.04);
}
.lightbox__stage {
  flex: 1 1 auto;
  min-height: 0;
  display: grid;
  grid-template-columns: 56px minmax(0, 1fr) 56px;
  align-items: center;
  gap: 16px;
}
.lightbox__figure {
  margin: 0;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.lightbox__img-wrap {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 200px;
}
.lightbox__img {
  max-width: 100%;
  max-height: calc(100svh - 190px);
  width: auto;
  height: auto;
  object-fit: contain;
  display: block;
  margin: 0 auto;
  box-shadow: 0 18px 60px rgba(0,0,0,0.35);
  background: #1a1116;
}
.lightbox__cap {
  margin-top: 14px;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 18px;
  font-style: italic;
  color: rgba(245, 238, 229, 0.7);
  text-align: center;
  min-height: 1.4em;
}
.lightbox__nav {
  width: 52px;
  height: 52px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: #F5EEE5;
  border: 1px solid rgba(245, 238, 229, 0.2);
  background: rgba(245, 238, 229, 0.04);
  border-radius: 50%;
  transition: background-color 220ms ease, transform 220ms ease, border-color 220ms ease;
  justify-self: center;
}
.lightbox__nav:hover {
  background: rgba(245, 238, 229, 0.1);
  border-color: rgba(245, 238, 229, 0.45);
  transform: scale(1.04);
}
.lightbox__nav:active { transform: scale(0.98); }
.lightbox__dots {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 8px;
  padding: 14px 0 4px;
  min-height: 24px;
  flex-wrap: wrap;
}
.lightbox__dot {
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: rgba(245, 238, 229, 0.28);
  transition: transform 220ms ease, background-color 220ms ease;
}
.lightbox__dot.is-active {
  background: #C6A77B;
  transform: scale(1.5);
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
