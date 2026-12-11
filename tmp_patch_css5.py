path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

# make lightbox use visibility/opacity so transition works while keeping display logic compatible
old = """.lightbox {
  position: fixed;
  inset: 0;
  z-index: 900;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 18px;
}
.lightbox.is-open { display: flex; }"""
new = """.lightbox {
  position: fixed;
  inset: 0;
  z-index: 900;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 18px;
  opacity: 0;
  transition: opacity 360ms ease;
}
.lightbox.is-open { display: flex; opacity: 1; }"""
if old not in css:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(css.replace(old, new))
    print('ok')
