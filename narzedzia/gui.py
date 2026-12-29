"""Okna wyboru klasy i podklasy: tla i choragwie rysowane jako glify czcionki w tytule zwyklej skrzyni (dziala bez moda u gracza)."""
import json,os,sys,zipfile,glob
from PIL import Image,ImageDraw
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); MC='/tmp/mc/assets/minecraft/'; A='kubejs/assets/kubejs/'
for d in('textures/gui','font'): os.makedirs(A+d,exist_ok=True)
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4)); mix=lambda a,b,t:tuple(int(x+(y-x)*t) for x,y in zip(a,b))
KOL={'mag':'3fb8d9','paladyn':'e2b93b','kaplan':'d9dbe6','wojownik':'c0392f','lotrzyk':'2f8f5b','lucznik':'7fb13c','wiedzmin':'b9772c'}
KL={ # nazwa, ikona, trudnosc, opis
'mag':('Mag','wizards:item/staff_wizard',3,'Ogień, mróz i arkana. Największe obrażenia z dystansu, ale każdy cios boli.'),
'paladyn':('Paladyn','paladins:item/diamond_claymore',1,'Tarcza drużyny. Zbiera ciosy, leczy i bije światłem. Dobry na start.'),
'kaplan':('Kapłan','paladins:item/diamond_holy_staff',2,'Trzyma ekipę przy życiu, a wrogów pali tym samym światłem.'),
'wojownik':('Wojownik','rogues:item/diamond_double_axe',1,'Pierwsza linia. Topory, okrzyki i szarże. Prosty i twardy.'),
'lotrzyk':('Łotrzyk','rogues:item/diamond_dagger',3,'Najszybsze ciosy w grze. Znika, truje i uderza od tyłu.'),
'lucznik':('Łucznik','archers:item/royal_longbow',2,'Bije, zanim wróg podejdzie. Pułapki, salwy i duchowe wilki.'),
'wiedzmin':('Wiedźmin','witcher_rpg:item/trinkets/wolf_school_medallion',2,'Miecz, znaki i adrenalina. Im dłuższa walka, tym groźniejszy.')}
PD={
'mag_ogien':('Mag ognia','wizards:item/staff_fire','Meteor, ognista burza, ściana ognia i hydra. Wszystko płonie.'),'mag_mroz':('Mag mrozu','wizards:item/staff_frost','Lodowa lanca, zamieć, tarcza i żywiołak u boku.'),'mag_arkana':('Mag arkanów','wizards:item/staff_arcane','Promień, salwa i mignięcie. Skupione obrażenia w jeden cel.'),
'paladyn_obronca':('Obrońca','paladins:item/diamond_kite_shield','Boska ochrona i sztandar. Im gorzej, tym twardszy.'),'paladyn_msciciel':('Mściciel','paladins:item/diamond_great_hammer','Osąd, pożoga i młoty lecące z każdego ciosu.'),
'kaplan_uzdrowiciel':('Uzdrowiciel','paladins:item/holy_staff','Krąg leczenia i studnia światła. Ratuje umierających.'),'kaplan_inkwizytor':('Inkwizytor','paladins:item/diamond_holy_wand','Pokuta, bariera i krążące kule. Światło, które rani.'),
'wojownik_gladiator':('Gladiator','rogues:item/diamond_glaive','Szarża, śmiertelny cios i ogłuszenie. Pewne krytyki.'),'wojownik_berserker':('Berserker','rogues:item/aeternium_double_axe','Szał, okrzyki i ostatni bastion. Ból daje mu siłę.'),
'lotrzyk_zabojca':('Zabójca','rogues:item/aeternium_dagger','Krok cienia i rozpłatanie. Raz oszuka nawet śmierć.'),'lotrzyk_traper':('Traper','rogues:item/diamond_sickle','Sidła, zniknięcie i uniki, które odnawiają umiejętności.'),
'lucznik_snajper':('Snajper','archers:item/crystal_longbow','Salwa, magiczna strzała i naładowany strzał za podwójne.'),'lucznik_bestie':('Władca bestii','archers:item/mechanic_shortbow','Duchowe wilki, deszcz strzał i odbijanie ciosów.'),
'wiedzmin_wilk':('Szkoła Wilka','witcher_rpg:item/trinkets/wolf_school_medallion','Równowaga miecza i znaków. Po znaku ostrze bije mocniej.'),'wiedzmin_kot':('Szkoła Kota','witcher_rpg:item/trinkets/cat_school_medallion','Wir, szybkość i krytyki. Dobija osłabionych.'),'wiedzmin_niedzwiedz':('Szkoła Niedźwiedzia','witcher_rpg:item/trinkets/bear_school_medallion','Twardziel. Quen odbija ciosy, a trans leczy.'),'wiedzmin_gryf':('Szkoła Gryfa','witcher_rpg:item/trinkets/griffin_school_medallion','Mistrz znaków. Rzuca je dwa razy częściej.')}
SKR={'wiedzmin_wilk':'Wilk','wiedzmin_kot':'Kot','wiedzmin_niedzwiedz':'Niedźwiedź','wiedzmin_gryf':'Gryf','mag_ogien':'Ogień','mag_mroz':'Mróz','mag_arkana':'Arkana','lucznik_bestie':'Bestie'}
# ---------- grafika ----------
NOC,FIO,ZL,ZC,CIEN=hx('17121f'),hx('2a2138'),hx('d8a441'),hx('7a5320'),hx('0c0911')
def panel():
    W,H=176,222; im=Image.new('RGBA',(W,H),NOC+(255,)); d=ImageDraw.Draw(im)
    for y in range(H):
        for x in range(W): im.putpixel((x,y),mix(FIO,NOC,min(1,abs(y-62)/70))+(255,)) if (x+y)%2==0 or y<124 else None
    d.rectangle((0,0,W-1,H-1),outline=CIEN); d.rectangle((1,1,W-2,H-2),outline=ZC); d.rectangle((2,2,W-3,H-3),outline=ZL); d.rectangle((3,3,W-4,H-4),outline=CIEN)
    for x,y in((2,2),(W-7,2),(2,H-7),(W-7,H-7)): d.rectangle((x,y,x+4,y+4),fill=ZL,outline=ZC); im.putpixel((x+2,y+2),CIEN+(255,))
    d.line((8,16,W-9,16),fill=ZC); d.rectangle((5,127,W-6,136),fill=hx('b98a3a')); d.line((5,126,W-6,126),fill=ZC); d.line((5,137,W-6,137),fill=ZC); d.line((5,127,W-6,127),fill=hx('e6bd68'))
    for r in range(4):
        for c in range(9):
            x,y=7+c*18,139+r*18+(4 if r==3 else 0); d.rectangle((x,y,x+17,y+17),fill=hx('221a2e'),outline=hx('3a2f4d')); d.line((x,y,x+17,y),fill=CIEN); d.line((x,y,x,y+17),fill=CIEN)
    return im
def choragiew(k,w,h):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rectangle((0,0,w-1,2),fill=ZL); d.line((0,2,w-1,2),fill=ZC); wc=w//4
    for y in range(3,h):
        cut=max(0,y-(h-1-wc))
        for x in range(1,w-1):
            if abs(x-(w-1)/2)<cut and cut: continue
            t=.12+.4*(y/h)+(.12 if (x//2)%2 else 0); c=mix(k,CIEN,t)
            if x in(1,w-2): c=mix(ZL,CIEN,.15)
            im.putpixel((x,y),c+(255,))
    r=8 if w<30 else 14; cx,cy=w//2,28
    d.ellipse((cx-r,cy-r,cx+r-1,cy+r-1),fill=mix(k,CIEN,.72)+(255,),outline=ZL+(255,))
    im.putpixel((0,h-1),(0,0,0,1)); im.putpixel((w-1,h-1),(0,0,0,1)); return im
def przycisk(w,k,zn):
    im=Image.new('RGBA',(w,18),mix(k,CIEN,.35)+(255,)); d=ImageDraw.Draw(im); d.rectangle((0,0,w-1,17),outline=CIEN); d.rectangle((1,1,w-2,16),outline=mix(k,(255,255,255),.35)); d.line((2,15,w-3,15),fill=mix(k,CIEN,.6)); return im
GL={}; PR=[]
def glif(n,im,y):
    c=chr(0xE000+len(GL)); im.save(f'{A}textures/gui/{n}.png'); GL[n]=(c,im,y); PR.append({'type':'bitmap','file':f'kubejs:gui/{n}.png','height':im.height,'ascent':13-y,'chars':[c]})
glif('panel',panel(),0)
for k,c in KOL.items(): glif('ch_'+k,choragiew(hx(c),18,72),35); glif('duza_'+k,choragiew(hx(c),54,72),17)
POD_KOL={'mag_ogien':'d4582a','mag_mroz':'6fc7e8','mag_arkana':'a45bd6','wiedzmin_kot':'3f8a6d','wiedzmin_niedzwiedz':'6b4a34','wiedzmin_gryf':'5a6fb0'}
for k in PD:
    c=POD_KOL.get(k) or '%02x%02x%02x'%mix(hx(KOL[k.split('_')[0]]),(255,255,255) if list(PD).index(k)%2 else CIEN,.18); glif('ch_'+k,choragiew(hx(c),18,72),35); glif('duza_'+k,choragiew(hx(c),54,72),17)
glif('tak',przycisk(90,hx('3f9b4f'),0),107); glif('nie',przycisk(54,hx('6a5a7d'),0),107)
def siatka(kol,wie):
    im=Image.new('RGBA',(kol*18,wie*18)); d=ImageDraw.Draw(im)
    for r in range(wie):
        for c in range(kol): x,y=c*18,r*18; d.rectangle((x,y,x+17,y+17),fill=hx('221a2e'),outline=ZC); d.line((x+1,y+1,x+16,y+1),fill=CIEN); d.line((x+1,y+1,x+1,y+16),fill=CIEN)
    return im
glif('siatka',siatka(7,3),35); glif('siatka9',siatka(9,3),35); glif('siatka1',siatka(1,1),53)
SP={}
for i,n in enumerate((1,2,4,8,16,32,64,128,256)): SP[-n]=chr(0xE100+i); SP[n]=chr(0xE110+i)
json.dump({'providers':[{'type':'space','advances':{v:k for k,v in SP.items()}}]+PR},open(A+'font/gui.json','w',encoding='utf-8'))
VF=json.load(open(MC+'font/include/default.json'))['providers']; LINIE=[7,20,30,40,50,60,70,84,94,107,112,116]
for y in LINIE:
    ps=[{'type':'space','advances':{' ':4}}]
    for p in VF: q=dict(p); q['ascent']=p['ascent']-(y-6); ps.append(q)
    json.dump({'providers':ps},open(f'{A}font/l{y}.json','w',encoding='utf-8'))
# pomiar i podglad czcionka gry
SZ={}
for p in VF:
    im=Image.open(MC+'textures/font/'+p['file'].split('/')[-1]).convert('RGBA'); cw,ch=im.width//len(p['chars'][0]),im.height//len(p['chars'])
    for r,row in enumerate(p['chars']):
        for c,z in enumerate(row):
            if z in('\u0000',' ') or z in SZ: continue
            g=im.crop((c*cw,r*ch,c*cw+cw,r*ch+ch)); b=g.getbbox(); SZ[z]=(g,(b[2] if b else 0),p['ascent'])
sz=lambda t:sum(4 if z==' ' else SZ[z][1]+1 for z in t)
class Strona:
    def __init__(s): s.seg=[]; s.x=8; s.im=Image.new('RGBA',(176,222),(0,0,0,0)); s.idz(0); s.glif('panel',0)
    def idz(s,x):
        d=x-s.x; o=''
        for n in(256,128,64,32,16,8,4,2,1):
            if abs(d)>=n: o+=SP[n if d>0 else -n]; d-=n if d>0 else -n
        if o: s.seg.append([o,'gui','ffffff'])
        s.x=x
    def glif(s,n,x):
        s.idz(x); c,im,y=GL[n]; s.seg.append([c,'gui','ffffff']); s.im.alpha_composite(im,(x,y)); s.x+=im.width+1
    def tekst(s,t,x,y,kol,srodek=None):
        if srodek is not None: x=int(srodek-sz(t)/2)
        s.idz(x); s.seg.append([t,'l%d'%y,kol]); cx=x
        for z in t:
            if z!=' ':
                g,w,a=SZ[z]; m=Image.new('RGBA',g.size,hx(kol)+(255,)); s.im.paste(m,(cx,y+7-a),g.split()[3]); cx+=w+1
            else: cx+=4
        s.x=cx
def lam(t,w):
    o=[];l=''
    for s in t.split():
        if sz((l+' '+s).strip())<=w: l=(l+' '+s).strip()
        else: o.append(l); l=s
    return o+[l]
STR={}; IK={}
def ikona(st,ref,x,y,dz=16):
    ns,p=ref.split(':'); 
    for f in glob.glob('/home/claude/srv/mods/*.jar'):
        z=zipfile.ZipFile(f); n=f'assets/{ns}/textures/{p}.png'
        if n in z.namelist():
            i=Image.open(z.open(n)).convert('RGBA'); i=i.crop((0,0,i.width,i.width)).resize((dz,dz),Image.BOX); st.im.alpha_composite(i,(x,y)); return
    raise SystemExit('brak tekstury '+ref)
ZLOTY,JASNY,SZARY='f2c86b','ece6f5','a99fbd'
st=Strona(); st.tekst('Wybierz swoją klasę',0,7,ZLOTY,88)
for i,k in enumerate(KL): st.glif('ch_'+k,7+18*(i+1)); ikona(st,KL[k][1],8+18*(i+1),54)
st.tekst('Kliknij chorągiew, żeby poznać klasę',0,112,SZARY,88) if sz('Kliknij chorągiew, żeby poznać klasę')<168 else st.tekst('Kliknij chorągiew',0,112,SZARY,88)
STR['klasy']=st
def szczegoly(id,nazwa,ik,opis,dod):
    s=Strona(); s.tekst(nazwa,0,7,ZLOTY,88); s.glif('duza_'+id,7); ikona(s,ik,26,36)
    l=lam(opis,103); assert len(l)<=6,(id,l)
    for i,t in enumerate(l): s.tekst(t,66,LINIE[1+i],JASNY)
    s.tekst(dod,66,84,SZARY); s.glif('nie',7); s.tekst('Wstecz',0,112,JASNY,34); s.glif('tak',79); s.tekst('Wybieram!',0,112,'ffffff',124); STR[id]=s
for k,(n,i,tr,o) in KL.items(): szczegoly(k,n,i,o,'Trudność: '+['łatwa','średnia','wysoka'][tr-1])
for k,(n,i,o) in PD.items(): szczegoly(k,n,i,o,'Podklasa: '+KL[k.split('_')[0]][0])
KOLUMNY={2:[2,6],3:[1,4,7],4:[1,3,5,7]}; UKL={}
for k in KL:
    ps=[p for p in PD if p.startswith(k+'_')]; s=Strona(); s.tekst('Wybierz podklasę',0,7,ZLOTY,88); UKL[k]=dict(zip(ps,KOLUMNY[len(ps)]))
    for j,p in enumerate(ps): c=UKL[k][p]; s.glif('ch_'+p,7+18*c); ikona(s,PD[p][1],8+18*c,54)
    for j,p in enumerate(ps):
        t=SKR.get(p,PD[p][0]); y=(112 if len(ps)==2 else 107 if j%2==0 else 116); 
        s.tekst(t,0,y,JASNY,max(6+sz(t)/2,min(170-sz(t)/2,16+18*UKL[k][p])))
    STR['pod_'+k]=s
s=Strona(); s.tekst('Sklep Manianowni',0,7,ZLOTY,88); s.tekst('Kliknij towar, żeby kupić',0,20,SZARY,88); s.glif('siatka',25); s.tekst('Płacisz z portfela',0,107,JASNY,88); STR['sklep']=s
s=Strona(); s.tekst('Zwoje klasowe',0,7,ZLOTY,88); s.tekst('Trzy zwoje twojej klasy',0,20,SZARY,88); [s.glif('siatka1',43+36*i) for i in range(3)]; s.tekst('Coś za coś. Działa jeden naraz.',0,84,JASNY,88); STR['zwoje']=s
s=Strona(); s.tekst('Rozbijanie sprzętu',0,7,ZLOTY,88); s.tekst('Kliknij, co mam rozbić',0,20,SZARY,88); s.glif('siatka9',7); s.tekst('» Zaznacz sprzęt innych klas «',0,94,ZLOTY,88); s.glif('nie',7); s.tekst('Zamknij',0,112,JASNY,34); s.glif('tak',79); s.tekst('Rozbij!',0,112,'ffffff',124); STR['rozbij']=s
D={'strony':{k:v.seg for k,v in STR.items()},'klasy':{k:{'nazwa':v[0],'opis':v[3]} for k,v in KL.items()},'pod':{k:{'nazwa':v[0],'opis':v[2]} for k,v in PD.items()},'uklad':UKL}
open('kubejs/server_scripts/a_dane_gui.js','w',encoding='utf-8').write('// Generowane przez narzedzia/gui.py\nconst GUI = '+json.dumps(D,ensure_ascii=True)+'\n')
R=['// Generowane przez narzedzia/gui.py: niewidoczne w EMI ikony okien',"StartupEvents.registry('item', e => {","  e.create('ui_pusty').texture('kubejs:item/ui_pusty')"]
for k,v in list(KL.items())+list(PD.items()): R.append(f"  e.create('ui_{k}').texture('{v[1]}')")
open('kubejs/startup_scripts/ikony_gui.js','w').write('\n'.join(R)+'\n})\n')
os.makedirs('kubejs/client_scripts',exist_ok=True); open('kubejs/client_scripts/ukryj.js','w').write("// Ikony okien nie maja zasmiecac listy przedmiotow\nRecipeViewerEvents.removeEntries('item', e => e.remove(/kubejs:ui_.*/))\n")
Image.new('RGBA',(16,16),(0,0,0,0)).save(A+'textures/item/ui_pusty.png')
pod=[STR[k].im for k in('klasy','mag','wiedzmin_gryf','pod_wiedzmin','pod_mag','pod_paladyn')]
S=Image.new('RGB',(3*186+10,2*232+10),(90,110,80))
for i,im in enumerate(pod): S.paste(im,(10+(i%3)*186,10+(i//3)*232),im)
S.resize((S.width*2,S.height*2),Image.NEAREST).save('/home/claude/podglad_gui.png'); print(len(STR),'stron',len(GL),'grafik')
