import base64, json, re
ml=open('/home/claude/npmx/node_modules/maplibre-gl/dist/maplibre-gl.js').read()
old='!this.url||this._charUsesLocalIdeographFontFamily(i)'
assert ml.count(old)==1; ml=ml.replace(old,'!0')
css=open('/home/claude/npmx/node_modules/maplibre-gl/dist/maplibre-gl.css').read()
data=open('/home/claude/work/data6.json').read()
icon='data:image/png;base64,'+base64.b64encode(open('icon.png','rb').read()).decode()
logo='<img alt="Khaya Ndlovu" src="data:image/png;base64,'+base64.b64encode(open('logo_wide.png','rb').read()).decode()+'">'
t=open('template.html').read()
t=t.replace('<link rel="manifest" href="__MANIFEST__">','<link rel="manifest" href="/manifest.webmanifest">')
import os
supa=json.load(open('supa.json')) if os.path.exists('supa.json') else {'url':'','key':''}
sp=json.load(open('spotify.json'))['id'] if os.path.exists('spotify.json') else ''
t=t.replace('__SPOTIFY__',json.dumps(sp))
import re as _re
build=int(_re.search(r"kn-v(\d+)",open('sw.js').read()).group(1))
t=t.replace('__BUILD__',str(build))
t=t.replace('__APPICON__',icon)
t=t.replace('__JSQR__',open('/home/claude/work/jsqr.min.js').read().replace('</script','<\\/script'))
t=t.replace('__PFPIMG__',open('/home/claude/work/pfp.json').read())
t=t.replace('<script>__MLJS__</script>','<script>__MLJS__</script>\n<script>'+open('qrlib.js').read().replace('</script','<\\/script')+'</script>\n<script>'+open('/home/claude/npmx/node_modules/maplibre-contour/dist/index.min.js').read().replace('</script','<\\/script')+'</script>')
t=t.replace('__SUPA__',json.dumps(supa)).replace('__MAPVER__','11')
for k,v in [('__ICON__',icon),('__LOGO__',logo),('__MLCSS__',css),('__DATA__',data)]: t=t.replace(k,v)
t=t.replace('__MLJS__',ml.replace('</script','<\\/script'))
open('out/index.html','w').write(t)
open('out/sw.js','w').write(open('sw.js').read())
print(len(t)//1024,'KB')
