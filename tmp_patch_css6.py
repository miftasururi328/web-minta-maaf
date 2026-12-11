path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

old = """.moment__response {
  min-height: 0;
  margin-top: 22px;
}"""
new = """.moment__response {
  min-height: 0;
  margin-top: 22px;
}

/* progressive letter paragraphs */
.letter-para {
  opacity: 0;
  transform: translateY(10px);
  transition: opacity 700ms ease, transform 700ms ease, background-size 900ms ease, color 500ms ease;
}
.letter-para.is-shown {
  opacity: 1;
  transform: translateY(0);
}
/* keep lead/em visible feel but still soft */
.letter-copy__lead.letter-para,
.letter-copy__em.letter-para { transition-duration: 800ms; }"""
if old not in css:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(css.replace(old,new))
    print('ok')
