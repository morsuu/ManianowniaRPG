"""Jeden styl calej paczki (ciemny fiolet + zloto): menu startowe, przyciski, questy, drzewka, pasek. Wszystko rysowane tutaj, bez cudzych tekstur."""
import json,os
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); V='kubejs/assets/minecraft/textures/gui/'; K='kubejs/assets/kubejs/textures/gui/'
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4)); mix=lambda a,b,t:tuple(int(x+(y-x)*t) for x,y in zip(a,b))
NOC,FIO,LILA,ZL,ZJ,ZC,CI,POP=map(hx,('17121f','2a2138','4a3a63','d8a441','f2c86b','7a5320','0c0911','b98a3a'))
def zap(im,p,meta=None):
    os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p,optimize=True)
    if meta: json.dump(meta,open(p+'.mcmeta','w'))
nine=lambda w,h,b:{'gui':{'scaling':{'type':'nine_slice','width':w,'height':h,'border':b}}}
def ramka(w,h,gora,dol,zewn,sr,jasny=None,rogi=False):
    im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h): d.line((0,y,w,y),fill=mix(gora,dol,y/max(1,h-1))+(255,))
    d.rectangle((0,0,w-1,h-1),outline=CI+(255,)); d.rectangle((1,1,w-2,h-2),outline=zewn+(255,))
    if jasny: d.line((2,2,w-3,2),fill=jasny+(255,)); d.line((2,h-3,w-3,h-3),fill=mix(dol,CI,.5)+(255,))
    if rogi:
        for x,y in((1,1),(w-3,1),(1,h-3),(w-3,h-3)): d.rectangle((x,y,x+1,y+1),fill=ZJ+(255,))
    return im
# ---------- przyciski i pola ----------
S=V+'sprites/widget/'
zap(ramka(200,20,mix(FIO,LILA,.5),FIO,ZC,1,mix(LILA,(255,255,255),.12)),S+'button.png',nine(200,20,3))
zap(ramka(200,20,mix(LILA,ZL,.22),mix(LILA,CI,.15),ZJ,1,mix(LILA,ZJ,.5),True),S+'button_highlighted.png',nine(200,20,3))
zap(ramka(200,20,NOC,NOC,hx('3a3148'),1),S+'button_disabled.png',nine(200,20,3))
for n,k in(('slider',ZC),('slider_highlighted',ZJ)): zap(ramka(200,20,CI,NOC,k,1),S+n+'.png',nine(200,20,3))
for n,a,b in(('slider_handle',POP,ZC),('slider_handle_highlighted',ZJ,POP)): zap(ramka(8,20,a,b,mix(a,(255,255,255),.3),1),S+n+'.png',nine(8,20,3))
for n,k in(('text_field',ZC),('text_field_highlighted',ZJ)): zap(ramka(200,20,CI,CI,k,1),S+n+'.png',nine(200,20,3))
def tab(gora,k):
    im=ramka(130,24,gora,NOC,k,1); d=ImageDraw.Draw(im); d.line((2,23,127,23),fill=NOC+(255,)); return im
for n,g,k in(('tab',NOC,hx('3a3148')),('tab_highlighted',FIO,ZC),('tab_selected',LILA,ZL),('tab_selected_highlighted',LILA,ZJ)):
    zap(tab(g,k),S+n+'.png',{'gui':{'scaling':{'type':'nine_slice','width':130,'height':24,'border':{'left':2,'top':2,'right':2,'bottom':0}}}})
for n in('checkbox','checkbox_highlighted','checkbox_selected','checkbox_selected_highlighted'):
    im=ramka(20,20,CI,NOC,ZJ if 'highl' in n else ZC,1); d=ImageDraw.Draw(im)
    if 'selected' in n: d.line([(5,10),(8,14),(15,5)],fill=ZJ+(255,),width=2)
    zap(im,S+n+'.png')
zap(ramka(6,32,POP,ZC,ZL,1),S+'scroller.png',nine(6,32,1)); zap(ramka(6,32,CI,CI,FIO,1),S+'scroller_background.png',nine(6,32,1))
# ---------- tla ekranow ----------
def kafel(c,a,n=16,kont=6):
    r=np.random.default_rng(7); im=np.zeros((n,n,4),np.uint8); z=r.integers(-kont,kont+1,(n,n,1)); im[...,:3]=np.clip(np.array(c)+z,0,255); im[...,3]=a; return Image.fromarray(im)
for n,c,a in(('menu_background',CI,150),('inworld_menu_background',NOC,175),('menu_list_background',CI,130),('inworld_menu_list_background',CI,130),('tab_header_background',CI,190)): zap(kafel(c,a,16,3),V+n+'.png')
for n in('header_separator','footer_separator','inworld_header_separator','inworld_footer_separator'):
    im=Image.new('RGBA',(32,2)); d=ImageDraw.Draw(im); h='header' in n; d.line((0,0,32,0),fill=(ZC if h else CI)+(255,)); d.line((0,1,32,1),fill=(CI if h else ZC)+(255,)); zap(im,V+n+'.png')
# ---------- pasek i dymki ----------
H=V+'sprites/hud/'
im=Image.new('RGBA',(182,22)); d=ImageDraw.Draw(im); d.rectangle((0,0,181,21),fill=NOC+(215,),outline=CI+(255,)); d.rectangle((1,1,180,20),outline=ZC+(255,))
for i in range(9): d.rectangle((3+i*20-1,2,3+i*20+16,19),fill=FIO+(215,),outline=hx('3a2f4d')+(255,))
zap(im,H+'hotbar.png')
im=Image.new('RGBA',(24,23)); d=ImageDraw.Draw(im); d.rectangle((0,0,23,23),outline=CI+(255,)); d.rectangle((1,1,22,22),outline=ZJ+(255,)); d.rectangle((2,2,21,22),outline=ZL+(255,)); d.rectangle((3,3,20,22),outline=ZC+(255,)); im.putpixel((0,0),(0,)*4); im.putpixel((23,0),(0,)*4); zap(im,H+'hotbar_selection.png')
for n,x in(('left',0),('right',7)):
    im=Image.new('RGBA',(29,24)); d=ImageDraw.Draw(im); d.rectangle((x,1,x+21,22),fill=NOC+(215,),outline=CI+(255,)); d.rectangle((x+1,2,x+20,21),outline=ZC+(255,)); d.rectangle((x+2,3,x+19,20),fill=FIO+(215,),outline=hx('3a2f4d')+(255,)); zap(im,H+f'hotbar_offhand_{n}.png')
for n in('advancement','system'): zap(ramka(160,32,FIO,NOC,ZL,1,LILA,True),V+f'sprites/toast/{n}.png',nine(160,32,{'left':17,'top':4,'right':4,'bottom':4}) if n=='system' else None)
# ---------- okno drzewek i postepow ----------
im=Image.new('RGBA',(256,256)); d=ImageDraw.Draw(im); W,Hh=252,140; d.rectangle((0,0,W-1,Hh-1),fill=NOC+(255,),outline=CI+(255,)); d.rectangle((1,1,W-2,Hh-2),outline=ZC+(255,)); d.rectangle((2,2,W-3,Hh-3),outline=ZL+(255,)); d.rectangle((3,3,W-4,Hh-4),outline=CI+(255,))
d.rectangle((4,4,W-5,15),fill=POP+(255,)); d.line((4,4,W-5,4),fill=ZJ+(255,)); d.line((4,16,W-5,16),fill=ZC+(255,)); d.rectangle((8,17,W-9,Hh-9),outline=CI+(255,))
for x,y in((1,1),(W-6,1),(1,Hh-6),(W-6,Hh-6)): d.rectangle((x,y,x+4,y+4),fill=ZJ+(255,),outline=ZC+(255,)); im.putpixel((x+2,y+2),CI+(255,))
d.rectangle((9,18,W-10,Hh-10),fill=(0,0,0,0)); zap(im,V+'advancements/window.png')
for a in('left','middle','right'):
  for st in('above','below'):
    for sel in('','_selected'):
        im=Image.new('RGBA',(28,32)); d=ImageDraw.Draw(im); g=st=='above'; y0,y1=((0 if sel else 2),(31 if sel else 28)) if g else ((0 if sel else 3),(31 if sel else 29))
        if g: d.rectangle((0,y0,27,33 if sel else y1),fill=(LILA if sel else NOC)+(255,),outline=CI+(255,)); d.rectangle((1,y0+1,26,33 if sel else y1),outline=(ZL if sel else ZC)+(255,))
        else: d.rectangle((0,-2 if sel else y0,27,y1),fill=(LILA if sel else NOC)+(255,),outline=CI+(255,)); d.rectangle((1,-2 if sel else y0,26,y1-1),outline=(ZL if sel else ZC)+(255,))
        zap(im,V+f'sprites/advancements/tab_{st}_{a}{sel}.png')
# okna rozmow z postaciami (Easy NPC): rama i tlo nasze, dymek jasny, bo tekst jest czarny
import zipfile as _zf,glob as _gl,io as _io
_en=[f for f in _gl.glob('/home/claude/srv/mods/easy_npc-neoforge*.jar')]
if _en:
    _z=_zf.ZipFile(_en[0])
    for n in _z.namelist():
        if n.startswith('assets/easy_npc/textures/gui/dialog/scene_') and n.endswith('.png'):
            im=Image.open(_io.BytesIO(_z.read(n))).convert('RGBA'); a=np.array(im); ma=a[...,3]>0; ys,xs=np.where(ma); x1,y1=xs.max(),ys.max(); tl=(a[...,:3].astype(int)-198); szare=(np.abs(tl).max(2)<4)&ma
            o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o)
            for i,k in enumerate((CI,ZC,ZL,CI)): d.rectangle((i,i,x1-i,y1-i),fill=NOC+(255,),outline=k+(255,))
            o=np.array(o); w=ma&~szare; w[:5]=w[y1-4:]=False; w[:,:5]=w[:,x1-4:]=False; o[w]=a[w]; zap(Image.fromarray(o),'kubejs/assets/easy_npc/textures/gui/dialog/'+n.split('/')[-1])
# ramka minimapy (Xaero): szara rama -> zloto na ciemnym fiolecie; biale czesci zostaja, bo mod je barwi
for _f in _gl.glob('/home/claude/srv/mods/xaerominimap*.jar'):
    a=np.array(Image.open(_io.BytesIO(_zf.ZipFile(_f).read('assets/xaerobetterpvp/gui/minimap_frame.png'))).convert('RGBA')); l=a[...,:3].max(2); r=(a[...,3]>200)&(a[...,:3].min(2)<200)
    for lo,hi,k in((0,25,CI),(25,60,ZC),(60,105,ZL),(105,200,ZJ)): a[r&(l>=lo)&(l<hi),:3]=k
    zap(Image.fromarray(a),'kubejs/assets/xaerobetterpvp/textures/../gui/minimap_frame.png'.replace('textures/../',''))
def pole(ks,ob):
    im=Image.new('RGBA',(26,26)); d=ImageDraw.Draw(im); w=mix(FIO,ZL,.38) if ob else FIO; k=ZJ if ob else mix(LILA,(255,255,255),.18)
    pt={'task':[(3,1),(22,1),(24,3),(24,22),(22,24),(3,24),(1,22),(1,3)],'goal':[(9,0),(16,0),(25,9),(25,16),(16,25),(9,25),(0,16),(0,9)],'challenge':[(12,0),(13,0),(17,3),(22,3),(22,8),(25,12),(25,13),(22,17),(22,22),(17,22),(13,25),(12,25),(8,22),(3,22),(3,17),(0,13),(0,12),(3,8),(3,3),(8,3)]}[ks]
    d.polygon(pt,fill=w+(255,),outline=CI+(255,)); m=im.split()[3].filter(ImageFilter.MinFilter(3)); m2=m.filter(ImageFilter.MinFilter(3)); o=Image.new('RGBA',im.size,k+(255,)); im.paste(o,(0,0),Image.fromarray(np.array(m)-np.array(m2))); return im
for f in('task','goal','challenge'):
    for n,o in(('obtained',1),('unobtained',0)): zap(pole(f,o),V+f'sprites/advancements/{f}_frame_{n}.png')
# ---------- tlo questow i drzewek: gwiezdna mapa, osobny odcien na akt ----------
def niebo(baza,akc,n=256,z=1):
    r=np.random.default_rng(z); y,x=np.mgrid[0:n,0:n]*2*np.pi/n; f=np.zeros((n,n))
    for _ in range(26): a,b=r.integers(-7,8,2); f+=np.cos(a*x+b*y+r.uniform(0,6.28))/(1+abs(a)+abs(b))
    f=(f-f.min())/(f.max()-f.min()); B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16; f=np.floor(f*5+np.tile(B,(n//4,n//4)))/5
    c=np.array(mix(CI,baza,.55))+(np.array(baza)-np.array(mix(CI,baza,.55)))*f[...,None]; im=Image.fromarray(c.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im)
    for _ in range(n*n//1000): a,b=map(int,r.integers(2,n-2,2)); im.putpixel((a,b),mix(baza,akc,float(r.uniform(.3,.8)))+(255,))
    for _ in range(n//50):
        p=[tuple(map(int,r.integers(20,n-20,2)))]
        for _ in range(int(r.integers(2,5))): p.append((int(np.clip(p[-1][0]+r.integers(-42,43),6,n-7)),int(np.clip(p[-1][1]+r.integers(-42,43),6,n-7))))
        d.line(p,fill=mix(baza,akc,.13)+(255,))
        for a,b in p: d.line((a-2,b,a+2,b),fill=mix(baza,akc,.32)+(255,)); d.line((a,b-2,a,b+2),fill=mix(baza,akc,.32)+(255,)); im.putpixel((a,b),mix(baza,akc,.65)+(255,))
    return im
TLA={'fiolet':('2e2442','f2c86b'),'las':('1f3a2c','c9e58a'),'morze':('17354a','8fe0e6'),'pieklo':('461c22','ffa45c'),'niebo':('2b3b63','e4efff'),'pustka':('371b52','e59bff'),'zloto':('43301a','ffd98a')}
for i,(n,(a,b)) in enumerate(TLA.items()): zap(niebo(hx(a),hx(b),512,i+3),K+f'tlo_{n}.png')
# ---------- logo ----------
LIT={'M':['##.##','#####','##.##','#...#','#...#','#...#','#...#'],'A':['.###.','##.##','#...#','#...#','#####','#...#','#...#'],'N':['#...#','##..#','###.#','#.###','#..##','#...#','#...#'],'I':['###','.#.','.#.','.#.','.#.','.#.','###'],'O':['.###.','##.##','#...#','#...#','#...#','##.##','.###.'],'W':['#...#','#...#','#...#','#.#.#','#####','##.##','#...#'],'R':['####.','#..##','#...#','####.','#.##.','#..##','#...#'],'P':['####.','#..##','#...#','####.','#....','#....','#....'],'G':['.####','##...','#....','#.###','#...#','##..#','.####']}
def napis(t,c,W,H,y0,prz,gl):
    w=sum(len(LIT[z][0])+prz for z in t)-prz; x=(W-w*c)//2; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); P=[]
    for z in t:
        for r,l in enumerate(LIT[z]):
            for q,k in enumerate(l):
                if k=='#': P.append((x+q*c,y0+r*c,r))
        x+=(len(LIT[z][0])+prz)*c
    o=max(3,c//4)
    for X,Y,r in P: d.rectangle((X-o,Y-o,X+c+o-1,Y+c+gl+o-1),fill=CI+(255,))
    for X,Y,r in P: d.rectangle((X,Y+gl,X+c-1,Y+c+gl-1),fill=mix(hx('6b3f8f'),CI,.25+r*.05)+(255,))
    for X,Y,r in P: d.rectangle((X,Y,X+c-1,Y+c-1),fill=mix(hx('ffe9a8'),hx('c67a24'),r/6)+(255,))
    M={(X,Y) for X,Y,_ in P}; b=max(2,c//6)
    for X,Y,r in P:
        if (X,Y-c) not in M: d.rectangle((X,Y,X+c-1,Y+b-1),fill=(255,250,220,255))
        if (X,Y+c) not in M: d.rectangle((X,Y+c-b,X+c-1,Y+c-1),fill=hx('8f4f16')+(255,))
    return im
bl={'texture':{'blur':False}}
L=napis('MANIANOWNIA',16,1024,256,24,1,14); 
for n in('minecraft','minceraft'): zap(L,V+f'title/{n}.png',bl)
E=napis('RPG',6,512,64,6,2,5); d=ImageDraw.Draw(E)
for s in(-1,1):
    for i in range(3,150):
        x=256+s*(70+i); k=mix(ZJ,ZC,i/150); d.line((x,26,x,29),fill=k+(int(255*(1-i/150)),))
    X=256+s*70; d.polygon([(X-6,28),(X,22),(X+6,28),(X,34)],fill=ZJ+(255,),outline=CI+(255,))
zap(E,V+'title/edition.png',bl)
# ---------- panorama: zamek nad jeziorem o zmierzchu ----------
N=512
def szum(kat,ziarno,okt,amp):
    r=np.random.default_rng(ziarno); o=np.zeros_like(kat)
    for f,a in zip(okt,amp): o+=a*np.sin(f*kat+r.uniform(0,6.28))
    return o
def scena(yaw,pit):
    dg=np.degrees(yaw)%360; e=np.degrees(pit); C=lambda *s:np.array([hx(z) for z in s],float)
    stop=np.array([-2,2,8,17,32,60,90]); kol=C('f6b566','ee8a55','b8527a','6d3a7d','38245c','1c1436','130e24')
    lustro=np.where(e<-3,-6-e*1.15,e); B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.5; dith=np.tile(B,(e.shape[0]//4,e.shape[1]//4))
    eq=np.round((lustro+dith*3.2)/2.0)*2.0; o=np.stack([np.interp(eq,stop,kol[:,i]) for i in range(3)],-1)
    def nal(m,k,t=1.0): o[m]=o[m]*(1-t)+np.array(k,float)*t
    # gwiazdy
    r=np.random.default_rng(11); g=r.random(e.shape); nal((g>.9975)&(e>16),hx('fff3d0'),.85); nal((g<.002)&(e>26),hx('c9a8ff'),.7)
    # ksiezyc
    mx,my=74,21; odl=np.hypot(((dg-mx+180)%360-180)*np.cos(np.radians(e)),e-my)
    for R,t in((17,.10),(12.5,.14),(9.5,.2)): nal(odl<R,hx('f7c9a0'),t)
    nal(odl<6.6,hx('fff0cf'))
    for a,b,R in((-2,2,1.5),(2.3,-.5,1.1),(-1,-2.6,1.3),(1,3.6,.7)): nal((np.hypot((dg-mx)*np.cos(np.radians(e))-a,e-my-b)<R)&(odl<6.3),hx('e6c39a'))
    # chmury
    for cy,z,gr in((12,21,1.3),(17,22,1.0),(9,23,.9)):
        w=szum(yaw,z,[3,7,13,29],[1,.8,.5,.25]); nal((np.abs(e-cy-.4*szum(yaw,z+5,[2,5],[1,.6]))<gr*np.clip(np.floor(w*3)/3,0,2)),hx('ffb27d'),.32)
    # pasma gor
    for z,baz,am,k in((31,8.5,(2.6,1.7,1.1,.6,.35),'8b4a80'),(32,5.2,(2.2,1.5,1,.55,.3),'5b3269'),(33,2.0,(1.5,1.1,.7,.45,.25),'38214d')):
        h=baz+szum(yaw,z,[3,7,15,37,81],am); h=np.floor(h*2.4)/2.4; nal((e<h)&(e>-3),hx(k)); nal((e<h)&(e>h-.5),mix(hx(k),hx('ffb27d'),.3))
    # zamek na wzgorzu
    CK=hx('1f1430'); D=(dg+180)%360-180; wzg=3.2-(D/13)**2*3.2+np.floor(szum(yaw,40,[60,140],[.25,.15])*3)/3; nal((e<wzg)&(e>-3)&(np.abs(D)<14),CK)
    def rect(a,b,c,d_,k=CK): nal((D>=a)&(D<b)&(e>=c)&(e<d_),k)
    def wieza(x,s,h,dach=True):
        rect(x-s,x+s,1,h); rect(x-s-.35,x+s+.35,h,h+.7)
        if dach: nal((e>=h+.7)&(e<h+.7+s*3.6)&(np.abs(D-x)<(s+.35)*(1-(e-h-.7)/(s*3.6))),hx('4a2352')); rect(x-.09,x+.09,h+.7+s*3.6,h+2+s*3.6)
        else:
            for q in np.arange(x-s,x+s,.9): rect(q,q+.45,h+.7,h+1.3)
    rect(-7.5,7.5,1,5.5)
    for q in np.arange(-7.5,7.5,.9): rect(q,q+.45,5.5,6.0)
    for w in((-7.6,1.0,7.5),(7.6,1.0,7.0),(-3.6,.9,10.5),(3.4,.8,9.2),(0,1.5,13.5),(-5.6,.6,8.6,),(5.6,.6,8.2)): wieza(*w)
    OK=hx('ffd36a')
    for x,y in((0,11.5),(-.7,9),(.7,9),(0,6.8),(-3.6,8.6),(-3.6,6.4),(3.4,7.4),(-7.6,5.6),(7.6,5.2),(-5.6,7),(5.6,6.6),(-2,4),(2,4),(5,3.8),(-5,3.8)): rect(x-.2,x+.2,y-.4,y+.4,OK)
    nal((np.hypot(D,(e-2.2))<1.2)&(e>1),OK); rect(-1.2,1.2,1,2.2,OK)
    # tafla wody
    wo=e<=-3; nal(wo,hx('2a1a45'),.52); fal=(np.floor(e*2.6)%2==0)&(szum(yaw,50,[40,97,211],[1,.8,.6])+szum(e*.35,51,[7,17],[.8,.6])>.9); nal(wo&fal,hx('ffb98a'),.22)
    nal(wo&(np.abs(D+.6*np.sin(e*5))<2.4)&(np.floor(e*2.2)%2==0)&(e>-13),OK,.45); nal(wo&(np.abs((dg-mx+180)%360-180+.8*np.sin(e*4))<3.4)&(np.floor(e*1.8)%2==0),hx('fff0cf'),.42)
    nal((e<=-2.6)&(e>-3.3),hx('160f24'))
    # brzeg z lasem
    LA=hx('120c1c'); hb=-15+szum(yaw,60,[2,5,11,23],[4.2,2.2,1.0,.5]); nal(e<hb,LA)
    r=np.random.default_rng(5); 
    for x in np.arange(0,360,2.1):
        x+=r.uniform(-.8,.8); wy=r.uniform(5,11.5); 
        if min(x,360-x)<24 and wy>6: wy=r.uniform(2,4)
        if abs(x-74)<12: wy*=.55
        a=np.radians(x); b=-15+float(szum(np.array([a]),60,[2,5,11,23],[4.2,2.2,1.0,.5])[0])-1; dx=np.abs((dg-x+180)%360-180); t=(e-b)/wy; pas=((t*5)%1); sz=wy*.2*(1.05-t)*(1.15-.5*pas); nal((t>0)&(t<1)&(dx<np.maximum(sz,.13)),LA if r.random()<.7 else hx('1b1229'))
    # ognisko
    fx=338; nal(np.hypot((dg-fx),(e+14.5))<3.6,hx('ff9a4a'),.16); nal(np.hypot((dg-fx)*1.5,(e+15))<1.0,hx('ffb84f')); nal(np.hypot((dg-fx)*1.7,(e+15.3))<.5,hx('fff0b0'))
    return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
ax=(np.arange(N)+.5)/N*2-1; U,Q=np.meshgrid(ax,-ax)
sciany=[scena(np.arctan(U)+np.pi/2*i,np.arctan(Q/np.sqrt(1+U*U))) for i in range(4)]
for i,s in enumerate(sciany): zap(s.convert('P',palette=Image.ADAPTIVE,colors=128).convert('RGB'),V+f'title/background/panorama_{i}.png',bl)
R=np.hypot(U,Q); e=np.degrees(np.arctan(1/np.maximum(R,1e-6))); stop=[30,32,60,90]; kol=np.array([hx('38245c'),hx('38245c'),hx('1c1436'),hx('130e24')],float)
B=np.tile(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.5,(N//4,N//4)); eq=np.round((e+B*3.2)/2)*2; g=np.stack([np.interp(eq,stop,kol[:,i]) for i in range(3)],-1); r=np.random.default_rng(12).random((N,N)); g[r>.9975]=hx('d9cbb0')
zap(Image.fromarray(g.astype(np.uint8)),V+'title/background/panorama_4.png',bl); zap(Image.new('RGB',(64,64),hx('120c1c')),V+'title/background/panorama_5.png',bl)
ov=np.zeros((128,16,4),np.uint8); t=np.linspace(0,1,128)[:,None]; ov[...,:3]=CI; ov[...,3]=np.clip(120*(1-t*3)+150*(t-.75)*3,0,170); zap(Image.fromarray(ov),V+'title/background/panorama_overlay.png')
SPL='''Teraz z dwa razy większą liczbą liczy!
Bestiariusz sam się nie zapełni!
Kto dobije, ten zalicza!
Kapłanie, lecz mnie!
Bez odbioru na craftingu!
Ignis pozdrawia!
Dom bez dachu to nie dom!
49 bossów i jedna patelnia!
Mróz spowalnia, piwo przyspiesza!
Uwaga, mimik!
To nie bug, to mityczny!
Tarcza też jest klasą!
Jeszcze jeden dungeon i spać!
Wiatr wyje. Zwykle.
Manianownia przyjmuje do pracy!
Nie właź tam sam!
Kto wziął moje diamenty?
Najpierw łup, potem ucieczka!
Z widokiem na zamek!
Rolka pod R!
Bez drużyny FTB!
Smok też człowiek!
Podklasa czeka!
Zjedz coś przed bossem!'''
os.makedirs('kubejs/assets/minecraft/texts',exist_ok=True); open('kubejs/assets/minecraft/texts/splashes.txt','w',encoding='utf-8').write(SPL+'\n')
# podglad
p=Image.new('RGB',(2048,512)); [p.paste(s,(((i+1)%4)*512,0)) for i,s in enumerate(sciany)]; p.save('/home/claude/pano.png')
w=Image.new('RGB',(1024,700),(60,45,80)); w.paste(L,(0,0),L); w.paste(E,(256,190),E)
for i,n in enumerate(TLA): w.paste(Image.open(K+f'tlo_{n}.png').convert('RGB').resize((140,140)),(4+i*145,270))
x=4
for f in('task','goal','challenge'):
    for o in(0,1): z=pole(f,o).resize((78,78),0); w.paste(z,(x,430),z); x+=84
for i,n in enumerate(('button','button_highlighted','button_disabled')): z=Image.open(S+n+'.png').resize((400,40),0); w.paste(z,(550,430+i*46),z)
z=Image.open(V+'advancements/window.png').crop((0,0,252,140)); w.paste(z,(10,540),z); z=Image.open(H+'hotbar.png').resize((364,44),0); w.paste(z,(300,600),z); w.save('/home/claude/elementy.png')
