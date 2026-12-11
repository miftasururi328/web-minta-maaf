path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()
html = html.replace('<img class="lightbox__img" id="lightboxImg" src="" alt="" width="3120" height="4160">',
'''<img class="lightbox__img" id="lightboxImg" src="data:image/gif;base64,R0lGODlhAQABAAD/ACwAAAAAAQABAAACADs=" alt="" width="3120" height="4160">''')
open(path,'w',encoding='utf-8').write(html)
print('ok')
