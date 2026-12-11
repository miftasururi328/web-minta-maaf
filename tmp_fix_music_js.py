path='D:/web khusus/script.js'
s=open(path,encoding='utf-8').read()
old = """        if (musicLabel) {
        musicLabel.textContent = 'Tambahkan file musik legal (music.mp3)';
        setTimeout(() => { musicLabel.innerHTML = 'Raim Laode <span class="music-status" id="musicStatus">· siap diputar</span>'; syncMusicUI(); }, 2600);
      }"""
new = """        if (musicLabel) {
          const st = q('#musicStatus');
          musicLabel.textContent = 'File musik tidak bisa diputar';
          setTimeout(() => {
            musicLabel.innerHTML = 'Instrumental <span class="music-status" id="musicStatus">· coba lagu lain</span>';
            syncMusicUI();
          }, 2600);
        }"""
if old in s:
    open(path,'w',encoding='utf-8').write(s.replace(old,new))
    print('ok')
else:
    print('NOT FOUND')
