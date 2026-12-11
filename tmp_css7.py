css = r'''
/* =========================
   CLOSING
========================= */
.section--closing {
  background-color: #2a121f;
  background-image:
    radial-gradient(ellipse 800px 420px at 50% 20%, rgba(198, 167, 123, 0.16), transparent 70%),
    radial-gradient(ellipse 600px 500px at 20% 80%, rgba(197, 143, 152, 0.12), transparent 70%),
    linear-gradient(180deg, #2a121f 0%, #351B28 40%, #25111c 100%);
  color: #F5EEE5;
  padding: 110px 0 100px;
  overflow: hidden;
}
.closing__ambient { position: absolute; inset: 0; pointer-events: none; }
.closing__glow { position: absolute; border-radius: 50%; }
.closing__glow--a {
  width: min(520px, 70vw); height: min(520px, 70vw);
  top: 5%; left: 50%; transform: translateX(-50%);
  background: radial-gradient(circle at 50% 40%, rgba(198,167,123,0.2), rgba(198,167,123,0.0) 72%);
}
.closing__glow--b {
  width: min(320px, 50vw); height: min(320px, 50vw);
  bottom: 10%; right: 10%;
  background: radial-gradient(circle at 50% 50%, rgba(197,143,152,0.14), rgba(197,143,152,0.0) 72%);
}
.closing__inner {
  position: relative;
  z-index: 1;
  text-align: center;
  max-width: 780px;
  margin: 0 auto;
}
.closing__name {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(2rem, 5vw, 3.4rem);
  font-style: italic;
  color: #d9b4bb;
  margin-bottom: 20px;
  line-height: 1.2;
}
.closing__title {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(1.5rem, 3.8vw, 2.8rem);
  line-height: 1.45;
  font-weight: 400;
  color: #f6efe7;
  margin: 0 0 28px;
  letter-spacing: -0.01em;
  text-wrap: balance;
}
.closing__line { display: block; margin-bottom: 14px; }
.closing__line--soft {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.2rem, 2.8vw, 1.85rem);
  line-height: 1.8;
  color: rgba(245, 238, 229, 0.82);
  font-weight: 400;
  max-width: 700px;
  margin-left: auto;
  margin-right: auto;
}
.closing__body {
  font-family: 'DM Sans', sans-serif;
  font-size: 15px;
  line-height: 1.9;
  color: rgba(245, 238, 229, 0.72);
  margin-bottom: 6px;
  letter-spacing: 0.01em;
}
.closing__vow {
  margin: 44px auto 36px;
  padding: 28px 20px;
  border-top: 1px solid rgba(198, 167, 123, 0.35);
  border-bottom: 1px solid rgba(198, 167, 123, 0.35);
  max-width: 760px;
}
.closing__vow-line {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(1.6rem, 4.8vw, 3.5rem);
  line-height: 1.2;
  letter-spacing: 0.01em;
  color: #f6efe7;
  margin: 0;
  text-transform: uppercase;
}
.closing__vow-line + .closing__vow-line { margin-top: 10px; }
.closing__vow-line--gold {
  color: #d8c39f;
  font-size: clamp(1.45rem, 4.2vw, 3.1rem);
}
.closing__sign {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 18px;
  margin: 28px auto 18px;
}
.closing__sign-rule {
  width: min(80px, 10vw);
  height: 1px;
  background: rgba(198, 167, 123, 0.55);
  flex-shrink: 0;
}
.closing__sign-text {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(1.5rem, 3.8vw, 2.4rem);
  font-style: italic;
  color: #f3c6cf;
  line-height: 1.3;
}
.closing__from {
  font-size: 11px;
  letter-spacing: 0.24em;
  text-transform: uppercase;
  color: rgba(245, 238, 229, 0.46);
  margin-top: 10px;
}

/* FOOTER */
.footer {
  background: #1e1018;
  color: rgba(245, 238, 229, 0.72);
  padding: 28px 0 34px;
  border-top: 1px solid rgba(198, 167, 123, 0.14);
}
.footer__inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}
.footer__mark {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 18px;
  color: #e8ddd0;
  letter-spacing: 0.01em;
}
.footer__note {
  font-size: 12px;
  letter-spacing: 0.08em;
  color: rgba(245, 238, 229, 0.5);
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
