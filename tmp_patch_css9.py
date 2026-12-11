path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

# append style for nav, explore, track select, hero heart, closing soft body
extra = r"""

/* prompt add-ons */
.hero-nav {
  position: absolute;
  top: 0; left: 0; right: 0;
  z-index: 5;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding: 22px clamp(20px, 4vw, 56px);
}
.hero-nav__brand {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 20px;
  color: #f3e8da;
  text-decoration: none;
  letter-spacing: 0.01em;
}
.hero-nav__links { display: flex; align-items: center; gap: 22px; flex-wrap: wrap; }
.hero-nav__link {
  font-size: 11px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: rgba(245,238,229,0.72);
  text-decoration: none;
  position: relative;
  padding-bottom: 4px;
  transition: color 220ms ease;
}
.hero-nav__link::after {
  content:''; position:absolute; left:0; bottom:0; width:100%; height:1px; background:#C6A77B;
  transform: scaleX(0); transform-origin:left; transition: transform 260ms ease;
}
.hero-nav__link:hover { color: #f5eee5; }
.hero-nav__link:hover::after { transform: scaleX(1); }
.hero__heart { color: #F1A6A6; font-size: 0.72em; vertical-align: 0.1em; margin-left: 0.05em; }
.hero__explore {
  margin-top: 6px;
  font-size: 11px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: rgba(245,238,229,0.72);
  text-decoration: none;
  border-bottom: 1px solid rgba(198,167,123,0.35);
  padding-bottom: 4px;
  transition: color 220ms ease, border-color 220ms ease;
}
.hero__explore:hover { color: #f5eee5; border-color: rgba(198,167,123,0.8); }
.music-track {
  margin-top: 6px;
  max-width: 180px;
  font-size: 10px;
  color: #6b575f;
  background: transparent;
  border: 1px solid rgba(53,27,40,0.12);
  border-radius: 8px;
  padding: 4px 6px;
  font-family: 'DM Sans', sans-serif;
}
.closing__body--soft { max-width: 700px; margin: 0 auto 10px; }
@media (max-width: 760px) {
  .hero-nav { flex-direction: column; align-items: flex-start; gap: 12px; padding: 18px 20px; }
  .hero-nav__links { gap: 14px 18px; }
}
@media (max-width: 520px) {
  .music-track { max-width: 140px; font-size: 9px; }
  .hero-nav__links { gap: 10px 14px; }
  .hero-nav__link { font-size: 10px; letter-spacing: 0.14em; }
}
"""
open(path,'a',encoding='utf-8').write(extra)
print('ok')
