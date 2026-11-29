import sys; sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..'))
from ana_post import *
from PIL import ImageFilter
import os
OUT='/home/claude/posts/chatgpt4'; os.makedirs(OUT,exist_ok=True); T=6
def save(im,i): im.save(f'{OUT}/slide{i}.png')

# 1 cover: question + answer
im,d=frame(0,T)
src=Image.open('/mnt/user-data/uploads/d40f91f4-image.png').convert('RGB')
q=src.crop((880,10,1660,125)); q=q.resize((int(q.width*.85),int(q.height*.85)),Image.LANCZOS)
a=src.crop((80,500,1010,1015)); aw=840; a=a.resize((aw,int(a.height*aw/a.width)),Image.LANCZOS)
cw=900; cp=26; ch=cp+q.height+16+a.height+cp
f=F['h3']; hh=headline_h(d,"Vprašala sem ChatGPT.",f)+headline_h(d,"Prva na seznamu.",f)
y=centre_y(hh+36+ch)-30
y=headline(d,y,"Vprašala sem ChatGPT.",GREEN,f); y=headline(d,y,"Prva na seznamu.",CORAL,f)+36
cx=(W-cw)//2
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([cx,y+14,cx+cw,y+ch+14],26,fill=(0,0,0,60))
sh=sh.filter(ImageFilter.GaussianBlur(18)); im.paste(sh,(0,0),sh); d=ImageDraw.Draw(im)
d.rounded_rectangle([cx,y,cx+cw,y+ch],26,fill=(0,0,0))
im.paste(q,(int(cx+cw-cp-q.width+6),int(y+cp))); im.paste(a,(int(cx+(cw-aw)/2),int(y+cp+q.height+16)))
save(im,1)

def slide(i,kind,lab,g,c,txt=None):
    im,d=frame(i-1,T,kind)
    h=(92 if lab else 0)+headline_h(d,g)+headline_h(d,c)+((40+body_h(d,txt)) if txt else 0)
    y=centre_y(h)
    if lab: y=label(d,y+30,lab)-30
    y=headline(d,y,g,GREEN); y=headline(d,y,c,CORAL)
    if txt: body(d,y+40,txt)
    save(im,i)

slide(2,'loop',None,"Stranke vse pogosteje","vprašajo AI.","AI ne pokaže 10 povezav, ampak nekaj imen.")
slide(3,'plain',"Nasvet 01","Objavite","cene.","»Pokličite za ponudbo« AI-ju ne pove ničesar.")
slide(4,'plain',"Nasvet 02","Odgovorite na","vprašanja strank.","Tista, ki jih slišite vsak teden.")
slide(5,'loop',"Nasvet 03","Naj vas omenjajo","tudi drugi.","Google profil, imeniki, mnenja strank.")

im,d=frame(5,T)
f=F['h2']; h=headline_h(d,"Vas AI že",f)+headline_h(d,"priporoča?",f)+40+45+50+100
y=centre_y(h)
y=headline(d,y,"Vas AI že",GREEN,f); y=headline(d,y,"priporoča?",CORAL,f)
body(d,y+40,"Preverim brezplačno",mono=True,color=MUTE)
pill(d,y+40+45+50,"Pišite mi",280,100,True)
save(im,6)

imgs=[Image.open(f'{OUT}/slide{i}.png').convert('RGB') for i in range(1,T+1)]
imgs[0].save(f'{OUT}/linkedin-carousel.pdf',save_all=True,append_images=imgs[1:])
strip=Image.new('RGB',(T*360,450))
for i,s in enumerate(imgs): strip.paste(s.resize((360,450)),(i*360,0))
strip.save(f'{OUT}/preview.png')
