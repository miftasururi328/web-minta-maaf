path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()
old = """        <option value="music.mp3" data-title="Komang" data-artist="Raim Laode" selected>Komang — Raim Laode</option>
        <option value="sempurna.mp3" data-title="Sempurna" data-artist="Andra and The Backbone">Sempurna — Andra and The Backbone</option>"""
new = """        <option value="music.mp3" data-title="Komang" data-artist="Piano instrumental (ganti file legal)" selected>Komang (instrumental) — siap putar</option>
        <option value="music-soft.ogg" data-title="Warm Afternoon" data-artist="Instrumental bebas pakai">Warm Afternoon — alternatif</option>"""
if old not in html:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(html.replace(old,new))
    print('ok')
