import json,base64,io
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path("materials")
p=root/"catalog.json"
catalog=json.loads(p.read_text())
base="/usr/share/fonts/truetype/lato/"
def font(n,b=False): return ImageFont.truetype(base+("Lato-Bold.ttf" if b else "Lato-Regular.ttf"),n)
def render(s):
 im=Image.new("RGB",(1240,1754),"white");d=ImageDraw.Draw(im);accent="#B34D45";y=132
 def text(x,y,t,n=32,b=False,c="#172B24",w=1096):
  f=font(n,b);line=""
  for word in t.split():
   candidate=(line+" "+word).strip()
   if d.textlength(candidate,font=f)>w:
    d.text((x,y),line,font=f,fill=c);y+=int(n*1.28);line=word
   else: line=candidate
  if line:d.text((x,y),line,font=f,fill=c);y+=int(n*1.28)
  return y
 d.text((72,55),"GACE 2026 / PROMOCIÓN INTERNA",font=font(23,True),fill=accent)
 d.text((1168,55),"BLOQUE III · DERECHO ADMINISTRATIVO",font=font(22,True),fill=accent,anchor="rt")
 d.rectangle((72,99,1168,105),fill=accent)
 y=text(72,y,s["titulo"],54,True)+12
 y=text(72,y,s["norma"],28,c="#52645C")+36
 for i,sec in enumerate(s["secciones"],1):
  y=text(72,y,sec["titulo"],35,True,accent)+13
  for r in sec["filas"]:y=text(80,y,"• "+r,32,w=1080)+13
  y+=27
  if y>1640:raise ValueError("Desbordamiento: "+s["id"])
 d.rectangle((72,1672,1168,1675),fill=accent)
 d.text((72,1696),s["sesion"]+" · Ficha "+s["ficha"],font=font(24),fill="#52645C")
 buf=io.BytesIO();im.save(buf,format="PNG",optimize=True)
 return "data:image/png;base64,"+base64.b64encode(buf.getvalue()).decode()
visuals={v["id"]:v for v in catalog.get("visuals",[])}
for source in sorted(root.glob("visual-source-*.json")):
 for s in json.loads(source.read_text()):
  v={k:s[k] for k in ("id","revision","title","article","cardIds","block","law","topic","session")}
  v["png"]=render(s)
  visuals[v["id"]]=v
catalog["visuals"]=list(visuals.values())
p.write_text(json.dumps(catalog,ensure_ascii=False,separators=(",",":"))+"\n")
print("Visuals:",len(visuals))
