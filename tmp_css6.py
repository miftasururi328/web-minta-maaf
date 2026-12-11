css = r'''
/* =========================
   MEANING (editorial, not 3 same cards)
========================= */
.section--mean {
  background: #F5EEE5;
  padding-bottom: 100px;
}
.meaning {
  max-width: 760px;
  margin: 0 auto;
  border-top: 1px solid rgba(53, 27, 40, 0.16);
}
.meaning__item {
  display: grid;
  grid-template-columns: 92px minmax(0, 1fr);
  gap: 24px;
  padding: 28px 0;
  border-bottom: 1px solid rgba(53, 27, 40, 0.16);
  align-items: start;
}
.meaning__marker {
  display: flex;
  align-items: flex-start;
  gap: 16px;
  padding-top: 6px;
}
.meaning__num {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 28px;
  line-height: 1;
  color: #C6A77B;
  font-style: italic;
  min-width: 34px;
}
.meaning__rule {
  flex: 1;
  height: 1px;
  background: rgba(198, 167, 123, 0.55);
  margin-top: 14px;
  min-width: 18px;
}
.meaning__label {
  font-family: 'DM Sans', sans-serif;
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: #351B28;
  margin-bottom: 10px;
}
.meaning__text {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(1.35rem, 3.2vw, 2.1rem);
  line-height: 1.45;
  color: #2f2328;
  max-width: 620px;
  text-wrap: balance;
}
.meaning__photo {
  margin: 52px auto 0;
  max-width: 520px;
  text-align: center;
}
.meaning__photo-frame {
  padding: 12px;
  background: #fbf7f2;
  border: 1px solid rgba(53,27,40,0.06);
  box-shadow: 0 16px 38px rgba(48,35,41,0.1);
  overflow: hidden;
}
.meaning__photo-frame img {
  width: 100%;
  height: min(62vw, 560px);
  object-fit: cover;
  object-position: center 20%;
  filter: saturate(0.7) brightness(0.98) sepia(0.1);
  display: block;
  transition: transform 900ms cubic-bezier(0.2,0.8,0.2,1);
}
.meaning__photo-frame:hover img { transform: scale(1.015); }
.meaning__photo-cap {
  margin-top: 14px;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 17px;
  font-style: italic;
  color: #7a6d73;
}

/* =========================
   INTERACTIVE
========================= */
.section--interactive { padding-top: 96px; padding-bottom: 96px; }
.moment {
  text-align: center;
  max-width: 720px;
  margin: 0 auto;
  padding: clamp(28px, 5vw, 56px) clamp(20px, 4vw, 48px);
  background: rgba(251, 247, 242, 0.7);
  border: 1px solid rgba(53, 27, 40, 0.1);
  box-shadow: 0 10px 36px rgba(48, 35, 41, 0.05);
}
.moment__lede {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.1rem, 2.2vw, 1.35rem);
  color: #5e4f56;
  line-height: 1.8;
  margin: -8px auto 30px;
  max-width: 460px;
}
.moment__actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 14px;
  margin-bottom: 10px;
}
.moment__btn {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  min-height: 52px;
  padding: 14px 24px;
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  border: 1px solid transparent;
  transition: transform 220ms ease, background-color 280ms ease, color 280ms ease, border-color 280ms ease, box-shadow 280ms ease;
}
.moment__btn:hover { transform: translateY(-2px); }
.moment__btn:active { transform: translateY(0); }
.moment__btn--primary {
  background: #351B28;
  color: #F5EEE5;
  border-color: #351B28;
}
.moment__btn--primary:hover {
  background: #4a2638;
  box-shadow: 0 10px 24px rgba(53, 27, 40, 0.18);
}
.moment__btn--secondary {
  background: transparent;
  color: #351B28;
  border-color: rgba(53, 27, 40, 0.35);
}
.moment__btn--secondary:hover {
  background: rgba(53, 27, 40, 0.05);
  border-color: rgba(53, 27, 40, 0.6);
}
.moment__btn-icon { display: inline-flex; align-items: center; justify-content: center; }
.moment__response {
  min-height: 0;
  margin-top: 22px;
}
.moment__message {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.2rem, 2.6vw, 1.7rem);
  line-height: 1.7;
  color: #351B28;
  font-style: italic;
  padding: 0 10px;
  opacity: 0;
  transform: translateY(8px);
  transition: opacity 400ms ease, transform 400ms ease;
  min-height: 1.2em;
}
.moment__message.is-visible {
  opacity: 1;
  transform: translateY(0);
}
.moment__message .msg-accent {
  display: block;
  font-size: 0.82em;
  color: #7a5a64;
  margin-top: 6px;
  font-style: normal;
  font-family: 'DM Sans', sans-serif;
  letter-spacing: 0.01em;
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
