path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

old = """.music-player {
  position: fixed;
  right: 18px;
  bottom: 18px;
  z-index: 700;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 8px 14px 8px 8px;
  background: rgba(251, 247, 242, 0.92);
  border: 1px solid rgba(53, 27, 40, 0.12);
  border-radius: 999px;
  box-shadow: 0 8px 28px rgba(48, 35, 41, 0.1);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  transition: transform 320ms cubic-bezier(0.2, 0.8, 0.2, 1), box-shadow 320ms cubic-bezier(0.2, 0.8, 0.2, 1);
}
.music-player:hover { transform: translateY(-2px); box-shadow: 0 12px 32px rgba(48,35,41,0.14); }
.music-toggle {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: #351B28;
  color: #F5EEE5;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: background-color 320ms cubic-bezier(0.2, 0.8, 0.2, 1), transform 160ms ease;
}
.music-toggle:hover { background: #4a2638; }
.music-toggle:active { transform: scale(0.96); }
.music-toggle:focus-visible,
.btn-open:focus-visible,
.moment__btn:focus-visible,
.gallery__item:focus-visible,
.lightbox__close:focus-visible,
.lightbox__nav:focus-visible,
.scroll-cue:focus-visible {
  outline: 2px solid #C6A77B;
  outline-offset: 3px;
}
.music-icon { display: inline-flex; align-items: center; justify-content: center; }
.music-icon--pause { display: none; }
.music-toggle.is-playing .music-icon--play { display: none; }
.music-toggle.is-playing .music-icon--pause { display: inline-flex; }
.music-label {
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #5e4f56;
  white-space: nowrap;
}"""
new = """.music-player {
  position: fixed;
  right: 18px;
  bottom: 18px;
  z-index: 700;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 14px 10px 10px;
  background: rgba(251, 247, 242, 0.94);
  border: 1px solid rgba(53, 27, 40, 0.12);
  border-radius: 16px;
  box-shadow: 0 10px 32px rgba(48, 35, 41, 0.12);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  transition: transform 320ms cubic-bezier(0.2, 0.8, 0.2, 1), box-shadow 320ms cubic-bezier(0.2, 0.8, 0.2, 1);
  max-width: min(360px, calc(100vw - 96px));
}
.music-player:hover { transform: translateY(-2px); box-shadow: 0 14px 36px rgba(48,35,41,0.16); }
.music-toggle {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: #351B28;
  color: #F5EEE5;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  position: relative;
  transition: background-color 320ms cubic-bezier(0.2, 0.8, 0.2, 1), transform 160ms ease;
}
.music-toggle:hover { background: #4a2638; }
.music-toggle:active { transform: scale(0.96); }
.music-toggle:focus-visible,
.btn-open:focus-visible,
.moment__btn:focus-visible,
.gallery__item:focus-visible,
.lightbox__close:focus-visible,
.lightbox__nav:focus-visible,
.scroll-cue:focus-visible,
.music-mute:focus-visible,
.back-top:focus-visible,
.music-seek:focus-visible,
.music-volume:focus-visible {
  outline: 2px solid #C6A77B;
  outline-offset: 3px;
}
.music-icon { display: inline-flex; align-items: center; justify-content: center; }
.music-icon--pause { display: none; }
.music-toggle.is-playing .music-icon--play { display: none; }
.music-toggle.is-playing .music-icon--pause { display: inline-flex; }
.music-meta { min-width: 0; display: flex; flex-direction: column; gap: 2px; }
.music-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 13px;
  font-weight: 500;
  color: #2f2328;
  line-height: 1.2;
  white-space: nowrap;
}
.music-label {
  font-size: 10px;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #7a6d73;
  white-space: nowrap;
}
.music-status { color: #9a7a84; letter-spacing: 0.04em; text-transform: none; font-style: italic; }
.music-controls { display: flex; flex-direction: column; gap: 6px; min-width: 150px; margin-left: 4px; }
.music-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.music-time { font-size: 10px; color: #7a6d73; letter-spacing: 0.02em; min-width: 64px; font-variant-numeric: tabular-nums; }
.music-vol { display: inline-flex; align-items: center; gap: 8px; }
.music-mute {
  width: 28px; height: 28px; display: inline-flex; align-items: center; justify-content: center;
  border-radius: 6px; color: #6b575f; border: 1px solid transparent; flex-shrink: 0;
}
.music-mute:hover { color: #351B28; background: rgba(53,27,40,0.05); }
.music-mute.is-muted .music-vol-waves { opacity: 0.25; }
.music-seek, .music-volume {
  -webkit-appearance: none; appearance: none; height: 4px; border-radius: 999px; background: rgba(53,27,40,0.14); outline: none; cursor: pointer;
}
.music-seek { width: 100%; }
.music-volume { width: 72px; }
.music-seek::-webkit-slider-thumb, .music-volume::-webkit-slider-thumb {
  -webkit-appearance: none; appearance: none; width: 12px; height: 12px; border-radius: 50%;
  background: #C6A77B; border: 2px solid #fbf7f2; box-shadow: 0 1px 4px rgba(0,0,0,0.2);
}
.music-seek::-moz-range-thumb, .music-volume::-moz-range-thumb {
  width: 12px; height: 12px; border-radius: 50%; background: #C6A77B; border: 2px solid #fbf7f2; box-shadow: 0 1px 4px rgba(0,0,0,0.2);
}"""
if old not in css:
    print('NOT FOUND')
    # debug
    idx = css.find('.music-player {')
    print(idx)
    raise SystemExit(1)
open(path,'w',encoding='utf-8').write(css.replace(old,new))
print('ok')
