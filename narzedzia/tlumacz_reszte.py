"""Polskie napisy modow: reczne (narzedzia/dane/tlumaczenia/*.txt) + skladane nazwy mebli i dachow. Uzycie: tlumacz_reszte.py <katalog modow>"""
import zipfile,glob,json,io,re,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); en={};pl={}
def go(z):
    for n in z.namelist():
        p=n.split('/')
        if len(p)==4 and p[0]=='assets' and p[2]=='lang' and p[3] in('en_us.json','pl_pl.json'):
            try: d=json.loads(z.read(n).decode('utf-8-sig'))
            except ValueError: continue
            (en if p[3][0]=='e' else pl).setdefault(p[1],{}).update({k:v for k,v in d.items() if isinstance(v,str)})
        if n.endswith('.jar'): go(zipfile.ZipFile(io.BytesIO(z.read(n))))
for j in glob.glob(sys.argv[1]+'/*.jar'): go(zipfile.ZipFile(j))
O={}; zle=0; SK={'i':'item','e':'entity','b':'block','f':'effect','a':'advancements','s':'spell'}
ALL={k:v for d in en.values() for k,v in d.items()}
znaczniki=lambda t:sorted(re.findall(r'%(?:\d\$)?[sd]|%%|\{[^}]+\}',t))
for f in sorted(glob.glob('narzedzia/dane/tlumaczenia/*.txt')):
    m=None
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='[': m=l[1:-1]; continue
        if l[0]=='=': k,v=l[1:].split('=',1)
        else:
            k,v=l.split('=',1); a,b=k.split('.',1); k=f'{SK[a]}.{m}.{b}' if a!='a' else f'advancements.{m}.{b}'
            if k not in ALL and a=='a': k='advancements.'+b
        v=v.replace('\\n','\n')
        if k not in ALL: print('BRAK KLUCZA',f.split('/')[-1],k); zle+=1; continue
        if znaczniki(ALL[k])!=znaczniki(v): print('ZNACZNIKI',k,znaczniki(ALL[k]),znaczniki(v)); zle+=1; continue
        O[k]=v
MAT={'Oak':'dąb','Spruce':'świerk','Birch':'brzoza','Jungle':'dżungla','Acacia':'akacja','Dark Oak':'ciemny dąb','Mangrove':'namorzyn','Cherry':'wiśnia','Bamboo':'bambus','Crimson':'szkarłat','Warped':'spaczenie','Pale Oak':'blady dąb','White':'biały','Orange':'pomarańczowy','Magenta':'karmazynowy','Light Blue':'jasnoniebieski','Yellow':'żółty','Lime':'jasnozielony','Pink':'różowy','Gray':'szary','Light Gray':'jasnoszary','Cyan':'błękitny','Purple':'fioletowy','Blue':'niebieski','Brown':'brązowy','Green':'zielony','Red':'czerwony','Black':'czarny','Stone':'kamień','Granite':'granit','Diorite':'dioryt','Andesite':'andezyt','Cobblestone':'bruk','Brick':'cegły','Bricks':'cegły','Blackstone':'czernit','Blackstone Brick':'czernitowe cegły','Deepslate':'łupek','Deepslate Brick':'łupkowe cegły','Deepslate Bricks':'łupkowe cegły','Deepslate Tile':'łupkowe płytki','Deepslate Tiles':'łupkowe płytki','Sandstone':'piaskowiec','Red Sandstone':'czerwony piaskowiec','Nether Brick':'netherowe cegły','Nether Bricks':'netherowe cegły','Red Nether Bricks':'czerwone netherowe cegły','End Brick':'kresowe cegły','End Stone Bricks':'kresowe cegły','Quartz':'kwarc','Prismarine':'pryzmaryn','Dark Prismarine':'ciemny pryzmaryn','Prismarine Brick':'pryzmarynowe cegły','Prismarine Bricks':'pryzmarynowe cegły','Mud Brick':'błotne cegły','Mud Bricks':'błotne cegły','Stone Brick':'kamienne cegły','Stone Bricks':'kamienne cegły','Mossy Stone':'omszały kamień','Mossy Stone Brick':'omszałe cegły','Mossy Stone Bricks':'omszałe cegły','Mossy Cobblestone':'omszały bruk','Iron':'żelazo','Golden':'złoto','Copper':'miedź','Glass':'szkło','Terracotta':'terakota','Wood':'drewno','Wooden':'drewno','Calcite':'kalcyt','Dripstone':'naciek','Metal':'metal','Dry Bamboo':'suchy bambus','Asian Red':'czerwony azjatycki','Azalea':'azalia','Flowering Azalea':'kwitnąca azalia','Base':'surowy','Crimson Stem':'szkarłatny trzon','Warped Stem':'spaczony trzon'}
for a in list(MAT):
    MAT.setdefault(a+' Planks',MAT[a]+', deski'); MAT.setdefault('Stripped '+a,MAT[a]+', okorowane'); MAT.setdefault(a+' Terracotta',MAT[a]+' terakota' ); MAT.setdefault(a+' Concrete',MAT[a]+' beton')
MAT['Terracotta']='terakota'; MAT['Concrete']='beton'
TYP={'Wardrobe':'Szafa','Modern Wardrobe':'Nowoczesna szafa','Double Wardrobe':'Podwójna szafa','Bookshelf':'Regał na książki','Cupboard Bookshelf':'Regał z szafką','Drawer':'Szuflada','Double Drawer':'Podwójna szuflada','Bookshelf Drawer':'Regał z szufladą','Lower Bookshelf Drawer':'Niski regał z szufladą','Large Drawer':'Duża szuflada','Lower Triple Drawer':'Niska komoda z trzema szufladami','Triple Drawer':'Komoda z trzema szufladami','Desk':'Biurko','Covered Desk':'Zabudowane biurko','Modern Desk':'Nowoczesne biurko','Table':'Stół','End Table':'Stolik boczny','Coffee Table':'Stolik kawowy','Glass Table':'Szklany stół','Chair':'Krzesło','Modern Chair':'Nowoczesne krzesło','Striped Chair':'Krzesło w paski','Stool':'Stołek','Counter':'Blat','Drawer Counter':'Blat z szufladą','Double Drawer Counter':'Blat z dwiema szufladami','Cupboard Counter':'Blat z szafką','Kitchen Cabinet':'Szafka kuchenna','Double Kitchen Cabinet':'Podwójna szafka kuchenna','Glass Kitchen Cabinet':'Przeszklona szafka kuchenna','Kitchen Sink':'Zlew kuchenny','Couch':'Kanapa','Chaise':'Szezlong',
'Rain Gutter':'Rynna','Rain Gutter Downspout':'Rura spustowa','Roof':'Dach','Attic Roof':'Dach poddasza','Top Roof':'Szczyt dachu','Lower Base Roof':'Niski dach','Steep Base Roof':'Stromy dach','Lower Top Roof':'Szczyt niskiego dachu','Steep Top Roof':'Szczyt stromego dachu','Striped Awning':'Markiza w paski','Roof Block':'Blok dachowy','Roof Slab':'Płyta dachowa',
'Cushion':'Poduszka','Bench':'Ławka','Corner Trim':'Listwa narożna','Cupboard':'Kredens','Dining Bench':'Ława','Fancy Bed':'Ozdobne łóżko','Nightstand':'Szafka nocna','Pillar Trim':'Listwa kolumnowa','Shelf':'Półka','Side Table':'Stolik boczny','Bowl':'Miska','Crockery Combo':'Zastawa','Cup':'Kubek','Plate':'Talerz','Medium Pot':'Średnia donica','Thick Pot':'Szeroka donica','Thin Pot':'Wąska donica','Wide Pot':'Niska donica','Kitchen Hood':'Okap kuchenny','Kitchen Hood Pipe':'Rura okapu','Oven':'Piekarnik','Berry Jam Jar':'Słoik dżemu','Stackable Book':'Książka na stos',
'Pane Window':'Okno','Four Pane Window':'Okno czterodzielne','Four Window':'Okno czterodzielne','Mosaic Glass':'Szkło mozaikowe','Mosaic Glass Pane':'Szyba mozaikowa','Curtain':'Zasłona','Shutter':'Okiennica','Parapet':'Parapet','Blinds':'Żaluzje','Louvered Shutter':'Okiennica żaluzjowa','Curtain Rod':'Karnisz','Gothic Window':'Gotyckie okno',
'Picket Fence':'Płot sztachetowy','Stockade Fence':'Palisada','Horse Fence':'Płot dla koni','Wired Fence':'Płot z drutem','Highley Gate':'Wysoka brama','Pyramid Gate':'Brama ze szczytem','Curved Gate':'Łukowa brama','Hedge':'Żywopłot','Railing Gate':'Furtka','Pillar Wall':'Mur z kolumnami','Grass Topped Wall':'Mur z trawą','Fence':'Płot',
'Bridge':'Most','Bridge Support':'Podpora mostu','Bridge Stair':'Schody mostu','Bridge Pier':'Filar mostu','Rail Bridge':'Most kolejowy','Bridge Torch':'Pochodnia mostowa','Bridge Lantern':'Latarnia mostowa',
'Whispering Door':'Drzwi szeptów','Mesh Door':'Drzwi z siatką','Swamp Door':'Bagienne drzwi','Waffle Door':'Drzwi w kratę','Shoji Door':'Drzwi shoji','Shoji Whole Door':'Pełne drzwi shoji','Barn Door':'Drzwi stodoły','Modern Door':'Nowoczesne drzwi','Barn Glassed Door':'Przeszklone drzwi stodoły','Cottage Door':'Drzwi chaty','Classic Door':'Klasyczne drzwi','Beach Door':'Plażowe drzwi','Paper Door':'Papierowe drzwi','Four Panel Door':'Drzwi czteropanelowe','Tropical Door':'Tropikalne drzwi','Glass Door':'Szklane drzwi','Mystic Door':'Mistyczne drzwi','Nether Door':'Netherowe drzwi','Stable Door':'Drzwi stajni','Stable Horse Door':'Drzwi boksu','Western Door':'Drzwi saloonu','Bark Glass Door':'Przeszklone drzwi z kory','Portcullis':'Krata','Store Door':'Drzwi sklepu','Sliding Glass Door':'Przesuwne szklane drzwi',
'Paper Lamp':'Papierowy lampion','Ceiling Fan Light':'Wentylator sufitowy z lampą','Tiki Torch':'Pochodnia tiki','Striped Lantern':'Latarnia w paski','Covered Lantern':'Osłonięta latarnia','Chain Lantern':'Latarnia na łańcuchu','Tavern Lantern':'Latarnia tawerny','Festive Lantern':'Świąteczna latarnia','Cross Lantern':'Latarnia z krzyżem','Bell Lantern':'Latarnia dzwon','Wall Lantern':'Kinkiet','Wall Lamp':'Lampa ścienna','Low Candle Holder':'Niski świecznik','Candle Holder':'Świecznik','Wall Candle Holder':'Świecznik ścienny','Double Candle Holder':'Podwójny świecznik','Triple Candle Holder':'Potrójny świecznik','Small Chandelier':'Mały żyrandol','Chandelier':'Żyrandol','Chain':'Łańcuch','Trophy':'Trofeum'}
MOB={'Bear':'niedźwiedź','Blaze':'płomyk','Creeper':'creeper','Evoker':'przywoływacz','Fox':'lis','Goat':'koza','Phantom':'fantom','Pillager':'rozbójnik','Pufferfish':'rozdymka','Salmon':'łosoś','Silverfish':'rybik','Skeleton Horse':'koń szkielet','Skeleton':'szkielet','Spider':'pająk','Tropical Fish':'ryba tropikalna','Vindicator':'obrońca','Witch':'wiedźma','Wither Skeleton':'witherowy szkielet','Wolf':'wilk'}
PRE={'Rope':'Linowy most','Balustrade':'Most z balustradą','Resizeable':'Okno segmentowe','Rectangle':'Okno prostokątne','Modern':'Nowoczesny mur','Railing':'Mur z barierką','Glazed':None,'Soul':None}
def nazwa(v):
    if v in TYP: return TYP[v]
    for p,t in PRE.items():
        if t and v.startswith(p+' '):
            r=re.sub(r' (Bridge|Window|Wall)$','',v[len(p)+1:])
            if r in MAT: return f'{t} ({MAT[r]})'
            r2=re.sub(r' Bridge Stair$','',v[len(p)+1:])
            if r2 in MAT: return f'Schody linowego mostu ({MAT[r2]})'
    w=v.split(' ')
    for i in range(1,len(w)):
        a,b=' '.join(w[:i]),' '.join(w[i:])
        if b in TYP and a in MAT: return f'{TYP[b]} ({MAT[a]})'
        if b=='Trophy' and a in MOB: return f'Trofeum ({MOB[a]})'
allpl={k for d in pl.values() for k in d}; n=r=0
for m in('mcwfurnitures','mcwroofs','handcrafted','mcwwindows','mcwfences','mcwbridges','mcwdoors','mcwlights'):
    for k,v in en[m].items():
        if k.startswith('block.') and k not in allpl:
            t=nazwa(v)
            if t: O[k]=t; n+=1
            else: r+=1
os.makedirs('kubejs/assets/manianownia_pl/lang',exist_ok=True); json.dump(O,open('kubejs/assets/manianownia_pl/lang/pl_pl.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('napisow',len(O),'w tym meble',n,'(bez tlumaczenia',r,') bledow',zle)
