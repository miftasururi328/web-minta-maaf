path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

old = """.music-label {
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #5e4f56;
  white-space: nowrap;
}"""
new = """.music-label {
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #5e4f56;
  white-space: nowrap;
}
.music-eq {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: flex-end;
  justify-content: center;
  gap: 2px;
  padding-bottom: 9px;
  opacity: 0;
  transition: opacity 250ms ease;
  pointer-events: none;
}
.music-eq span {
  width: 2px;
  height: 8px;
  border-radius: 2px;
  background: rgba(245, 238, 229, 0.9);
  transform-origin: bottom;
  animation: eqBar 900ms ease-in-out infinite;
  animation-play-state: paused;
}
.music-eq span:nth-child(2) { animation-delay: 160ms; height: 12px; }
.music-eq span:nth-child(3) { animation-delay: 320ms; height: 7px; }
.music-toggle.is-playing .music-eq { opacity: 1; }
.music-toggle.is-playing .music-eq span { animation-play-state: running; }
.music-toggle.is-playing .music-icon--pause { opacity: 0; }
@keyframes eqBar {
  0%, 100% { transform: scaleY(0.35); }
  50% { transform: scaleY(1); }
}

/* back to top */
.back-top {
  position: fixed;
  left: 18px;
  bottom: 18px;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 1px solid rgba(53, 27, 40, 0.16);
  background: rgba(251, 247, 242, 0.92);
  color: #351B28;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 10px 28px rgba(48, 35, 41, 0.1);
  z-index: 700;
  opacity: 0;
  transform: translateY(12px) scale(0.96);
  pointer-events: none;
  transition: opacity 280ms ease, transform 280ms ease, background-color 220ms ease, box-shadow 220ms ease;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}
.back-top:hover { background: #fffaf4; transform: translateY(-2px) scale(1); box-shadow: 0 14px 30px rgba(48,35,41,0.14); }
.back-top.is-visible { opacity: 1; transform: translateY(0) scale(1); pointer-events: auto; }
.back-top:focus-visible { outline: 2px solid #C6A77B; outline-offset: 3px; }"""
assert old in css
open(path,'w',encoding='utf-8').write(css.replace(old, new))
print('ok')
