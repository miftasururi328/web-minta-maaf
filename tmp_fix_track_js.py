path='D:/web khusus/script.js'
s=open(path,encoding='utf-8').read()

old = """  // start music on "Buka Suratku" / Open Our Story (user interaction)
  on(openBtn, 'click', () => {
    if (music && music.paused) { playMusicWithFade(); }
  });"""
new = """  // start music on "Buka Suratku" / Open Our Story (user interaction)
  on(openBtn, 'click', () => {
    if (music && music.paused) { playMusicWithFade(); }
  });

  // track selector (local files only)
  const musicTrack = q('#musicTrack');
  function applyTrack(){
    if (!music || !musicTrack) return;
    const opt = musicTrack.options[musicTrack.selectedIndex];
    const src = musicTrack.value;
    const title = opt ? (opt.getAttribute('data-title') || 'Musik') : 'Musik';
    const artist = opt ? (opt.getAttribute('data-artist') || 'Instrumental') : 'Instrumental';
    const wasPlaying = !music.paused;
    const titleEl = q('#musicTitle');
    if (titleEl) titleEl.textContent = title;
    if (musicLabel) musicLabel.innerHTML = artist + ' <span class="music-status" id="musicStatus">· ' + (wasPlaying ? 'memuat...' : 'siap diputar') + '</span>';
    music.pause();
    music.src = src;
    music.load();
    syncMusicUI();
    if (wasPlaying) { playMusicWithFade(); }
  }
  on(musicTrack, 'change', applyTrack);"""
if old not in s:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(s.replace(old,new))
    print('ok')
