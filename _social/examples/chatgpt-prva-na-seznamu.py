import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ana_post import *
from PIL import ImageFilter
OUT='/home/claude/posts/chatgpt5'; os.makedirs(OUT,exist_ok=True); T=6
def save(im,i): im.save(f'{OUT}/slide{i}.png')

# 1 cover
im,d=frame(0,T)
src=Image.open('/mnt/user-data/uploads/d40f91f4-image.png').convert('RGB')
q=src.crop((880,10,1660,125)); q=q.resize((int(q.width*.85),int(q.height*.85)),Image.LANCZOS)
a=src.crop((80,500,1010,1015)); aw=840; a=a.resize((aw,int(a.height*aw/a.width)),Image.LANCZOS)
cw=900; cp=26; ch=cp+q.height+16+a.height+cp
f=F['h3']; hh=headline_h(d,"Vprašala sem ChatGPT.",f)*2
y=centre_y(hh+36+ch)-30
y=headline(d,y,"Vprašala sem ChatGPT.",GREEN,f); y=headline(d,y,"Prva na seznamu.",CORAL,f)+36
cx=(W-cw)//2
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([cx,y+14,cx+cw,y+ch+14],26,fill=(0,0,0,60))
sh=sh.filter(ImageFilter.GaussianBlur(18)); im.paste(sh,(0,0),sh); d=ImageDraw.Draw(im)
d.rounded_rectangle([cx,y,cx+cw,y+ch],26,fill=(0,0,0))
im.paste(q,(int(cx+cw-cp-q.width+6),int(y+cp))); im.paste(a,(int(cx+(cw-aw)/2),int(y+cp+q.height+16)))
save(im,1)

BIG=font(800,210)
def stat(i,kind,lab,num,txt,src):
    im,d=frame(i-1,T,kind)
    th=headline_h(d,txt,F['h3'],820)
    h=92+BIG.size*0.95+30+th+50+30
    y=centre_y(h)
    y=label(d,y+30,lab)-30
    tracked(d,W/2,y+BIG.size*0.78,num,BIG,CORAL,-BIG.size*0.05); y+=BIG.size*0.95+30
    y=headline(d,y,txt,GREEN,F['h3'],820)
    tracked(d,W/2,y+60,src,F['monosm'],MUTE,2)
    save(im,i)

stat(2,'loop',"V Sloveniji","38 %","Slovencev že uporablja orodja, kot je ChatGPT.","Vir: SURS, 2025")
stat(3,'plain',"Orodje št. 1","83 %","slovenskih uporabnikov AI izbere ChatGPT.","Vir: FDV, Univerza v Ljubljani, 2025")
stat(4,'loop',"Nove stranke","36 %","uporabnikov je tam\nodkrilo novo znamko.","Vir: Adobe, raziskava v ZDA, 2025")

# 5 concrete actions
im,d=frame(4,T,'plain')
t1,t2="Kaj lahko naredite","že ta teden?"
f=F['h3']
rows=[("01","Objavite cene.","»Od 49 €« pove več kot »pokličite za ponudbo«."),
      ("02","Odgovorite na vprašanja.","Na 5 vprašanj, ki jih stranke zastavljajo najpogosteje."),
      ("03","Uredite Google profil.","Izpolnite vse podatke, dodajte fotografije in mnenja."),
      ("04","Preverite v ChatGPT.","Vprašajte ga tako, kot bi ga vprašala stranka.")]
TT=font(700,38); DT=font(400,28); NF=font(400,30,True)
rh=128; gap=16; cw=900; cx=(W-cw)/2
h=headline_h(d,t1,f)+headline_h(d,t2,f)+40+len(rows)*rh+(len(rows)-1)*gap
y=centre_y(h)-20
y=headline(d,y,t1,GREEN,f); y=headline(d,y,t2,CORAL,f)+40
for n,t,dt in rows:
    d.rounded_rectangle([cx,y,cx+cw,y+rh],24,fill=(255,255,255),outline=(220,220,215),width=3)
    d.text((cx+40,y+rh/2),n,font=NF,fill=CORAL,anchor="lm")
    d.text((cx+110,y+30),t,font=TT,fill=GREEN,anchor="la")
    d.text((cx+110,y+80),dt,font=DT,fill=MUTE,anchor="la")
    y+=rh+gap
save(im,5)

# 6 CTA
im,d=frame(5,T)
f=F['h2']; h=headline_h(d,"Vas AI že",f)*2+40+45+50+100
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
