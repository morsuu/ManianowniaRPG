import json,os,hashlib,shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V=lambda n:set(json.load(open(f'narzedzia/dane/zrzut_{n}.json'))['v'])
ITEMS=V('item')|{'kubejs:klucz_domu'}; STR=V('structure'); ENT=V('entity'); BIO=V('biome'); BOSS=json.load(open('narzedzia/dane/bossowie.json')); BLAD=[]
OUT='config/ftbquests/quests'; LANG={}; GR=[]; CH=[]; WSZ={}
def hid(s): return ('%016X'%(int(hashlib.sha256(s.encode()).hexdigest()[:16],16)&0x7FFFFFFFFFFFFFFF|0x1000000000000000))
def it(i,n=1):
    if i not in ITEMS: BLAD.append('przedmiot '+i)
    return {'id':i,'count':n}
# --- zadania
def I(i,n=1,zuzyj=False,nazwa=None):
    t={'type':'item','item':it(i),'count':n}
    if zuzyj: t['consume_items']=True
    return (t,nazwa)
def K(e,n=1,nazwa=None):
    if e not in ENT: BLAD.append('mob '+e)
    return ({'type':'kill','entity':e,'value':n},nazwa)
def S(s,nazwa=None):
    if s[0]!='#' and s not in STR: BLAD.append('budowla '+s)
    return ({'type':'structure','structure':s},nazwa)
def BM(b,nazwa=None):
    if b[0]!='#' and b not in BIO: BLAD.append('biom '+b)
    return ({'type':'biome','biome':b},nazwa)
def D(d,nazwa=None): return ({'type':'dimension','dimension':d},nazwa)
def T(tag,nazwa,ikona=None):
    t={'type':'gamestage','stage':tag}
    if ikona: t['icon']=it(ikona)
    return (t,nazwa)
def C(nazwa='Rozumiem!'): return ({'type':'checkmark'},nazwa)
def B(b,ikona='minecraft:wither_skeleton_skull'):
    if b not in BOSS: BLAD.append('boss '+b)
    return T('ubity_'+b.replace(':','_'),'Pokonaj: '+BOSS[b]['nazwa'],ikona)
# --- nagrody
def r(i,n=1): return ({'type':'item','item':it(i),'count':n},None)
def xp(n): return ({'type':'xp','xp':n},None)
def cmd(c,nazwa,ikona): return ({'type':'command','command':c,'permission_level':2,'silent':True,'icon':it(ikona)},nazwa)
def mon(m=0,z=0,g=0,e=0): return [r('lightmanscurrency:coin_'+k,n) for k,n in(('copper',m),('iron',z),('gold',g),('emerald',e)) if n]
def group(k,t): GR.append({'id':hid('g'+k)}); LANG[f'chapter_group.{hid("g"+k)}.title']=t; return hid('g'+k)
class Ch:
    def __init__(s,key,title,icon,grp,sub=''):
        s.key=key; s.id=hid('c'+key); s.icon=icon; s.g=grp; s.qs=[]; s.o={}; CH.append(s); LANG[f'chapter.{s.id}.title']=title
        if sub: LANG[f'chapter.{s.id}.chapter_subtitle']=[sub]
    def q(s,k,title,icon,tasks,desc,rew=(),dep=(),main=False,opt=False,rep=False,sub=None,pos=None,team=False):
        assert k not in WSZ,k; i=hid('q'+k); WSZ[k]=i; tasks=tasks if isinstance(tasks,list) else [tasks]; dep=[dep] if isinstance(dep,str) else list(dep)
        rr=[]
        for x in rew: rr+= x if isinstance(x,list) else [x]
        o={'id':i,'icon':it(icon),'tasks':[],'rewards':[]}
        for n,(t,nm) in enumerate(tasks):
            t=dict(t); t['id']=hid(f't{k}{n}'); o['tasks'].append(t)
            if nm: LANG[f'task.{t["id"]}.title']=nm
        for n,(t,nm) in enumerate(rr):
            t=dict(t); t['id']=hid(f'r{k}{n}'); o['rewards'].append(t)
            if team: t['team_reward']=True
            if nm: LANG[f'reward.{t["id"]}.title']=nm
        if main: o['shape']='gear'; o['size']=1.6
        if opt: o['optional']=True
        if rep: o['can_repeat']=True
        LANG[f'quest.{i}.title']=title; LANG[f'quest.{i}.quest_desc']=desc.split('\n')
        if sub: LANG[f'quest.{i}.quest_subtitle']=sub
        s.qs.append(k); s.o[k]=(o,dep,pos)
    def build(s,idx):
        dep={k:[d for d in v[1] if d in s.o] for k,v in s.o.items()}; depth={}
        def dp(k): 
            if k not in depth: depth[k]=1+max([dp(d) for d in dep[k]],default=-1)
            return depth[k]
        for k in s.qs: dp(k)
        # wiersze: glowna os na 0, reszta naprzemiennie nad i pod, blisko rodzica
        zaj=set(); qs=[]
        Y={}
        for k in sorted(s.qs,key=lambda k:(depth[k],0 if s.o[k][0].get('size') else 1,s.qs.index(k))):
            o,_,pos=s.o[k]
            if pos: x,y=pos
            else:
                x=depth[k]*2.2; py=[Y[d] for d in dep[k]]; c=0 if o.get('size') else (sum(py)/len(py) if py else 0); n=0
                while True:
                    y=round((c+((n+1)//2)*1.5*(1 if n%2 else -1))*2)/2
                    if all(abs(y-b)>=1.5 or a!=x for a,b in zaj): break
                    n+=1
            zaj.add((x,y)); Y[k]=y; o=dict(o,x=float(x),y=float(y))
            d=s.o[k][1]
            for z in d:
                if z not in WSZ: BLAD.append(f'zaleznosc {k}->{z}')
            if d: o['dependencies']=[WSZ.get(z,'0') for z in d]
            qs.append(o)
        return {'id':s.id,'filename':s.key,'group':s.g,'order_index':idx,'icon':it(s.icon),'default_quest_shape':'','default_hide_dependency_lines':False,'quests':qs,'quest_links':[]}
def snbt(o,ind=0):
    p='\t'*ind; n='\t'*(ind+1)
    if isinstance(o,dict): return '{\n'+''.join(f'{n}{k if k.replace("_","").isalnum() else json.dumps(k,ensure_ascii=False)}: {snbt(v,ind+1)}\n' for k,v in o.items())+p+'}'
    if isinstance(o,list): return '[]' if not o else '[\n'+''.join(f'{n}{snbt(v,ind+1)}\n' for v in o)+p+']'
    if isinstance(o,bool): return 'true' if o else 'false'
    if isinstance(o,float): return f'{o}d'
    if isinstance(o,int): return str(o)
    return json.dumps(o,ensure_ascii=False)
def zapisz():
    if BLAD: print('BLEDY:',sorted(set(BLAD))); raise SystemExit(1)
    shutil.rmtree('config/ftbquests',ignore_errors=True); os.makedirs(OUT+'/chapters'); os.makedirs(OUT+'/lang')
    w=lambda f,o:open(f'{OUT}/{f}','w',encoding='utf-8',newline='\n').write(snbt(o)+'\n')
    w('data.snbt',{'version':13,'default_reward_team':False,'default_consume_items':False,'default_autoclaim_rewards':'disabled','default_quest_shape':'circle','default_quest_disable_jei':False,'emergency_items_cooldown':300,'drop_loot_crates':False,'disable_gui':False,'grid_scale':0.5,'pause_game':False,'lock_message':'','progression_mode':'flexible','detection_delay':20})
    w('chapter_groups.snbt',{'chapter_groups':GR})
    for i,c in enumerate(CH): w(f'chapters/{c.key}.snbt',c.build(i))
    for l in('en_us','pl_pl'): w(f'lang/{l}.snbt',LANG)
    print(len(CH),'rozdzialow',len(WSZ),'questow',sum(len(v[0]['rewards']) for c in CH for v in c.o.values()),'nagrod')
