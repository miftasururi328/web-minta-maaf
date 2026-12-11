path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()
old = """      <select class="music-track" id="musicTrack" aria-label="Pilih lagu">
        <option value="music.mp3" data-title="Piano Romantis" data-artist="Instrumental" selected>Piano Romantis</option>
        <option value="music-soft.ogg" data-title="Warm Afternoon" data-artist="Instrumental">Warm Afternoon</option>
      </select>"""
new = """      <select class="music-track" id="musicTrack" aria-label="Pilih lagu">
        <option value="music.mp3" data-title="Piano Romantis" data-artist="Instrumental" selected>Piano Romantis (bisa diputar)</option>
        <option value="music-soft.ogg" data-title="Warm Afternoon" data-artist="Instrumental">Warm Afternoon (bisa diputar)</option>
        <option value="komang.mp3" data-title="Komang" data-artist="Raim Laode (file legal Anda)">Komang — Raim Laode (jika file ada)</option>
        <option value="sempurna.mp3" data-title="Sempurna" data-artist="Andra and The Backbone (file legal Anda)">Sempurna — Andra (jika file ada)</option>
      </select>"""
if old not in html:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(html.replace(old,new))
    print('ok')
