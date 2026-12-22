import hashlib,json,os,shutil
S='/home/claude/';O=S+'pwa/'
s=open(S+'index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:70]; s=s.replace(a,b)
rep('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','three.min.js')
rep('<meta name="claude:search"','<meta name="description"')
rep('maximum-scale=1,user-scalable=no">','maximum-scale=1,user-scalable=no,viewport-fit=cover">')
rep('<title>Choo Choo Hex</title>','''<title>Choo Choo Hex</title>
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-title" content="Choo Choo"><meta name="theme-color" content="#8a7a68">
<script>if('serviceWorker'in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(r=>{
  const up=()=>r.update().catch(()=>{});up();setInterval(up,18e5);document.addEventListener('visibilitychange',()=>{if(!document.hidden)up()})}).catch(()=>{}))</script>''')
rep('</body>',open(S+'pwa_src/install.html').read()+'</body>')
os.makedirs(O+'sounds',exist_ok=True)
open(O+'index.html','w').write(s)
shutil.copy('/tmp/three128/package/build/three.min.js',O)
for n in ['chuff1.mp3','chuff2.mp3','chuff3.mp3','horn_diesel.mp3','roll.wav','whistle_bigboy.mp3','whistle_steam.mp3']:shutil.copy(S+'sounds/'+n,O+'sounds/')
json.dump({"name":"Choo Choo Hex","short_name":"Choo Choo","description":"A toddler train game","id":"./","start_url":"./","scope":"./","display":"fullscreen","background_color":"#8fd56c","theme_color":"#8a7a68",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(O+'manifest.webmanifest','w'),indent=1)
open(O+'.nojekyll','w').close()
open(O+'README.md','w').write('# Choo Choo Hex\n\nA toddler train game that runs in the browser and installs to a phone\'s home screen.\n\nUses [three.js](https://github.com/mrdoob/three.js) r128 (MIT). Train sounds are public-domain recordings from Radio Aporee.\n')
F=sorted(os.path.relpath(os.path.join(d,f),O) for d,_,fs in os.walk(O) if '.git' not in d.split('/') for f in fs if f not in('sw.js','README.md','.nojekyll'))
h=hashlib.sha256()
for f in F:h.update(f.encode()+open(O+f,'rb').read())
t=open(S+'pwa_src/sw.js').read()
v=h.hexdigest()[:10];h.update(t.encode());v=h.hexdigest()[:10]
open(O+'sw.js','w').write(t.replace('__VERSION__',v).replace('__FILES__',json.dumps(['./']+[f for f in F if f!='index.html'])))
print('version',v,F)
