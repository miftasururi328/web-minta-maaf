path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

old = """/* grain overlay */
.grain {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 800;
  opacity: 0.055;
  mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.75' numOctaves='4' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  background-size: 180px 180px;
}"""
new = """/* scroll progress */
.scroll-progress {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 3px;
  z-index: 950;
  background: rgba(53, 27, 40, 0.06);
}
.scroll-progress__bar {
  display: block;
  width: 100%;
  height: 100%;
  transform-origin: left center;
  transform: scaleX(0);
  background: linear-gradient(90deg, #C6A77B 0%, #e0cba8 45%, #C58F98 100%);
  box-shadow: 0 0 12px rgba(198, 167, 123, 0.55);
  transition: transform 120ms linear;
  will-change: transform;
}

/* grain overlay */
.grain {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 800;
  opacity: 0.055;
  mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.75' numOctaves='4' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
  background-size: 180px 180px;
}

/* ambient particles */
.ambient-particles {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 2;
  overflow: hidden;
}
.ambient-particle {
  position: absolute;
  border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, rgba(245, 227, 210, 0.95), rgba(198, 167, 123, 0.18) 70%, rgba(198,167,123,0) 100%);
  box-shadow: 0 0 12px rgba(198, 167, 123, 0.22);
  opacity: 0;
  animation: ambientFloat linear infinite;
}
@keyframes ambientFloat {
  0% { transform: translate3d(0, 20px, 0) scale(0.8); opacity: 0; }
  15% { opacity: 0.42; }
  75% { opacity: 0.18; }
  100% { transform: translate3d(var(--px, 20px), -120px, 0) scale(1.15); opacity: 0; }
}"""
assert old in css
open(path,'w',encoding='utf-8').write(css.replace(old, new))
print('ok')
