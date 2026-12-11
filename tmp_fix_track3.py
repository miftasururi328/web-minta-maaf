path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()
old = """    <div class="music-meta">
      <span class="music-title" id="musicTitle">Komang</span>
      <span class="music-label" id="musicLabel">Raim Laode <span class="music-status" id="musicStatus">· siap diputar</span></span>
    </div>"""
new = """    <div class="music-meta">
      <span class="music-title" id="musicTitle">Komang</span>
      <span class="music-label" id="musicLabel">Piano instrumental <span class="music-status" id="musicStatus">· siap diputar</span></span>
      <select class="music-track" id="musicTrack" aria-label="Pilih lagu">
        <option value="music.mp3" data-title="Komang" data-artist="Piano instrumental (ganti file legal)" selected>Komang (instrumental)</option>
        <option value="music-soft.ogg" data-title="Warm Afternoon" data-artist="Instrumental bebas pakai">Warm Afternoon (alternatif)</option>
      </select>
    </div>"""
if old not in html:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(html.replace(old,new))
    print('ok')
