path='D:/web khusus/script.js'
s=open(path,encoding='utf-8').read()
old = """      const s = document.createElement('span');
      s.textContent = '♡';"""
new = """      const s = document.createElement('span');
      s.textContent = '·';"""
if old in s:
    open(path,'w',encoding='utf-8').write(s.replace(old,new))
    print('ok')
else:
    print('not found')
