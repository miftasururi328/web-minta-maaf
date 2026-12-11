path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

# make existing hero reveal a bit more cinematic (slower, blur)
old = """/* hero stagger */
[data-reveal] {
  opacity: 0;
  transform: translateY(18px);
  transition: opacity 900ms cubic-bezier(0.22, 1, 0.36, 1), transform 900ms cubic-bezier(0.22, 1, 0.36, 1);
}
body.is-loaded [data-reveal] { opacity: 1; transform: translateY(0); }
body.is-loaded .hero__eyebrow[data-reveal] { transition-delay: 150ms; }
body.is-loaded .envelope-scene[data-reveal] { transition-delay: 350ms; transform: translateY(0); }
body.is-loaded .hero__kicker[data-reveal] { transition-delay: 650ms; }
body.is-loaded .hero__title[data-reveal] { transition-delay: 800ms; }
body.is-loaded .hero__sub[data-reveal] { transition-delay: 1000ms; }
body.is-loaded .hero__actions[data-reveal] { transition-delay: 1200ms; }"""
new = """/* hero stagger */
[data-reveal] {
  opacity: 0;
  transform: translateY(22px);
  filter: blur(4px);
  transition: opacity 1100ms cubic-bezier(0.22, 1, 0.36, 1), transform 1100ms cubic-bezier(0.22, 1, 0.36, 1), filter 1000ms ease;
}
body.is-loaded [data-reveal] { opacity: 1; transform: translateY(0); filter: blur(0); }
body.is-loaded .hero__eyebrow[data-reveal] { transition-delay: 250ms; }
body.is-loaded .envelope-scene[data-reveal] { transition-delay: 550ms; transform: translateY(0); }
body.is-loaded .hero__kicker[data-reveal] { transition-delay: 950ms; }
body.is-loaded .hero__title[data-reveal] { transition-delay: 1150ms; }
body.is-loaded .hero__sub[data-reveal] { transition-delay: 1450ms; }
body.is-loaded .hero__actions[data-reveal] { transition-delay: 1750ms; }"""
if old not in css:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(css.replace(old, new))
    print('ok')
