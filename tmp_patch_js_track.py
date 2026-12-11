path='D:/web khusus/script.js'
s=open(path,encoding='utf-8').read()

old = """  // start music on "Buka Suratku" (user interaction)
  on(openBtn, 'click', () => {
    if (music && music.paused) { playMusicWithFade(); }
  });"""
new = """  // start music on "Buka Suratku" / Open Our Story (user interaction)
  on(openBtn, 'click', () => {
    if (music && music.paused) { playMusicWithFade(); }
  });

  // track selector (uses local legal files provided in project)
  const musicTrack = q('#musicTrack');
  function applyTrack(fromSelect){
    if (!music || !musicTrack) return;
    const opt = musicTrack.options[musicTrack.selectedIndex];
    const src = musicTrack.value;
    const title = opt ? opt.getAttribute('data-title') : 'Komang';
    const artist = opt ? opt.getAttribute('data-artist') : '';
    const wasPlaying = !music.paused;
    const t = q('#musicTitle');
    if (t) t.textContent = title || 'Musik';
    if (musicLabel) musicLabel.innerHTML = (artist || 'Instrumental') + ' <span class="music-status" id="musicStatus">· ' + (wasPlaying ? 'memuat...' : 'siap diputar') + '</span>';
    // keep single audio element
    music.pause();
    music.setAttribute('src', src);
    music.load();
    syncMusicUI();
    if (wasPlaying) { playMusicWithFade(); }
  }
  on(musicTrack, 'change', () => applyTrack(true));"""
if old not in s:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(s.replace(old,new))
    print('ok')
