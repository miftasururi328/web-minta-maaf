js = r"""
  // ---------- Interactive responses ----------
  const btnRead = document.getElementById('btnRead');
  const btnHug = document.getElementById('btnHug');
  const msgBox = document.getElementById('momentMessage');

  function showMessage(html) {
    if (!msgBox) return;
    msgBox.classList.remove('is-visible');
    // small reflow to restart transition
    void msgBox.offsetWidth;
    msgBox.innerHTML = html;
    requestAnimationFrame(() => msgBox.classList.add('is-visible'));
  }

  if (btnRead) {
    btnRead.addEventListener('click', () => {
      showMessage('Terima kasih sudah membaca sampai akhir. <span class="msg-accent">It means a lot to me.</span>');
      btnRead.setAttribute('aria-pressed', 'true');
    });
  }
  if (btnHug) {
    btnHug.addEventListener('click', () => {
      showMessage('Peluk jauh untuk kamu. <span class="msg-accent">Semoga kamu selalu punya alasan untuk tersenyum.</span>');
      btnHug.setAttribute('aria-pressed', 'true');
      // tiny heart burst (subtle)
      if (!reduceMotion.matches) spawnHugBurst();
    });
  }

  function spawnHugBurst() {
    const container = document.querySelector('.moment');
    if (!container) return;
    const rect = container.getBoundingClientRect();
    for (let i = 0; i < 6; i++) {
      const s = document.createElement('span');
      s.textContent = '♡';
      s.style.position = 'fixed';
      s.style.left = (rect.left + rect.width / 2 + (Math.random() * 80 - 40)) + 'px';
      s.style.top = (rect.top + rect.height * 0.55) + 'px';
      s.style.color = '#C58F98';
      s.style.fontSize = (14 + Math.random() * 10) + 'px';
      s.style.pointerEvents = 'none';
      s.style.zIndex = '650';
      s.style.opacity = '0.9';
      s.style.transition = 'transform 1200ms ease, opacity 1200ms ease';
      document.body.appendChild(s);
      const dx = (Math.random() * 60 - 30);
      const dy = -(40 + Math.random() * 60);
      requestAnimationFrame(() => {
        s.style.transform = 	ranslate(px, px) scale(1.1);
        s.style.opacity = '0';
      });
      setTimeout(() => s.remove(), 1300);
    }
  }

  // ---------- Music ----------
  const music = document.getElementById('bgMusic');
  const musicToggle = document.getElementById('musicToggle');
  const musicLabel = document.getElementById('musicLabel');
  let musicReady = false;

  async function toggleMusic() {
    if (!music) return;
    try {
      if (music.paused) {
        await music.play();
        musicToggle.classList.add('is-playing');
        musicToggle.setAttribute('aria-pressed', 'true');
        musicToggle.setAttribute('aria-label', 'Jeda musik');
        musicToggle.title = 'Jeda musik';
        musicLabel.textContent = 'Sedang diputar';
      } else {
        music.pause();
        musicToggle.classList.remove('is-playing');
        musicToggle.setAttribute('aria-pressed', 'false');
        musicToggle.setAttribute('aria-label', 'Putar musik');
        musicToggle.title = 'Putar musik';
        musicLabel.textContent = 'Musik';
      }
    } catch (err) {
      // if play fails (no source / blocked), give gentle feedback
      musicLabel.textContent = 'Musik tidak tersedia';
      setTimeout(() => { musicLabel.textContent = 'Musik'; }, 2000);
    }
  }

  if (musicToggle) {
    musicToggle.addEventListener('click', toggleMusic);
  }
  if (music) {
    music.addEventListener('ended', () => {
      musicToggle.classList.remove('is-playing');
      musicToggle.setAttribute('aria-pressed', 'false');
      musicLabel.textContent = 'Musik';
    });
    music.addEventListener('error', () => {
      // keep silent, button will show unavailable on click
    });
  }

})();
"""
with open('script.js', 'a', encoding='utf-8') as f: f.write(js)
print('ok')
