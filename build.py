from pathlib import Path
import base64,json
p=Path
files={str(f):base64.b64encode(f.read_bytes()).decode() for f in p('assets').iterdir() if f.suffix in ('.mp4','.webp')}
js="""
const packed=REPLACE,urls={};
function media(key){
 if(!urls[key]){
 const bytes=Uint8Array.fromBase64?Uint8Array.fromBase64(packed[key]):Uint8Array.from(atob(packed[key]),c=>c.charCodeAt(0));
 urls[key]=URL.createObjectURL(new Blob([bytes],{type:key.endsWith('.mp4')?'video/mp4':'image/webp'}));
 delete packed[key];
 }
 return urls[key];
}
""".replace('REPLACE',json.dumps(files))
html=p('index.html').read_text().replace('const C=',js+'const C=').replace('=>u.replace(','=>media(u.replace(').replace("+'.webp');","+'.webp'));").replace('url:s.u,','url:media(s.u),')
html=html.replace("importScripts('https://unpkg.com/mp4box@0.5.2/dist/mp4box.all.min.js');","").replace('new Blob([WORK]', 'new Blob(['+json.dumps(p('mp4box.js').read_text()+'\n').replace('</','<\\/')+',WORK]')
html=html.replace('<head>','<head>\n<!--\n'+p('LICENSE').read_text()+'\n'+p('LICENSE-mp4box').read_text()+'\n-->')
p('../Maison-Levain.html').write_text(html)
