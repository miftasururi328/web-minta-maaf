path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()
old = """  /* palette */
  --burgundy: #351B28;
  --burgundy-deep: #25111c;
  --burgundy-soft: #4a2638;
  --rose: #C58F98;
  --rose-pale: #d9b4bb;
  --cream: #F5EEE5;
  --cream-warm: #efe5d8;
  --paper: #fbf7f2;
  --gold: #C6A77B;
  --gold-soft: #d8c39f;
  --chocolate: #302329;
  --ink: #2a1f24;
  --ink-muted: #5e4f56;
  --ink-faint: #7a6d73;
  --line: rgba(53, 27, 40, 0.14);
  --line-light: rgba(245, 238, 229, 0.18);"""
new = """  /* palette (romantic editorial) */
  --burgundy: #24172F;
  --burgundy-deep: #1a1022;
  --burgundy-soft: #3a2548;
  --rose: #F1A6A6;
  --rose-pale: #f3c8cf;
  --cream: #F0ECF7;
  --cream-warm: #e8e1f1;
  --paper: #fbf9fd;
  --gold: #B78BAE;
  --gold-soft: #d3b4cd;
  --chocolate: #30243A;
  --ink: #30243A;
  --ink-muted: #5f526a;
  --ink-faint: #7a6d85;
  --line: rgba(48, 36, 58, 0.14);
  --line-light: rgba(240, 236, 247, 0.18);"""
if old not in css:
    print('NOT FOUND')
else:
    open(path,'w',encoding='utf-8').write(css.replace(old,new))
    print('ok')
