path='D:/web khusus/styles.css'
css=open(path,encoding='utf-8').read()

old = """.hero__glow {
  position: absolute;
  border-radius: 50%;
  filter: blur(2px);
}
.hero__glow--a {
  width: min(520px, 60vw); height: min(520px, 60vw); top: -8%; right: 8%;
  background: radial-gradient(circle at 30% 30%, rgba(198,167,123,0.28), rgba(198,167,123,0.0) 70%);
}
.hero__glow--b {
  width: min(420px, 50vw); height: min(420px, 50vw); bottom: 10%; left: 5%;
  background: radial-gradient(circle at 40% 40%, rgba(197,143,152,0.2), rgba(197,143,152,0.0) 72%);
}"""
new = """.hero__glow {
  position: absolute;
  border-radius: 50%;
  filter: blur(2px);
  will-change: transform;
}
.hero__glow--a {
  width: min(520px, 60vw); height: min(520px, 60vw); top: -8%; right: 8%;
  background: radial-gradient(circle at 30% 30%, rgba(198,167,123,0.32), rgba(198,167,123,0.0) 70%);
  animation: glowDrift 14s ease-in-out infinite alternate;
}
.hero__glow--b {
  width: min(420px, 50vw); height: min(420px, 50vw); bottom: 10%; left: 5%;
  background: radial-gradient(circle at 40% 40%, rgba(197,143,152,0.24), rgba(197,143,152,0.0) 72%);
  animation: glowDrift 16s ease-in-out infinite alternate-reverse;
}
@keyframes glowDrift {
  0% { transform: translate3d(0,0,0) scale(1); }
  100% { transform: translate3d(22px, -18px, 0) scale(1.06); }
}"""
assert old in css
open(path,'w',encoding='utf-8').write(css.replace(old, new))
print('ok')
