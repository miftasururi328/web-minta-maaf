css = r'''
/* =========================
   ENVELOPE
========================= */
.envelope-scene {
  width: min(340px, 78vw);
  height: min(230px, 54vw);
  margin: 10px auto 0;
  position: relative;
  perspective: 1200px;
}
.envelope {
  position: relative;
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
}
.envelope__back {
  position: absolute; inset: 0;
  background: linear-gradient(180deg, #caaab0 0%, #be969f 100%);
  border-radius: 4px;
  box-shadow: 0 18px 50px rgba(0,0,0,0.28);
}
.envelope__front {
  position: absolute; inset: 0;
  border-radius: 4px;
  overflow: hidden;
  z-index: 3;
}
.envelope__front::before,
.envelope__front::after {
  content: '';
  position: absolute;
  bottom: 0;
  width: 0; height: 0;
  border-style: solid;
}
.envelope__front::before {
  left: 0;
  border-width: min(115px, 27vw) 0 0 min(170px, 39vw);
  border-color: transparent transparent transparent #d8c1c6;
}
.envelope__front::after {
  right: 0;
  border-width: min(115px, 27vw) min(170px, 39vw) 0 0;
  border-color: transparent #d2b8be transparent transparent;
}
.envelope__front {
  background:
    linear-gradient(to top right, #cfb2b8 49.8%, transparent 50.2%) left/50.2% 100% no-repeat,
    linear-gradient(to top left, #cfb2b8 49.8%, transparent 50.2%) right/50.2% 100% no-repeat,
    linear-gradient(to top, #c8a9b0 0%, #c8a9b0 100%) bottom/100% 45% no-repeat;
}
.envelope__front::before,
.envelope__front::after { display: none; }

.envelope__letter {
  position: absolute;
  left: 7%;
  right: 7%;
  bottom: 10%;
  height: 82%;
  background: linear-gradient(180deg, #fbf7f2 0%, #f0e6d9 100%);
  border-radius: 3px;
  z-index: 2;
  box-shadow: 0 2px 10px rgba(0,0,0,0.08);
  transform: translateY(0);
  transition: transform 900ms cubic-bezier(0.22, 1, 0.36, 1);
  display: flex;
  align-items: flex-start;
  justify-content: center;
  padding-top: 18%;
}
.envelope__letter-inner { text-align: center; }
.envelope__script {
  display: block;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: clamp(14px, 3.2vw, 18px);
  font-style: italic;
  color: #7a5a64;
  letter-spacing: 0.02em;
}
.envelope__name {
  display: block;
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(28px, 6vw, 42px);
  color: #351B28;
  line-height: 1.1;
  margin-top: 4px;
}

.envelope__flap {
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 58%;
  background: linear-gradient(180deg, #c49ea6 0%, #b78f98 100%);
  clip-path: polygon(0 0, 100% 0, 50% 100%);
  transform-origin: top center;
  transform: rotateX(0deg);
  transition: transform 900ms cubic-bezier(0.22, 1, 0.36, 1);
  z-index: 5;
  backface-visibility: visible;
}
.envelope__seal {
  position: absolute;
  left: 50%;
  top: 48%;
  width: 44px;
  height: 44px;
  margin-left: -22px;
  margin-top: -10px;
  background: radial-gradient(circle at 35% 35%, #d9c28f, #b8925e 70%);
  border-radius: 50%;
  z-index: 6;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 3px 10px rgba(0,0,0,0.25), inset 0 1px 2px rgba(255,255,255,0.5);
  transition: opacity 500ms ease, transform 700ms cubic-bezier(0.22,1,0.36,1);
}
.envelope__seal span {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 18px;
  color: #5a3d1e;
  font-weight: 500;
}
.envelope__seal::before {
  content: '';
  position: absolute;
  inset: 4px;
  border: 1px solid rgba(90, 61, 30, 0.35);
  border-radius: 50%;
}

/* open state */
.envelope.is-open .envelope__flap {
  transform: rotateX(180deg);
  z-index: 1;
}
.envelope.is-open .envelope__seal {
  opacity: 0;
  transform: translateY(-10px) scale(0.8);
  pointer-events: none;
}
.envelope.is-open .envelope__letter {
  transform: translateY(-38%);
}

/* button */
.btn-open {
  display: inline-flex;
  align-items: center;
  gap: 14px;
  padding: 16px 30px;
  min-height: 52px;
  background: transparent;
  color: #f5eee5;
  border: 1px solid rgba(198, 167, 123, 0.7);
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  position: relative;
  transition: background-color 280ms ease, color 280ms ease, transform 220ms ease, border-color 280ms ease;
}
.btn-open:hover {
  background: rgba(198, 167, 123, 0.14);
  border-color: #d8c39f;
  transform: translateY(-2px);
}
.btn-open:active { transform: translateY(0); }
.btn-open__icon {
  display: inline-flex;
  align-items: center;
  transition: transform 280ms ease;
}
.btn-open:hover .btn-open__icon { transform: translateX(5px); }

/* scroll cue */
.scroll-cue {
  position: absolute;
  left: 50%;
  bottom: 22px;
  transform: translateX(-50%);
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  color: rgba(245, 238, 229, 0.55);
  text-decoration: none;
  font-size: 10px;
  letter-spacing: 0.28em;
  text-transform: uppercase;
  z-index: 3;
  transition: color 280ms ease;
}
.scroll-cue:hover { color: rgba(245, 238, 229, 0.9); }
.scroll-cue__line {
  width: 1px;
  height: 36px;
  background: linear-gradient(to bottom, rgba(198,167,123,0.8), rgba(198,167,123,0));
  animation: scrollDrop 1.8s ease-in-out infinite;
}
@keyframes scrollDrop {
  0% { transform: scaleY(0); transform-origin: top; opacity: 0; }
  30% { opacity: 1; }
  70% { transform: scaleY(1); transform-origin: top; opacity: 1; }
  100% { transform: scaleY(1); transform-origin: top; opacity: 0; }
}
'''
with open('styles.css', 'a', encoding='utf-8') as f: f.write(css)
print('ok')
