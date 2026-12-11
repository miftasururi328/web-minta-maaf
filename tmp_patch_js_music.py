path='D:/web khusus/script.js'
s=open(path,encoding='utf-8').read()

old = """  /* ---------- Music ---------- */
  const music = q('#bgMusic');
  const musicToggle = q('#musicToggle');
  const musicLabel = q('#musicLabel');
  async function toggleMusic() {
    if (!music) return;
    try {
      if (music.paused) {
        await music.play();
        if (musicToggle) { musicToggle.classList.add('is-playing'); musicToggle.setAttribute('aria-pressed', 'true'); musicToggle.setAttribute('aria-label', 'Jeda musik'); musicToggle.title = 'Jeda musik'; }
        if (musicLabel) musicLabel.textContent = 'Sedang diputar';
      } else {
        music.pause();
        if (musicToggle) { musicToggle.classList.remove('is-playing'); musicToggle.setAttribute('aria-pressed', 'false'); musicToggle.setAttribute('aria-label', 'Putar musik'); musicToggle.title = 'Putar musik'; }
        if (musicLabel) musicLabel.textContent = 'Musik';
      }
    } catch (err) {
      if (musicLabel) { musicLabel.textContent = 'Musik tidak tersedia'; setTimeout(() => { musicLabel.textContent = 'Musik'; }, 2000); }
    }
  }
  on(musicToggle, 'click', toggleMusic);
  if (music) {
    music.addEventListener('ended', () => {
      if (musicToggle) { musicToggle.classList.remove('is-playing'); musicToggle.setAttribute('aria-pressed', 'false'); }
      if (musicLabel) musicLabel.textContent = 'Musik';
    });
  }"""
new = r"""  /* ---------- Music (premium controller) ---------- */
  const music = q('#bgMusic');
  const musicToggle = q('#musicToggle');
  const musicLabel = q('#musicLabel');
  const musicStatus = q('#musicStatus');
  const musicSeek = q('#musicSeek');
  const musicTime = q('#musicTime');
  const musicVolume = q('#musicVolume');
  const musicMute = q('#musicMute');
  const MUSIC_VOL_KEY = 'nanda_music_volume';
  const MUSIC_MUTE_KEY = 'nanda_music_muted';
  let musicFadeTimer = null;
  let desiredVolume = 0.4;

  function clamp(n, a, b){ return Math.min(b, Math.max(a, n)); }
  function fmtTime(sec){
    if (!isFinite(sec) || sec < 0) return '0:00';
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return m + ':' + String(s).padStart(2,'0');
  }
  function setStatus(text){ if (musicStatus) musicStatus.textContent = text ? ('· ' + text) : ''; }
  function syncMusicUI(){
    if (!music) return;
    const playing = !music.paused;
    if (musicToggle) {
      musicToggle.classList.toggle('is-playing', playing);
      musicToggle.setAttribute('aria-pressed', playing ? 'true' : 'false');
      musicToggle.setAttribute('aria-label', playing ? 'Jeda musik' : 'Putar musik');
      musicToggle.title = playing ? 'Jeda musik' : 'Putar musik';
    }
    if (musicMute) {
      const muted = music.muted || music.volume === 0;
      musicMute.classList.toggle('is-muted', muted);
      musicMute.setAttribute('aria-pressed', muted ? 'true' : 'false');
      musicMute.setAttribute('aria-label', muted ? 'Nyalakan suara' : 'Bisukan musik');
      musicMute.title = muted ? 'Unmute' : 'Mute';
    }
    if (musicVolume) {
      const v = music.muted ? 0 : Math.round(music.volume * 100);
      if (document.activeElement !== musicVolume) musicVolume.value = String(v);
    }
    if (musicSeek) {
      const dur = music.duration || 0;
      const cur = music.currentTime || 0;
      const val = dur > 0 ? Math.round((cur / dur) * 1000) : 0;
      if (document.activeElement !== musicSeek) musicSeek.value = String(val);
    }
    if (musicTime) musicTime.textContent = fmtTime(music.currentTime || 0) + ' / ' + fmtTime(music.duration || 0);
    setStatus(playing ? 'sedang diputar' : (music.currentTime > 0 ? 'dijeda' : 'siap diputar'));
  }
  function stopMusicFade(){ if (musicFadeTimer) { clearInterval(musicFadeTimer); musicFadeTimer = null; } }
  function fadeVolume(target, ms, done){
    if (!music) return;
    stopMusicFade();
    target = clamp(target, 0, 1);
    if (reduceMotion.matches || ms <= 0) { music.volume = target; if (done) done(); syncMusicUI(); return; }
    const start = music.volume;
    const steps = Math.max(10, Math.round(ms / 50));
    let i = 0;
    musicFadeTimer = setInterval(() => {
      i++;
      const t = i / steps;
      music.volume = clamp(start + (target - start) * t, 0, 1);
      syncMusicUI();
      if (i >= steps) { stopMusicFade(); music.volume = target; if (done) done(); syncMusicUI(); }
    }, 50);
  }

  function loadMusicPrefs(){
    try {
      const v = sessionStorage.getItem(MUSIC_VOL_KEY);
      if (v !== null) desiredVolume = clamp(parseFloat(v), 0, 1);
      const m = sessionStorage.getItem(MUSIC_MUTE_KEY);
      if (music) {
        music.volume = desiredVolume;
        music.muted = (m === '1');
      }
      if (musicVolume) musicVolume.value = String(Math.round(desiredVolume * 100));
    } catch (e) { if (music) music.volume = desiredVolume; }
  }
  function saveMusicPrefs(){
    try {
      sessionStorage.setItem(MUSIC_VOL_KEY, String(desiredVolume));
      sessionStorage.setItem(MUSIC_MUTE_KEY, music && music.muted ? '1' : '0');
    } catch (e) {}
  }

  async function playMusicWithFade() {
    if (!music) return;
    try {
      stopMusicFade();
      const target = desiredVolume > 0 ? desiredVolume : 0.4;
      music.muted = false;
      music.volume = 0.001;
      await music.play();
      fadeVolume(target, 1200);
      syncMusicUI();
      saveMusicPrefs();
    } catch (err) {
      if (musicLabel) {
        musicLabel.textContent = 'Tambahkan file musik legal (music.mp3)';
        setTimeout(() => { musicLabel.innerHTML = 'Raim Laode <span class="music-status" id="musicStatus">· siap diputar</span>'; syncMusicUI(); }, 2600);
      }
    }
  }
  function pauseMusicWithFade() {
    if (!music || music.paused) return;
    const current = music.volume;
    fadeVolume(0, 450, () => {
      music.pause();
      music.volume = current;
      syncMusicUI();
    });
  }
  async function toggleMusic() {
    if (!music) return;
    if (music.paused) await playMusicWithFade(); else pauseMusicWithFade();
  }

  loadMusicPrefs();
  syncMusicUI();
  on(musicToggle, 'click', toggleMusic);

  on(musicSeek, 'input', () => {
    if (!music || !isFinite(music.duration) || music.duration <= 0) return;
    const ratio = clamp(parseInt(musicSeek.value, 10) / 1000, 0, 1);
    music.currentTime = ratio * music.duration;
    syncMusicUI();
  });
  on(musicVolume, 'input', () => {
    if (!music) return;
    desiredVolume = clamp(parseInt(musicVolume.value, 10) / 100, 0, 1);
    music.volume = desiredVolume;
    if (desiredVolume > 0) music.muted = false;
    saveMusicPrefs();
    syncMusicUI();
  });
  on(musicMute, 'click', () => {
    if (!music) return;
    music.muted = !music.muted;
    if (!music.muted && music.volume === 0) { music.volume = desiredVolume > 0 ? desiredVolume : 0.4; }
    saveMusicPrefs();
    syncMusicUI();
  });

  if (music) {
    music.addEventListener('loadedmetadata', syncMusicUI);
    music.addEventListener('timeupdate', syncMusicUI);
    music.addEventListener('play', syncMusicUI);
    music.addEventListener('pause', syncMusicUI);
    music.addEventListener('ended', () => { syncMusicUI(); });
    music.addEventListener('error', () => {
      // no illegal download; user can provide a legal local file
      if (musicLabel) musicLabel.textContent = 'File musik belum tersedia';
    });
  }

  // start music on "Buka Suratku" (user interaction)
  on(openBtn, 'click', () => {
    if (music && music.paused) { playMusicWithFade(); }
  });"""
if old not in s:
    print('NOT FOUND')
    # debug
    idx = s.find('/* ---------- Music')
    print(idx)
    raise SystemExit(1)
open(path,'w',encoding='utf-8').write(s.replace(old,new))
print('ok')
