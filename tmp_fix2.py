path='D:/web khusus/script.js'
s=open(path,encoding='utf-8').read()
old = """      requestAnimationFrame(() => {
        s.style.transform = 	ranslate(px, px) scale(1.1);
        s.style.opacity = '0';
      });"""
# Try to locate the mangled part by context
import re
# find the block
m = re.search(r"requestAnimationFrame\(\(\) => \{\s*s\.style\.transform = .*?;\s*s\.style\.opacity = '0';\s*\}\);", s, re.S)
if not m:
    print('NOT FOUND')
    # show around
    i = s.find('spawnHugBurst')
    print(s[i:i+600])
else:
    new = """      requestAnimationFrame(() => {
        s.style.transform = `translate(${dx}px, ${dy}px) scale(1.1)`;
        s.style.opacity = '0';
      });"""
    open(path,'w',encoding='utf-8').write(s[:m.start()] + new + s[m.end():])
    print('ok')
