path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

# append small responsive tweaks for music player
old = """@media (max-width: 680px) {
  .back-top { left: 12px; bottom: 12px; width: 44px; height: 44px; }
  .music-player { right: 12px; bottom: 12px; }
}"""
new = """@media (max-width: 900px) {
  .music-player { gap: 10px; padding: 10px 12px 10px 10px; max-width: min(320px, calc(100vw - 80px)); }
  .music-controls { min-width: 120px; }
  .music-volume { width: 58px; }
}
@media (max-width: 680px) {
  .back-top { left: 12px; bottom: 12px; width: 44px; height: 44px; }
  .music-player { right: 12px; bottom: 12px; max-width: calc(100vw - 76px); }
  .music-controls { min-width: 0; flex: 1; }
  .music-seek { width: 100%; }
}
@media (max-width: 520px) {
  .music-player { gap: 8px; padding: 8px 10px 8px 8px; border-radius: 14px; }
  .music-title { font-size: 12px; }
  .music-label { font-size: 9px; max-width: 140px; overflow: hidden; text-overflow: ellipsis; }
  .music-volume { width: 52px; }
  .music-time { min-width: 56px; font-size: 9px; }
}"""
if old not in css:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(css.replace(old,new))
    print('ok')
