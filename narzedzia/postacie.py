"""Postacie obozu (Easy NPC): generuje presety z rozmowami zaleznymi od postepu gracza (tagi). Uzycie: python3 narzedzia/postacie.py"""
import json,os,hashlib
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT='kubejs/data/manianownia/easy_npc/preset'
def snbt(o):
    if isinstance(o,dict): return '{'+','.join(f'{k}:{snbt(v)}' for k,v in o.items())+'}'
    if isinstance(o,list): return '['+','.join(snbt(x) for x in o)+']'
    if isinstance(o,Raw): return o.t
    if isinstance(o,bool): return '1b' if o else '0b'
    if isinstance(o,(int,float)): return str(o)
    return json.dumps(o,ensure_ascii=False)
class Raw:
    def __init__(s,t): s.t=t
tag=lambda t:{'Name':t,'Operation':'EXISTS','Type':'PLAYER_TAG'}
# Easy NPC umie sprawdzic tylko, ze tag JEST. Etapy ("tego jeszcze nie ma") liczy oboz.js i nadaje tag etap_<postac>_<id>.
ETAPY={}
def etap(kto,id,brak,ma=''): ETAPY.setdefault(kto,[]).append([id,brak,ma]); return [tag(f'etap_{kto}_{id}')]
def komenda(c): return {'Cmd':c,'PermLevel':2,'Type':'COMMAND'}
def do(d): return {'Cmd':d,'Type':'OPEN_NAMED_DIALOG'}
KONIEC={'Type':'CLOSE_DIALOG'}
def guzik(label,nazwa,akcje,war=()):
    g={'Actions':akcje if isinstance(akcje,list) else [akcje]}
    if war: g['Conditions']=list(war)
    return g|{'Label':label,'Name':nazwa}
def dialog(label,tekst,guziki=(),pri=-1,war=()):
    d={'Label':label,'Name':label,'Priority':pri,'Texts':[{'Text':tekst.replace('\n','\\n')}]}
    if guziki: d['Buttons']=list(guziki)
    if war: d['Conditions']=list(war)
    return d
def postac(plik,model,skin,imie,kolor,uuid,dialogi,reka=None):
    assert len({d['Label'] for d in dialogi})==len(dialogi),plik
    typ='easy_npc:'+model; it=lambda i:{'Count':Raw('1b'),'id':i} if i else {}
    d={'PresetMetadata':{'author':'Manianownia','category':'Quest','description':imie,'entityTypeId':typ,'name':imie,'variantType':skin,'version':'1.0.0'},
     'data':{'ActionData':{'ActionEventSet':{'ON_INTERACTION':[{'Type':'OPEN_DEFAULT_DIALOG'},komenda(f'/tag @initiator add npc_{plik}')]}},
      'Attributes':[{'Base':Raw('16.0d'),'Name':'minecraft:generic.follow_range'},{'Base':Raw('0.0d'),'Name':'minecraft:generic.movement_speed'},{'Base':Raw('1.0d'),'Name':'minecraft:generic.knockback_resistance'}],
      'CustomName':json.dumps({'text':imie,'color':kolor,'bold':True},ensure_ascii=False),'CustomNameVisible':Raw('1b'),
      'DialogData':{'DialogDataSet':dialogi,'Type':'STANDARD'},'EasyNPCVersion':3,'EntityAttribute':{'IsInvulnerable':Raw('1b')},
      'HandItems':[it(reka),{}],'Invulnerable':Raw('1b'),'ObjectiveData':{'ObjectiveDataSet':[{'Type':'LOOK_AT_PLAYER'},{'Type':'LOOK_AT_RESET'}]},
      'PersistenceRequired':Raw('1b'),'PresetUUID':Raw('[I;%d,%d,%d,%d]'%uuid),'SkinData':{'Name':skin},'VariantType':skin,'id':typ}}
    os.makedirs(f'{OUT}/{model}',exist_ok=True); open(f'{OUT}/{model}/{plik}.npc.snbt','w',encoding='utf-8',newline='\n').write(snbt(d)+'\n')
PA=lambda n='Bywaj': guzik('koniec',n,KONIEC)
KSIEGA=guzik('ksiega','Pokaż księgę questów',[KONIEC,komenda('/rpg ksiega @initiator')])

# ===== KAPITAN: kampania. Pierwszy niezaliczony krok wygrywa (najwyzszy priorytet). =====
U=lambda b:'ubity_'+b.replace(':','_')
BR,CT,BM,AE='block_factorys_bosses:','cataclysm:','bosses_of_mass_destruction:','aether:'
KROKI=[
 ('klasa','ma_klase','Nowa twarz! Zanim gdziekolwiek cię puszczę, muszę wiedzieć, kim jesteś.\n\nPorozmawiaj z Mirą. To ta w fioletach.'),
 ('yeti',U(BR+'yeti'),'Na śnieżnych równinach siedzi Skor, pan śniegów. Od niego zaczniemy.\n\nZbierz żelazo na zbroję, wpisz w Kompasie „yeti” i weź kogoś do pomocy. Gdy Skor skacze, turlaj się w bok.'),
 ('licz',U(BM+'lich'),'Widzisz nocą niebieskie światła? To Wieża Licza.\n\nBij nieumarłych, aż zbierzesz cztery Gwiazdy dusz, po jednej na każdy ołtarz na szczycie. W Kompasie wpisz „licz”.'),
 ('raport1','npc_akt1','AKT'),
 ('pod','ma_podklase','Licz nie żyje, a ty wciąż bijesz się jak rekrut. Czas na specjalizację.\n\nOdbierz nagrodę w księdze i idź do Miry.'),
 ('sirok',U(BR+'sandworm'),'Drugie rozdarcie jest pod pustynią. Sirok, wielki czerw.\n\nZbierz najpierw diamenty. W Kompasie wpisz „czerw” i patrz na piasek: gdy się rusza, uciekaj.'),
 ('kraken',U(BR+'kraken'),'Teraz morze. Nerakyss zatapia każdy statek na głębokim oceanie.\n\nW Kompasie wpisz „kraken”. Na pokładzie są armaty, więc ich używaj.'),
 ('piramida',U(CT+'ancient_remnant'),'Została Przeklęta Piramida. Wykop pędzlem Naszyjnik pustyni, a zbudzisz to, co tam leży.\n\nNie idź samotnie. Mówię poważnie.'),
 ('raport2','npc_akt2','AKT'),
 ('helvar',U(BR+'underworld_knight'),'Trzecie rozdarcie bije z Netheru. Zacznij od Helvara, rycerza podziemi.\n\nPo jego trzecim ciosie masz chwilę na swój.'),
 ('ashlord',U(BR+'infernal_dragon'),'Ashlord siedzi w Smoczej Wieży. Stoi u nas, na powierzchni, nie w Netherze.\n\nŁucznicy i magowie biją, gdy lata. Reszta czeka, aż wyląduje.'),
 ('potwornosc',U(CT+'netherite_monstrosity'),'Pod Netherem ktoś zbudował kuźnię dusz i machinę, która jej pilnuje.\n\nMa mnóstwo zdrowia. Zabierz jedzenie i cierpliwość.'),
 ('ignis',U(CT+'ignis'),'Został Ignis. Połóż Płonące popioły na Ołtarzu Ognia w jego arenie.\n\nZasłania się tarczą, więc atakujcie z dwóch stron.'),
 ('raport3','npc_akt3','AKT'),
 ('slider',U(AE+'slider'),'Rozdarcie sięga nieba. Zbuduj portal z jasnogłazu, wlej wodę i szukaj Brązowego lochu.\n\nSlidera ruszysz tylko kilofem.'),
 ('walkiria',U(AE+'valkyrie_queen'),'Królowa Walkirii nie walczy z byle kim. Zdobądź w Srebrnym lochu medale jej wojowniczek i wtedy ją wyzwij.'),
 ('slonce',U(AE+'sun_spirit'),'Duch słońca, Złoty loch. Zwykła broń go nie rani.\n\nOdbijaj w niego lodowe kule.'),
 ('raport4','npc_akt4','AKT'),
 ('smok',U('minecraft:ender_dragon'),'Ostatnie rozdarcie jest w Kresie, a pilnuje go Smok. Jest twardszy niż w bajkach.\n\nZniszcz kryształy, zanim zaczniesz go bić.'),
 ('straznik',U(CT+'ender_guardian'),'Smok był tylko odźwiernym. W Zrujnowanej Cytadeli czeka Strażnik Kresu.'),
 ('obsydilit',U(BM+'obsidilith'),'Na dalekich wyspach Kresu wyrósł Obsydilit. Żywy kamień.\n\nStawia kolumny. Zniszcz je, bo go chronią.'),
 ('lewiatan',U(CT+'the_leviathan'),'Został jeden. Lewiatan, w Zatopionym Mieście na dnie oceanu.\n\nPo nim rozdarcie nie ma już czym oddychać.'),
 ('raport5','npc_akt5','AKT')]
RAPORT={1:('Licz padł? Naprawdę? Przez całą noc patrzyłem, jak gasną te światła.\n\nPierwsze rozdarcie zamknięte.','Zamknięte. Co dalej?'),
 2:('Czerw, Kraken i to coś z piramidy. A ty wracasz i pytasz, czy jest coś do jedzenia.\n\nDrugie rozdarcie zamknięte.','A jest?'),
 3:('Śmierdzisz siarką. To dobrze, znaczy, że wróciłeś z piekła, a nie zostałeś.\n\nTrzecie rozdarcie zamknięte.','Było gorąco'),
 4:('Od wczoraj słońce świeci normalnie. Domyślam się, czyja to sprawka.\n\nZostało ostatnie rozdarcie.','Dokończmy to'),
 5:('Lewiatan nie żyje. Czekałem na te słowa, odkąd rozbiłem ten obóz.\n\nDziękuję. Teraz są już tylko mityczni, a oni sami przyjdą po ciebie.','Niech przyjdą')}
ROZDARCIE=guzik('swiat','Skąd te rozdarcia?',do('swiat'))
WALKA=guzik('rady','Jakaś rada na bossów?',do('rady'))
D=[]
for i,(id,t,tekst) in enumerate(KROKI):
    pri=100-i; war=etap('kapitan',id,t)
    if tekst=='AKT':
        n=int(id[-1]); x,odp=RAPORT[n]
        D.append(dialog(id,x,[guzik('raport',odp,[komenda(f'/tag @initiator add npc_akt{n}'),komenda('/playsound minecraft:ui.toast.challenge_complete player @initiator ~ ~ ~ 0.6 1'),{'Type':'CLOSE_DIALOG'}])],pri,war))
    else: D.append(dialog(id,tekst,[KSIEGA,WALKA,ROZDARCIE,PA()],pri,war))
D.append(dialog('mit','Rozdarcia zamknięte, a ty dalej przychodzisz. Dobrze.\n\nPieczęciami wzywaj bossów w mitycznej wersji. Każde zwycięstwo podnosi poprzeczkę, aż do dwunastego poziomu.',[KSIEGA,WALKA,PA()],1))
D.append(dialog('swiat','Świat pękł w pięciu miejscach naraz: tutaj, pod piaskiem i morzem, w Netherze, na niebie i w Kresie.\n\nZ każdego pęknięcia ktoś wyszedł i każdego trzeba odesłać. Stąd ten obóz. Stąd ty.',[PA('Rozumiem')]))
D.append(dialog('rady','Trzy rzeczy. Nie stój w miejscu, przewrót masz pod R. Traf bossa choć raz, bo tylko wtedy zaliczy ci się jego śmierć. I nie walcz głodny.\n\nTo wszystko. Reszta to praktyka.',[PA('Zapamiętam')]))
postac('kapitan','humanoid','KNIGHT_02','Kapitan Bogusz','#F2C86B',(1201,2044,-771,1),D)

# ===== KOWALKA: sprzet i naprawa =====
NAPRAWA=guzik('napraw','Napraw (4 żel. monety)',[KONIEC,komenda('/rpg napraw @initiator')])
DOM=guzik('dom','Znasz się na domach?',do('dom')); MAG=guzik('magazyn','Gdzie trzymać łupy?',do('magazyn'))
ST=[NAPRAWA,guzik('sklep','Pokaż towar',[KONIEC,komenda('/rpg okno_sklep @initiator')]),guzik('rozbij','Rozbij zbędny sprzęt',[KONIEC,komenda('/rpg okno_rozbij @initiator')]),DOM,MAG,PA()]
K=[dialog('zelazo','Dobrawa, kowalka. Na początek żelazo, i to dużo.\n\nZbroja twojej klasy jest lepsza od zwykłej: wpisz jej nazwę w okienku EMI po prawej, a zobaczysz recepturę.',ST,60,etap('kowalka','zelazo',U(BM+'lich'))),
 dialog('diament','Żelazo już ci nie wystarczy. Teraz diament: zbroja i broń klasy z drugiego poziomu.\n\nRunę albo klejnot włożysz w gniazdo. Zawsze to parę procent więcej.',ST,50,etap('kowalka','diament',U(CT+'ancient_remnant'))),
 dialog('netheryt','Na piekło tylko netheryt. Szukaj pradawnych szczątków nisko, koło poziomu 15.\n\nPodnieś nim zbroję klasy na stole kowalskim.',ST,40,etap('kowalka','netheryt',U(CT+'ignis'))),
 dialog('ignitium','Ignitium! W życiu nie miałam tego w rękach. Sprzęt z bossów bije teraz wszystko, co ja wykuję.\n\nAle naprawić nadal mogę.',ST,1),
 dialog('dom','Postaw łóżko pod dachem i kliknij je kluczem. Im więcej różnych mebli, tym lepszy dom i mocniejsza premia, gdy w nim odpoczniesz.\n\nKomendę też znam: /dom.',[PA('Dzięki')]),
 dialog('magazyn','Postaw skrzynie obok siebie, przyłóż Łącznik magazynu, a na nim Terminal. Wszystko widzisz w jednym oknie.\n\nTerminal bezprzewodowy otworzysz potem pod N.',[PA('Sprytne')])]
postac('kowalka','humanoid_slim','BLACKSMITH_01','Kowalka Dobrawa','#E08A4C',(1201,2044,-771,2),K,'minecraft:iron_axe')

# ===== MIRA: klasa, podklasa, drzewka =====
CZARY=guzik('czary','Jak rzucać czary?',do('czary')); DRZ=guzik('drzewka','Co z drzewkami?',do('drzewka'))
ZW=guzik('zwrot','Zwrot punktów',do('zwrot'),[tag('ma_klase')])
M=[dialog('wybor','Rozdarcie zostawiło ślad w każdym z nas. W tobie widzę siedem dróg.\n\nWybierz jedną, ale spokojnie. Tego wyboru nie cofnę.',[guzik('klasy','Pokaż mi klasy',[KONIEC,komenda('/rpg okno_klas @initiator')]),PA('Jeszcze pomyślę')],60,etap('mira','wybor','ma_klase')),
 dialog('podklasa','Śmierć Licza coś w tobie otworzyła. Czujesz to?\n\nTwoja droga właśnie się rozdziela.',[guzik('podklasy','Pokaż mi ścieżki',[KONIEC,komenda('/rpg okno_podklas @initiator')]),DRZ,PA('Jeszcze pomyślę')],50,etap('mira','podklasa','ma_podklase',U(BM+'lich'))),
 dialog('zwykly','Twój ślad rośnie. Dobrze ci idzie.\n\nW czym pomóc?',[CZARY,DRZ,ZW,PA()],1),
 dialog('czary','Weź do ręki broń swojej klasy. Obok paska przedmiotów pojawią się czary razem z klawiszami.\n\nNowych nauczysz się przy Stole wiązania zaklęć, a zwoje znajdziesz w lochach.',[PA('Rozumiem')]),
 dialog('drzewka','Naciśnij K. Masz drzewko klasy, Podróżnika, a później także podklasy.\n\nPunktów jest mniej niż umiejętności, więc wybieraj to, czym naprawdę grasz.',[PA('Rozumiem')]),
 dialog('zwrot','Wszystkie punkty wrócą do ciebie i rozdasz je od nowa. Klasa zostaje ta sama.\n\nKosztuje to pięć żelaznych monet.',[guzik('tak','Zróbmy to',[KONIEC,komenda('/rpg zwrot_platny @initiator')]),PA('Jednak nie')])]
postac('mira','humanoid_slim','MAGE_01','Mira','#C79BFF',(1201,2044,-771,3),M)
open('kubejs/server_scripts/a_dane_postaci.js','w',encoding='utf-8',newline='\n').write('// generuje narzedzia/postacie.py\nconst ETAPY_POSTACI = '+json.dumps(ETAPY)+'\nconst WERSJA_POSTACI = '+json.dumps(hashlib.md5(json.dumps([D,K,M],default=str,sort_keys=True).encode()).hexdigest()[:8])+'\n')
for x in D+K+M:
    for g in x.get('Buttons',[]):
        if len(g['Name'])>23: print('ZA DLUGI GUZIK',g['Name'],len(g['Name']))
    if len(x['Texts'][0]['Text'])>250: print('DLUGI TEKST',x['Label'],len(x['Texts'][0]['Text']))
print('postacie: 3, rozmow',len(D)+len(K)+len(M))
