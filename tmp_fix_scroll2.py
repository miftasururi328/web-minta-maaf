path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()
old = """html {
  scroll-behavior: smooth;
  font-size: 16px;
  -webkit-text-size-adjust: 100%;
  text-size-adjust: 100%;
  overflow-x: hidden;
}"""
new = """html {
  scroll-behavior: smooth;
  font-size: 16px;
  -webkit-text-size-adjust: 100%;
  text-size-adjust: 100%;
}"""
if old in css:
    open(path,'w',encoding='utf-8').write(css.replace(old,new))
    print('ok')
else:
    print('not found')
