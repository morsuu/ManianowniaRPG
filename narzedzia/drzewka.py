"""Generuje drzewka ManianowniaRPG (config/puffish_skills). Efekty: Skill Tree (RPG Series) i Witcher; uklad, progresja i podklasy wlasne."""
import json,os,shutil
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IK=json.load(open('narzedzia/dane/ikony.json')); OUT='config/puffish_skills'
shutil.rmtree(OUT,ignore_errors=True)
MB,ADD='multiply_base','addition'
G='minecraft:generic.'
# atrybut -> (polska nazwa, w procentach)
AT={G+'max_health':'maks. zdrowia',G+'armor':'pancerza',G+'armor_toughness':'twardości pancerza',G+'attack_damage':'obrażeń wręcz',G+'attack_speed':'szybkości ataku',G+'movement_speed':'szybkości ruchu',G+'luck':'szczęścia',G+'knockback_resistance':'odporności na odrzut',G+'safe_fall_distance':'bezpiecznej wysokości upadku',G+'oxygen_bonus':'zapasu powietrza',
'minecraft:player.block_break_speed':'szybkości kopania','minecraft:player.block_interaction_range':'zasięgu budowania','critical_strike:chance':'szansy na krytyk','critical_strike:damage':'obrażeń krytycznych',
'spell_power:arcane':'mocy arkanów','spell_power:fire':'mocy ognia','spell_power:frost':'mocy mrozu','spell_power:healing':'mocy leczenia i światła','spell_power:haste':'szybkości czarów','spell_power:critical_chance':'szansy na krytyk czarem','spell_power:critical_damage':'krytycznych obrażeń czarów',
'ranged_weapon:damage':'obrażeń dystansowych','ranged_weapon:haste':'szybkości naciągu','combat_roll:count':'dodatkowy przewrót','combat_roll:distance':'dystansu przewrotu','combat_roll:recharge':'odnawiania przewrotu','witcher_rpg:sign_intensity':'mocy znaków','witcher_rpg:adrenaline_modifier':'zysku adrenaliny'}
def opis(a,v,op):
    return f'+{round(v*100)}% {AT[a]}' if op==MB else f'+{v:g} {AT[a]}'
def item(i): return {'type':'item','data':{'item':i}}
def attr(name,ic,mods,cost=1,frame='task',extra=None,size=None):
    d={'title':name,'description':{'text':'\n'.join(opis(*m) for m in mods),'color':'green'},'icon':item(ic),'frame':frame,'cost':cost,
       'rewards':[{'type':'puffish_skills:attribute','data':{'attribute':a,'value':v,'operation':op}} for a,v,op in mods]}
    if extra: d['extra_description']={'text':extra,'color':'gray'}
    if size: d['size']=size
    return d
def spell(ids):
    return {'type':'skill_tree_rpgs:spell','data':{'containers':[{'access':'NONE','access_param':'','pool':'','slot':'','max_spell_count':0,'extra_tier_binding':0,'spell_ids':ids}]}}
def ef(i,cost=1,frame=None):
    return {'title':{'translate':f'skill.skill_tree_rpgs.{i}.title'},'description':{'skill_definition_id':i},'icon':IK[i],'frame':frame or('goal' if 'passive' in i else 'task'),'cost':cost,'rewards':[spell(['skill_tree_rpgs:'+i])]}
def wt(i,name,desc,ic,cost=1,frame='task'):
    icon=item(ic) if ':' in ic else {'type':'texture','data':{'texture':f'witcher_rpg:textures/spell/{ic}.png'}}
    return {'title':name,'description':{'text':desc,'color':'green'},'icon':icon,'frame':frame,'cost':cost,'rewards':[spell(['witcher_rpg:'+i])]}
class Tree:
    def __init__(s): s.d={};s.s={};s.n=[];s.x=[]
    def add(s,k,df,x,y,*par,root=False):
        assert k not in s.d,k; s.d[k]=df; s.s[k]={'definition':k,'x':x,'y':y}
        if root: s.s[k]['root']=True
        for p in par: assert p in s.s,p; s.n.append([p,k])
    def ex(s,*ks): s.x+=[[a,b] for i,a in enumerate(ks) for b in ks[i+1:]]
    def shift(s,dx,pre=None):
        for k in s.s: s.s[k]['x']+=dx
def triple(t,x,y,par,ids):
    r,a,b=ids; t.add(r[0],r[1],x,y,*par); t.add(a[0],a[1],x-22,y+38,r[0]); t.add(b[0],b[1],x+22,y+38,r[0]); return [a[0],b[0]]
def E3(l,tier,n): return [(f'{l}_tier_{tier}_spell_{n}_{q}',ef(f'{l}_tier_{tier}_spell_{n}_{q}')) for q in('root','modifier_1','modifier_2')]
def E1(l,tier,n): k=f'{l}_tier_{tier}_passive_{n}'; return k,ef(k)
KILL={'type':'puffish_skills:kill_entity','data':{'variables':{'xp':{'operations':[{'type':'get_dropped_experience'}]},'hp':{'operations':[{'type':'get_killed_living_entity'},{'type':'get_max_health'}]}},
 'experience':'round(min(xp, 300) + min(hp, 1200) / 20)','anti_farming_per_chunk':{'limit_per_chunk':30,'reset_after_seconds':300}}}
CATS=[]
TLA={'podroznik':'las','mag':'morze','paladyn':'zloto','kaplan':'niebo','wojownik':'pieklo','lotrzyk':'las','lucznik':'las','wiedzmin':'fiolet','mag_ogien':'pieklo','mag_mroz':'niebo','mag_arkana':'pustka'}
def tlo(c): return {'texture':'kubejs:textures/gui/tlo_%s.png'%('pustka' if c.endswith('_mit') else TLA.get(c) or TLA[c.split('_')[0]]),'width':512,'height':512,'position':'tile'}
def cat(cid,t,title,color,icon,desc,limit,expr,open_=False,start=1,bg='minecraft:textures/block/deepslate_bricks.png',xp=True,spent=None):
    p=f'{OUT}/categories/{cid}'; os.makedirs(p); CATS.append(cid)
    c={'title':{'text':title,'color':color,'bold':True},'description':{'text':desc,'color':'gray'},'icon':item(icon),'background':tlo(cid),'unlocked_by_default':open_,'starting_points':start,'exclusive_root':False}
    if spent: c['spent_points_limit']=spent
    F={'category':c,'definitions':t.d,'skills':t.s,'connections':{'normal':{'bidirectional':t.n},'exclusive':{'bidirectional':t.x}}}
    if xp: F['experience']={'experience_per_level':{'type':'expression','data':{'expression':expr}},'level_limit':limit,'sources':[KILL]}
    for k,v in F.items(): json.dump(v,open(f'{p}/{k}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
XPB,XPS,XPP='60 + level * 60','300 + level * 160','80 + level * 50'
BASE=9; SUB=10
# ---------- Podroznik (wspolne) ----------
t=Tree(); H=G+'max_health'
t.add('start',attr('Podróżnik','minecraft:compass',[(H,2,ADD)],extra='Wspólne drzewko dla każdej klasy.',size=1.15),0,0,root=True)
t.add('zdr1',attr('Krzepa','minecraft:apple',[(H,2,ADD)]),-90,40,'start'); t.add('zdr2',attr('Hart ducha','minecraft:golden_apple',[(H,4,ADD)],2),-90,85,'zdr1')
t.add('panc',attr('Gruba skóra','minecraft:leather_chestplate',[(G+'armor',2,ADD)]),-120,125,'zdr2'); t.add('odrz',attr('Mocne nogi','minecraft:anvil',[(G+'knockback_resistance',0.1,ADD)]),-60,125,'zdr2')
t.add('ruch',attr('Piechur','minecraft:leather_boots',[(G+'movement_speed',0.04,MB)]),-30,40,'start'); t.add('upad',attr('Kocie łapy','minecraft:feather',[(G+'safe_fall_distance',3,ADD)]),-30,85,'ruch')
t.add('oddech',attr('Nurek','minecraft:turtle_helmet',[(G+'oxygen_bonus',1,ADD)]),0,125,'upad')
t.add('rol1',attr('Zwinność','minecraft:rabbit_foot',[('combat_roll:recharge',0.1,MB)]),30,40,'start'); t.add('rol2',attr('Akrobata','minecraft:phantom_membrane',[('combat_roll:distance',0.5,ADD)]),30,85,'rol1')
t.add('rol3',attr('Drugi oddech','minecraft:wind_charge',[('combat_roll:count',1,ADD)],3,'challenge',size=1.15),60,125,'rol2')
t.add('kop1',attr('Górnik','minecraft:iron_pickaxe',[('minecraft:player.block_break_speed',0.08,MB)]),90,40,'start'); t.add('kop2',attr('Mistrz kilofa','minecraft:diamond_pickaxe',[('minecraft:player.block_break_speed',0.12,MB)],2),90,85,'kop1')
t.add('zasieg',attr('Budowniczy','minecraft:bricks',[('minecraft:player.block_interaction_range',1,ADD)]),120,125,'kop2'); t.add('szcz',attr('Poszukiwacz skarbów','minecraft:emerald',[(G+'luck',1,ADD)],2),0,175,'oddech','odrz','rol3')
cat('podroznik',t,'Podróżnik','gold','minecraft:compass','Przetrwanie, ruch i kopanie. Drzewko wspólne dla wszystkich klas.',10,XPP,True,1,'minecraft:textures/block/stripped_spruce_log.png')
# ---------- klasy z jedna linia ----------
def baza(L,name,ic,m1,m2,crit,themes):
    t=Tree()
    t.add('start',attr(name,ic,[m1[0]+(MB,)] if len(m1[0])==2 else [m1[0]],size=1.15),0,0,root=True)
    t.add('b1',attr(themes[0],m1[1],[m1[0]]),-45,35,'start'); t.add('b2',attr(themes[1],m2[1],[m2[0]]),45,35,'start')
    k1,d1=E1(L,1,1); k2,d2=E1(L,1,2); t.add(k1,d1,-90,70,'b1'); t.add(k2,d2,90,70,'b2')
    a=triple(t,-50,110,['b1',k1],E3(L,2,1)); b=triple(t,50,110,['b2',k2],E3(L,2,2))
    k3,d3=E1(L,2,1); k4,d4=E1(L,2,2); d3['extra_description']=d4['extra_description']={'text':'Możesz mieć tylko jedną technikę przewrotu.','color':'red'}
    t.add(k3,d3,-36,190,*a); t.add(k4,d4,36,190,*b); t.ex(k3,k4)
    t.add('szczyt',attr(themes[2],crit[1],crit[0],2,'challenge',size=1.15),0,230,k3,k4); return t
def pod(L,name,ic,p,sA,sB,b1,b2,off,deff,passives=None):
    """podklasa: pasywka, dwie trojki, wzmocnienia i jeden z dwoch szczytow"""
    t=Tree(); t.add('start',attr(name,ic,b1[0],size=1.15),0,0,root=True)
    t.add('w1',attr('Wprawa',b1[1],b1[0]),-45,35,'start'); t.add('w2',attr('Doświadczenie',b2[1],b2[0]),45,35,'start')
    if len(p)==1: t.add(p[0][0],p[0][1],0,70,'w1','w2')
    else:
        for (k,d),x in zip(p,(-22,22)): d['extra_description']={'text':'Wybierasz jedną z tych dwóch pasywek.','color':'red'}; t.add(k,d,x,70,'w1' if x<0 else 'w2')
        t.ex(*[k for k,_ in p])
    pk=[k for k,_ in p]; W=60 if len(sA)==1 else 100; ends=[]
    for i,(g,x0,w) in enumerate(((sA,-W,'w1'),(sB,W,'w2'))):
        for j,tr in enumerate(g):
            x=x0 if len(g)==1 else x0+(-26 if j==0 else 26); y=115
            if len(g)==2: x=x0+(-44 if j==0 else 44)
            ends.append(triple(t,x,y,[w]+pk,tr))
    L_=[e for g in ends[:len(ends)//2] for e in g]; R_=[e for g in ends[len(ends)//2:] for e in g]
    t.add('w3',attr('Biegłość',b1[1],b1[0]),-60,195,*L_); t.add('w4',attr('Rutyna',b2[1],b2[0]),60,195,*R_)
    for k,x,(n,i,m) in(('szczyt_a',-30,off),('szczyt_b',30,deff)): t.add(k,attr(n,i,m,3,'challenge','Wybierasz jeden z dwóch szczytów drzewka.',1.2),x,240,'w3','w4')
    t.ex('szczyt_a','szczyt_b'); return t
def mit(cid,name,ic,klas,glowne,niesm):
    t=Tree(); t.add('iskra',attr('Mityczna iskra','minecraft:nether_star',[(H,4,ADD)],0,'goal',size=1.2),0,0,root=True)
    x=ef(niesm); x['frame']='challenge'; x['size']=1.3
    a=ef(klas[0]); a['title']='Dwie ścieżki'; a['rewards']=[spell(['skill_tree_rpgs:'+k if '/' not in k else 'witcher_rpg:'+k for k in klas[1]])]; a['description']={'text':klas[2],'color':'green'}; a['frame']='challenge'; a['size']=1.3
    t.add('niesmiertelny',x,-60,60,'iskra'); t.add('dwie_sciezki',a,0,75,'iskra')
    t.add('potega',attr('Szczyt potęgi','minecraft:dragon_head',glowne,1,'challenge',size=1.3),60,60,'iskra')
    for k in('niesmiertelny','dwie_sciezki','potega'): t.d[k]['extra_description']={'text':'Wybór mityczny: możesz mieć tylko jedną.','color':'light_purple'}
    t.ex('niesmiertelny','dwie_sciezki','potega')
    cat(cid,t,'Mit: '+name,'light_purple',ic,'Mityczna pasywka. Jeden wybór z trzech.',1,'1',False,1,'minecraft:textures/block/crying_obsidian.png',xp=False)
DEF=('Niezłomny','minecraft:netherite_chestplate',[(H,0.15,MB),(G+'armor',3,ADD)])
def A(a,v,op=MB): return (a,v,op)
AD,AS='minecraft:generic.attack_damage','minecraft:generic.attack_speed'; CC,CD='critical_strike:chance','critical_strike:damage'
HL,HA,SC,SD='spell_power:healing','spell_power:haste','spell_power:critical_chance','spell_power:critical_damage'
RD,RH='ranged_weapon:damage','ranged_weapon:haste'; SG='witcher_rpg:sign_intensity'
# Mag
t=Tree(); t.add('start',attr('Mag','wizards:wand_novice',[A(HA,0.03)],size=1.15),0,0,root=True)
for L,n,x,ic in(('arcane','Arkana',-150,'wizards:wand_arcane'),('fire','Ogień',0,'wizards:wand_fire'),('frost','Mróz',150,'wizards:wand_frost')):
    b=L+'_b'; t.add(b,attr(n,ic,[A('spell_power:'+L,0.05)]),x,45,'start')
    k1,d1=E1(L,1,1);k2,d2=E1(L,1,2); t.add(k1,d1,x-50,75,b); t.add(k2,d2,x+50,75,b)
    a=triple(t,x-32,115,[b,k1],E3(L,2,1)); c=triple(t,x+32+14,115,[b,k2],E3(L,2,2))
    k3,d3=E1(L,2,1);k4,d4=E1(L,2,2); d3['extra_description']=d4['extra_description']={'text':'Możesz mieć tylko jedną technikę przewrotu z tej szkoły.','color':'red'}
    t.add(k3,d3,x-25,195,*a); t.add(k4,d4,x+35,195,*c); t.ex(k3,k4)
cat('mag',t,'Mag','aqua','wizards:staff_wizard','Trzy szkoły magii. Mieszaj albo idź w jedną, podklasa pogłębi wybraną.',BASE,XPB)
for L,cid,n,col,ic in(('fire','mag_ogien','Mag ognia','red','wizards:staff_fire'),('frost','mag_mroz','Mag mrozu','aqua','wizards:staff_frost'),('arcane','mag_arkana','Mag arkanów','light_purple','wizards:staff_arcane')):
    P='spell_power:'+L
    t=pod(L,n,ic,[E1(L,3,1),E1(L,3,2)],[E3(L,3,1),E3(L,4,1)],[E3(L,3,2),E3(L,4,2)],([A(P,0.03)],'minecraft:amethyst_shard'),([A(HA,0.03),A(SC,0.02)],'minecraft:lapis_lazuli'),('Arcymistrz','minecraft:end_crystal',[A(P,0.12),A(SD,0.15)]),('Skupienie','minecraft:enchanted_book',[A(HA,0.12),(H,4,ADD)]))
    cat(cid,t,n,col,ic,'Podklasa maga. Potężniejsze czary jednej szkoły.',SUB,XPS)
mit('mag_mit','Mag','wizards:staff_wizard',('arcane_tier_2_passive_2',['arcane_tier_2_passive_2','frost_tier_2_passive_2'],'Przewrót daje chwilę nietykalności, a następny czar rzucasz natychmiast.'),[A('spell_power:arcane',0.2),A('spell_power:fire',0.2),A('spell_power:frost',0.2),A(HA,0.1)],'rogue_tier_3_passive_1')
# klasy liniowe
KL=[('paladin','paladyn','Paladyn','yellow','paladins:iron_mace',(A(HL,0.04),'paladins:holy_wand'),(A(G+'armor',1,ADD),'paladins:iron_kite_shield'),([A(HL,0.06),A(AD,0.06)],'paladins:golden_mace'),('Modlitwa','Tarcza wiary','Przysięga'),'Tarcza drużyny i wojownik światła.',
  [('obronca','Obrońca','paladins:iron_kite_shield',1,(1,1),([(G+'armor',1,ADD),A(H,0.03)],'minecraft:shield'),([A(HL,0.03)],'minecraft:glistering_melon_slice'),('Boska potęga','minecraft:totem_of_undying',[A(HL,0.15),A(AD,0.05)])),
   ('msciciel','Mściciel','paladins:iron_claymore',2,(2,2),([A(AD,0.03)],'minecraft:golden_sword'),([A(CC,0.02),A(HL,0.02)],'minecraft:blaze_powder'),('Gniew niebios','minecraft:mace',[A(AD,0.12),A(CD,0.15)]))],
  'Oszczędza śmierć i rzuca boskim młotem: pasywki obu podklas naraz.',[A(HL,0.2),A(AD,0.15),(G+'armor',4,ADD)]),
 ('priest','kaplan','Kapłan','white','paladins:holy_staff',(A(HL,0.04),'paladins:acolyte_wand'),(A(HA,0.03),'minecraft:clock'),([A(HL,0.08),A(HA,0.04)],'paladins:holy_staff'),('Łaska','Rytm modlitwy','Powołanie'),'Leczy ekipę i pali wrogów światłem.',
  [('uzdrowiciel','Uzdrowiciel','minecraft:glistering_melon_slice',1,(1,1),([A(HL,0.04)],'minecraft:golden_apple'),([A(HA,0.03)],'minecraft:clock'),('Cud','minecraft:totem_of_undying',[A(HL,0.18),A(SC,0.05)])),
   ('inkwizytor','Inkwizytor','minecraft:blaze_rod',2,(2,2),([A(HL,0.03),A(SC,0.01)],'minecraft:glowstone_dust'),([A(SD,0.05)],'minecraft:blaze_powder'),('Wyrok','minecraft:nether_star',[A(HL,0.1),A(SC,0.08),A(SD,0.15)]))],
  'Ratujesz umierających i krążą wokół ciebie niebiańskie kule: pasywki obu podklas naraz.',[A(HL,0.25),A(HA,0.1)]),
 ('warrior','wojownik','Wojownik','red','rogues:iron_double_axe',(A(AD,0.03),'minecraft:iron_axe'),((H,2,ADD),'minecraft:iron_chestplate'),([A(AD,0.06),A(CD,0.08)],'rogues:diamond_double_axe'),('Siła','Wytrzymałość','Weteran'),'Pierwsza linia. Topory, okrzyki i furia.',
  [('gladiator','Gladiator','rogues:iron_glaive',2,(1,1),([A(AD,0.03)],'minecraft:iron_sword'),([A(CC,0.02)],'minecraft:target'),('Mistrz areny','minecraft:diamond_sword',[A(AD,0.1),A(CC,0.08)])),
   ('berserker','Berserker','rogues:golden_double_axe',1,(2,2),([A(AS,0.02),A(AD,0.02)],'minecraft:blaze_powder'),([(H,2,ADD)],'minecraft:beef'),('Krwawy szał','minecraft:netherite_axe',[A(AS,0.1),A(AD,0.08)]))],
  'Szał przy obrażeniach i fala uderzeniowa przy niskim zdrowiu: pasywki obu podklas naraz.',[A(AD,0.2),A(H,0.1)]),
 ('rogue','lotrzyk','Łotrzyk','dark_green','rogues:iron_dagger',(A(AS,0.03),'rogues:iron_dagger'),(A(CC,0.02),'minecraft:spider_eye'),([A(CD,0.1),A(G+'movement_speed',0.04)],'rogues:diamond_sickle'),('Szybkie ręce','Czułe punkty','Cień'),'Szybki, zwinny i zabójczy z zaskoczenia.',
  [('zabojca','Zabójca','rogues:diamond_dagger',1,(1,2),([A(AD,0.03)],'minecraft:iron_sword'),([A(CD,0.05)],'minecraft:fermented_spider_eye'),('Egzekutor','minecraft:wither_skeleton_skull',[A(CC,0.08),A(CD,0.2)])),
   ('traper','Traper','minecraft:tripwire_hook',2,(2,1),([A(AS,0.02),A(AD,0.02)],'minecraft:string'),([A(G+'movement_speed',0.02),A('combat_roll:recharge',0.05)],'minecraft:rabbit_foot'),('Łowca głów','minecraft:crossbow',[A(AS,0.1),A(AD,0.08)]))],
  'Oszukujesz śmierć, a unik może odnowić wszystkie umiejętności: pasywki obu podklas naraz.',[A(AD,0.15),A(AS,0.1),A(CD,0.15)]),
 ('archer','lucznik','Łucznik','green','archers:composite_longbow',(A(RD,0.03),'minecraft:arrow'),(A(RH,0.03),'minecraft:string'),([A(RD,0.06),A(CC,0.03)],'archers:royal_longbow'),('Celność','Szybki naciąg','Sokole oko'),'Walka z dystansu, pułapki i duchy natury.',
  [('snajper','Snajper','minecraft:spyglass',1,(1,2),([A(RD,0.04)],'minecraft:spectral_arrow'),([A(CD,0.05)],'minecraft:target'),('Strzał w dziesiątkę','minecraft:netherite_ingot',[A(RD,0.12),A(CD,0.15)])),
   ('bestie','Władca bestii','minecraft:bone',2,(2,1),([A(RD,0.02),A(RH,0.02)],'minecraft:feather'),([(H,2,ADD)],'minecraft:rabbit_stew'),('Alfa stada','minecraft:wolf_armor',[A(RH,0.12),A(RD,0.06)]))],
  'Naładowane strzały i odbijanie ciosów przy niskim zdrowiu: pasywki obu podklas naraz.',[A(RD,0.2),A(RH,0.1)])]
for L,cid,n,col,ic,m1,m2,crit,th,desc,subs,opm,pot in KL:
    fix=lambda m:(m[0],m[1])
    t=baza(L,n,ic,fix(m1),fix(m2),crit,th); cat(cid,t,n,col,ic,desc+' Podklasę odblokowuje kampania.',BASE,XPB)
    for sid,sn,sic,pn,(s3,s4),b1,b2,off in subs:
        t=pod(L,sn,sic,[E1(L,3,pn)],[E3(L,3,s3)],[E3(L,4,s4)],b1,b2,off,DEF); cat(f'{cid}_{sid}',t,sn,col,sic,f'Podklasa: {n}.',SUB,XPS)
    mit(f'{cid}_mit',n,ic,(f'{L}_tier_3_passive_1',[f'{L}_tier_3_passive_1',f'{L}_tier_3_passive_2'],opm),pot,'rogue_tier_3_passive_1' if L!='rogue' else 'arcane_tier_2_passive_2')
# Wiedzmin
S='spell_modifiers/'; W='witcher_rpg:'
t=Tree(); t.add('start',attr('Wiedźmin',W+'iron_witcher_sword',[A(AD,0.02),A(SG,0.02)],size=1.15),0,0,root=True)
t.add('miecz',attr('Szkolenie mieczem',W+'iron_witcher_sword',[A(AD,0.03)]),-45,35,'start'); t.add('znaki',attr('Szkolenie znaków','minecraft:amethyst_shard',[A(SG,0.05)]),45,35,'start')
t.add('sunder',wt('passives/strong_sunder_armor','Kruszenie pancerza','Ciosy mieczem mają 25% szans osłabić pancerz celu na 6 s (do 3 razy).','passives/strong_sunder_armor',frame='goal'),-90,70,'miecz')
t.add('krwaw',wt('passives/strong_crippling_strikes','Okaleczające ciosy','Ciosy mieczem mają 25% szans wywołać krwawienie na 4 s (do 5 razy).','passives/strong_crippling_strikes',frame='goal'),90,70,'znaki')
a=triple(t,-50,110,['miecz','sunder'],[('szybki',wt(S+'fast_precise_blows','Precyzyjne cięcia','+8% szansy na krytyk szybkiego ataku.','fast_attack')),('silny',wt(S+'strong_crushing_blows','Miażdżące ciosy','+20% krytycznych obrażeń silnego ataku.','strong_attack')),('rend',wt(S+'rend_heavy_swing','Ciężki zamach','Rozdarcie ma 25% szans ogłuszyć cel na 3 s.','rend'))])
b=triple(t,50,110,['znaki','krwaw'],[('igni',wt(S+'igni_combustion','Spalenie','Igni wywołuje wybuch ognia na płonących wrogach.','igni')),('aard',wt(S+'aard_far_reach','Daleki Aard','Aard sięga 4 bloki dalej.','aard')),('quen',wt(S+'quen_warding_shield','Trwały Quen','Quen działa 4 s dłużej.','quen'))])
f=wt('passives/footwork','Praca nóg','Przewrót ma 30% szans dać na 5 s 15% uniku i 20% szybkości.','passives/footwork',frame='goal'); g=wt('passives/igni_roll','Ognisty przewrót','Przewrót podpala wrogów wokół ciebie.','passives/igni_roll',frame='goal')
for x in(f,g): x['extra_description']={'text':'Możesz mieć tylko jedną technikę przewrotu.','color':'red'}
t.add('noga',f,-36,190,*a); t.add('ogien',g,36,190,*b); t.ex('noga','ogien')
t.add('szczyt',attr('Próba Traw','minecraft:brewing_stand',[A(AD,0.05),A(SG,0.08),A('witcher_rpg:adrenaline_modifier',0.1)],2,'challenge',size=1.15),0,230,'noga','ogien')
cat('wiedzmin',t,'Wiedźmin','gold',W+'iron_witcher_sword','Miecz, znaki i adrenalina. Szkołę odblokowuje kampania.',BASE,XPB)
SZ=[('wilk','Szkoła Wilka',W+'wolf_school_medallion','wolf',"Po użyciu znaku twoje ciosy przez 8 s zadają dodatkowe obrażenia (raz na 45 s).",
  [('rend2',S+'rend_devastating_slash','Druzgocące rozdarcie','+35% krytycznych obrażeń Rozdarcia.','rend'),('mm',S+'muscle_memory','Pamięć mięśni','Ciosy zwiększają szybkość ataku o 5% (do 5 razy).','fast_attack'),('res',S+'battle_trance_resolve','Determinacja','Trans bojowy zmniejsza otrzymywane obrażenia o 25% na 4 s.','battle_trance')],
  [('melt',S+'igni_melt_armor','Topiony pancerz','Igni osłabia pancerz wroga (do 5 razy).','igni'),('dom',S+'axii_domination','Dominacja','Axii działa mocniej i na dłużej.','axii'),('frost',S+'aard_frostbite','Mroźny Aard','Aard zadaje dodatkowe obrażenia mrozu i może zamrozić.','spell_modifiers/aard_frostbite')],
  ([A(AD,0.03)],W+'dark_steel_witcher_sword'),([A(SG,0.04)],'minecraft:amethyst_shard'),('Biały Wilk','minecraft:wolf_armor',[A(AD,0.08),A(SG,0.1)])),
 ('kot','Szkoła Kota',W+'cat_school_medallion','cat','Ciosy w osłabionych wrogów wyzwalają technikę Kota.',
  [('hands',S+'whirl_quick_hands','Szybkie ręce','Wir wykonuje 3 dodatkowe obroty.','whirl'),('slash',S+'whirl_precise_slasher','Precyzyjny wir','Wir ma 30% szans zadać obrażenia zależne od zdrowia celu.','whirl'),('mm',S+'muscle_memory','Pamięć mięśni','Ciosy zwiększają szybkość ataku o 5% (do 5 razy).','fast_attack')],
  [('flood','passives/flood_of_anger','Fala gniewu','Przewrót ma 10% szans dać potężny zastrzyk adrenaliny.','passives/flood_of_anger'),('leth',S+'axii_lethargy','Letarg','Axii spowalnia cel.','axii'),('yroll','passives/yrden_roll','Pułapka w biegu','Przewrót ma 20% szans zostawić krąg Yrden.','passives/yrden_roll')],
  ([A(AS,0.02),A(AD,0.01)],'minecraft:rabbit_foot'),([A(CC,0.02)],'minecraft:spider_eye'),('Taniec ostrzy','minecraft:netherite_sword',[A(AS,0.1),A(CC,0.08)])),
 ('niedzwiedz','Szkoła Niedźwiedzia',W+'bear_school_medallion','bear','Otrzymany cios zmniejsza kolejne obrażenia o 20% na 5 s (raz na 45 s).',
  [('str',S+'strength_training','Trening siłowy','Ciosy zwiększają obrażenia o 2,5% (do 5 razy).','strong_attack'),('und',S+'battle_trance_undying','Nieugięty','W transie bojowym spadek poniżej 20% zdrowia leczy połowę zdrowia (raz na 20 s).','battle_trance'),('refl',S+'witcher_reflexes_boost_a','Refleks','Wiedźmiński refleks blokuje 2 dodatkowe ciosy.','defensive_witcher_mechanics')],
  [('dis',S+'quen_discharge','Rozładowanie','Uderzenie w tarczę Quen rani atakującego.','quen'),('expl',S+'quen_exploding_shield','Wybuchowa tarcza','Trafiony Quen odrzuca wrogów.','quen_active_shield'),('shock',S+'aard_shockwave','Fala uderzeniowa','Aard ma 15% szans ogłuszyć na 3 s.','aard')],
  ([(G+'armor',1,ADD),A(H,0.02)],'minecraft:iron_chestplate'),([A(AD,0.02)],W+'dark_steel_witcher_sword'),('Furia niedźwiedzia','minecraft:honey_block',[A(AD,0.12),(H,4,ADD)])),
 ('gryf','Szkoła Gryfa',W+'griffin_school_medallion' ,'griffin','Rzucenie znaku skraca odnowienie pozostałych znaków o połowę.',
  [('pyro',S+'igni_pyromaniac','Piroman','+20% krytycznych obrażeń Igni.','igni'),('stream',S+'igni_firestreams','Strumień ognia','Igni spowalnia trafionych wrogów na 3 s.','igni_firestream'),('whirlw',S+'aard_whirlwind','Trąba powietrzna','Aard odrzuca 2x mocniej i ma +10% szansy na krytyk.','aard_sweep')],
  [('glyph',S+'yrden_supercharged_glyphs','Naładowane glify','Yrden zadaje obrażenia wrogom w kręgu.','spell_modifiers/yrden_supercharged_glyphs'),('sust',S+'yrden_sustained_glyphs','Szerokie glify','Krąg Yrden jest większy o 3 bloki.','yrden'),('bind',S+'yrden_binding_glyphs','Wiążące glify','Yrden ma 25% szans ogłuszyć nieumarłych na 3 s.','spell_modifiers/yrden_binding_glyphs')],
  ([A(SG,0.05)],'minecraft:amethyst_shard'),([A(HA,0.03)],'minecraft:clock'),('Arcymistrz znaków','minecraft:end_crystal',[A(SG,0.2),A(HA,0.08)]))]
for sid,n,ic,tech,td,g1,g2,b1,b2,off in SZ:
    mk=lambda g:[(k,wt(i,nn,dd,ii)) for k,i,nn,dd,ii in g]
    icp=ic
    t=pod('w',n,icp,[('technika',wt(f'passives/{tech}_school_technique','Technika szkoły',td,icp,frame='goal'))],[mk(g1)],[mk(g2)],b1,b2,off,DEF)
    cat('wiedzmin_'+sid,t,n,'gold',icp,'Podklasa: Wiedźmin.',SUB,XPS)
mit('wiedzmin_mit','Wiedźmin',W+'aerondight_sword',('rogue_tier_3_passive_1',['passives/footwork','passives/flood_of_anger'],'Przewrót może dać unik, szybkość i falę adrenaliny, niezależnie od reszty drzewka.'),[A(AD,0.15),A(SG,0.2),A(H,0.1)],'rogue_tier_3_passive_1')
json.dump({'version':3,'show_warnings':True,'categories':CATS},open(OUT+'/config.json','w'),indent=1)
print(len(CATS),'drzewek,',sum(len(json.load(open(f'{OUT}/categories/{c}/skills.json'))) for c in CATS),'umiejetnosci')
# test nakladania ikon
import itertools
for c in CATS:
    s=json.load(open(f'{OUT}/categories/{c}/skills.json'))
    for (a,p),(b,q) in itertools.combinations(s.items(),2):
        if abs(p['x']-q['x'])<26 and abs(p['y']-q['y'])<26: print('NACHODZI',c,a,b,p,q)
