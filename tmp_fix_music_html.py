path='D:/web khusus/index.html'
html=open(path,encoding='utf-8').read()
old = """  <!-- music player -->
  <div class="music-player" id="musicPlayer" aria-label="Pemutar musik">
    <button class="music-toggle" id="musicToggle" aria-label="Putar musik" aria-pressed="false" title="Putar musik">
      <span class="music-icon music-icon--play" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M8 5.5v13l11-6.5L8 5.5z"/></svg>
      </span>
      <span class="music-icon music-icon--pause" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M7 5h3v14H7V5zm7 0h3v14h-3V5z"/></svg>
      </span>
      <span class="music-eq" aria-hidden="true"><span></span><span></span><span></span></span>
    </button>
    <div class="music-meta">
      <span class="music-title" id="musicTitle">Our song</span>
      <span class="music-label" id="musicLabel">Instrumental <span class="music-status" id="musicStatus">� audio belum ditambahkan</span></span>
    </div>
    <div class="music-controls">
      <input class="music-seek" id="musicSeek" type="range" min="0" max="1000" value="0" aria-label="Posisi lagu">
      <div class="music-row">
        <span class="music-time" id="musicTime">0:00 / 0:00</span>
        <div class="music-vol">
          <button class="music-mute" id="musicMute" type="button" aria-label="Bisukan musik" aria-pressed="false" title="Mute">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 9v6h3l4 4V5L7 9H4z"/><path class="music-vol-waves" d="M15 9a4 4 0 010 6M18 7a7 7 0 010 10"/></svg>
          </button>
          <input class="music-volume" id="musicVolume" type="range" min="0" max="100" value="40" aria-label="Volume">
        </div>
      </div>
    </div>
    <audio id="bgMusic" preload="none" loop></audio>
  </div>"""
new = """  <!-- music player -->
  <div class="music-player" id="musicPlayer" aria-label="Pemutar musik">
    <button class="music-toggle" id="musicToggle" aria-label="Putar musik" aria-pressed="false" title="Putar musik">
      <span class="music-icon music-icon--play" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M8 5.5v13l11-6.5L8 5.5z"/></svg>
      </span>
      <span class="music-icon music-icon--pause" aria-hidden="true">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M7 5h3v14H7V5zm7 0h3v14h-3V5z"/></svg>
      </span>
      <span class="music-eq" aria-hidden="true"><span></span><span></span><span></span></span>
    </button>
    <div class="music-meta">
      <span class="music-title" id="musicTitle">Piano Romantis</span>
      <span class="music-label" id="musicLabel">Instrumental <span class="music-status" id="musicStatus">· siap diputar</span></span>
      <select class="music-track" id="musicTrack" aria-label="Pilih lagu">
        <option value="music.mp3" data-title="Piano Romantis" data-artist="Instrumental" selected>Piano Romantis</option>
        <option value="music-soft.ogg" data-title="Warm Afternoon" data-artist="Instrumental">Warm Afternoon</option>
      </select>
    </div>
    <div class="music-controls">
      <input class="music-seek" id="musicSeek" type="range" min="0" max="1000" value="0" aria-label="Posisi lagu">
      <div class="music-row">
        <span class="music-time" id="musicTime">0:00 / 0:00</span>
        <div class="music-vol">
          <button class="music-mute" id="musicMute" type="button" aria-label="Bisukan musik" aria-pressed="false" title="Mute">
            <svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 9v6h3l4 4V5L7 9H4z"/><path class="music-vol-waves" d="M15 9a4 4 0 010 6M18 7a7 7 0 010 10"/></svg>
          </button>
          <input class="music-volume" id="musicVolume" type="range" min="0" max="100" value="40" aria-label="Volume">
        </div>
      </div>
    </div>
    <audio id="bgMusic" preload="metadata" loop>
      <source src="music.mp3" type="audio/mpeg">
    </audio>
  </div>"""
if old not in html:
    print('NOT FOUND')
    raise SystemExit(1)
open(path,'w',encoding='utf-8').write(html.replace(old,new))
print('ok')
