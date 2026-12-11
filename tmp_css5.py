css = r'''
/* =========================
   GALLERY
========================= */
.section--gallery { padding-bottom: 100px; }
.gallery {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  grid-auto-rows: 54px;
  gap: 16px;
  align-items: stretch;
}
.gallery__item {
  position: relative;
  display: block;
  padding: 0;
  margin: 0;
  border: 0;
  background: #d8cdc3;
  overflow: hidden;
  border-radius: 2px;
  box-shadow: 0 10px 28px rgba(48, 35, 41, 0.1);
  cursor: pointer;
  min-height: 140px;
  transition: transform 320ms cubic-bezier(0.2, 0.8, 0.2, 1), box-shadow 320ms cubic-bezier(0.2, 0.8, 0.2, 1);
}
.gallery__item:hover {
  transform: translateY(-4px);
  box-shadow: 0 18px 40px rgba(48, 35, 41, 0.16);
}
.gallery__item:active { transform: translateY(-1px); }
.gallery__media {
  position: absolute;
  inset: 0;
  display: block;
  overflow: hidden;
}
.gallery__media::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(53, 27, 40, 0.32) 0%, rgba(53,27,40,0.0) 42%);
  opacity: 0.85;
  transition: opacity 320ms ease;
  pointer-events: none;
}
.gallery__item:hover .gallery__media::after { opacity: 1; }
.gallery__media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  filter: saturate(0.68) brightness(0.97) contrast(1.02) sepia(0.1);
  transition: transform 700ms cubic-bezier(0.2, 0.8, 0.2, 1), filter 500ms ease;
}
.gallery__item:hover .gallery__media img {
  transform: scale(1.03);
  filter: saturate(0.84) brightness(1) contrast(1.02) sepia(0.04);
}
.gallery__num {
  position: absolute;
  left: 14px;
  bottom: 12px;
  z-index: 2;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 20px;
  font-style: italic;
  color: rgba(245, 238, 229, 0.92);
  letter-spacing: 0.04em;
  line-height: 1;
}

/* masonry-like spans */
.gallery__item:nth-child(1) { grid-column: span 4; grid-row: span 7; }
.gallery__item:nth-child(2) { grid-column: span 4; grid-row: span 5; }
.gallery__item:nth-child(3) { grid-column: span 4; grid-row: span 7; }
.gallery__item:nth-child(4) { grid-column: span 3; grid-row: span 5; }
.gallery__item:nth-child(5) { grid-column: span 5; grid-row: span 7; }
.gallery__item:nth-child(6) { grid-column: span 4; grid-row: span 5; }
.gallery__item:nth-child(7) { grid-column: span 4; grid-row: span 7; }
.gallery__item:nth-child(8) { grid-column: span 3; grid-row: span 6; }
.gallery__item:nth-child(9) { grid-column: span 5; grid-row: span 6; }
.gallery__item:nth-child(10){ grid-column: span 4; grid-row: span 6; }

.gallery__hint {
  margin-top: 22px;
  text-align: center;
  font-size: 13px;
  color: #7a6d73;
  letter-spacing: 0.02em;
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
