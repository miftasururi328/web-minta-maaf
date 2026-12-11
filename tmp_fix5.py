path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()
old='  <link rel="stylesheet" href="styles.css">'
new='''  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ctext y='24' x='4' font-size='24' font-family='Georgia,serif' fill='%23C6A77B'%3EN%3C/text%3E%3C/svg%3E">
  <link rel="stylesheet" href="styles.css">'''
if old in html:
    open(path,'w',encoding='utf-8').write(html.replace(old,new))
    print('ok')
else:
    print('not found')
