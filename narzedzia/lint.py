"""Szuka martwych odwolan (budowle, biomy, tagi, przedmioty, moby) w danych paczki. Uzycie: lint.py <katalog modow> <client.jar>"""
import zipfile,glob,json,re,sys,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S,ST,B,BT=set(),set(),set(),set()
def nazwy(names,pre=''):
    for n in names:
        for rx,z in((r'worldgen/structure/(.+)\.json',S),(r'tags/worldgen/structure/(.+)\.json',ST),(r'worldgen/biome/(.+)\.json',B),(r'tags/worldgen/biome/(.+)\.json',BT)):
            m=re.fullmatch(r'(?:.*/)?data/([^/]+)/'+rx,n)
            if m: z.add(m[1]+':'+m[2])
def zipy(z):
    nazwy(z.namelist())
    for n in z.namelist():
        if n.endswith('.jar'):
            import io; zipy(zipfile.ZipFile(io.BytesIO(z.read(n))))
for j in glob.glob(sys.argv[1]+'/*.jar')+[sys.argv[2]]: zipy(zipfile.ZipFile(j))
nazwy(glob.glob('kubejs/data/**/*.json',recursive=True)); zle=0
for f in glob.glob('kubejs/data/**/tags/worldgen/**/*.json',recursive=True):
    b='/biome/' in f
    for v in json.load(open(f))['values']:
        v=v if isinstance(v,str) else v['id']; z=(BT if b else ST) if v[0]=='#' else (B if b else S)
        if v.lstrip('#') not in z: print('MARTWE',f.split('data/')[1],v); zle+=1
sys.path.insert(0,'narzedzia'); from nazwy_budowli import N
for k in N:
    if k not in S and not k.startswith('aether'): print('NAZWA bez budowli',k); zle+=1
pot=set(re.findall(r'structure: "([^"]+)"',''.join(open(f).read() for f in glob.glob('config/ftbquests/quests/chapters/*.snbt'))))
for p in pot:
    if p.lstrip('#') not in (ST if p[0]=='#' else S): print('QUEST',p); zle+=1
lv={v['id'] for f in glob.glob('kubejs/data/dungeon_difficulty/tags/worldgen/structure/level_*.json') for v in json.load(open(f))['values']}
print('bez poziomu trudnosci:',sorted(s for s in S if s.split(':')[0] in('dungeons_arise','legendary_monsters','cataclysm','block_factorys_bosses','bosses_of_mass_destruction','mowziesmobs','aquamirae','structory','witcher_rpg') and s not in lv))
print('martwych:',zle)
