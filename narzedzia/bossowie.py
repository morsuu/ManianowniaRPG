"""Bossowie, skalowanie i poziomy lochow. Czyta domyslne configi z narzedzia/dane/cfg, zapisuje do config/ i kubejs/data."""
import json,os,re,copy
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D='narzedzia/dane/cfg/'
rd=lambda f:open(D+f,encoding='utf-8').read()
def wr(f,s): os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'w',encoding='utf-8',newline='\n').write(s)
C,B,F,M,A,X,V='cataclysm:','bosses_of_mass_destruction:','block_factorys_bosses:','mowziesmobs:','aether:','legendary_monsters:','minecraft:'
# id: (poziom, akt, nazwa)
BOSS={M+'ferrous_wroughtnaut':(1,1,'Wroughtnaut'),M+'frostmaw':(1,1,'Frostmaw'),M+'umvuthi':(1,1,'Umvuthi'),M+'sculptor':(1,1,'Tongbi'),X+'mossy_golem':(1,1,'Mossy Golem'),X+'overgrown_colossus':(1,1,'Overgrown Colossus'),F+'yeti':(1,1,'Skor'),B+'lich':(2,1,'Night Lich'),V+'elder_guardian':(2,2,'Elder Guardian'),
X+'frostbitten_golem':(2,2,'Frostbitten Golem'),X+'dune_sentinel':(2,2,'Dune Sentinel'),X+'ancient_guardian':(2,2,'Ancient Guardian'),'aquamirae:maze_mother':(2,2,'Maze Mother'),'aquamirae:captain_cornelia':(3,2,'Kapitan Cornelia'),F+'sandworm':(3,2,'Sirok'),F+'kraken':(3,2,'Nerakyss'),B+'void_blossom':(3,2,'Void Blossom'),C+'coralssus':(3,2,'Coralssus'),C+'wadjet':(3,2,'Wadjet'),C+'kobolediator':(3,2,'Kobolediator'),C+'ancient_remnant':(3,2,'Ancient Remnant'),V+'warden':(4,3,'Warden'),
X+'warped_fungussus':(3,3,'Warped Fungussus'),X+'lava_eater':(4,3,'Lava Eater'),X+'skeletosaurus':(4,3,'Skeletosaurus'),X+'withered_abomination':(4,3,'Withered Abomination'),X+'posessed_paladin':(4,3,'Possessed Paladin'),C+'ignited_revenant':(4,3,'Ignited Revenant'),F+'underworld_knight':(4,3,'Helvar'),F+'infernal_dragon':(4,3,'Ashlord'),V+'wither':(4,3,'Wither'),B+'gauntlet':(5,3,'Nether Gauntlet'),C+'netherite_monstrosity':(5,3,'Netherite Monstrosity'),C+'the_harbinger':(5,3,'The Harbinger'),C+'ignis':(5,3,'Ignis'),
A+'slider':(4,4,'Slider'),X+'cloud_golem':(5,4,'Cumulonimbus'),A+'valkyrie_queen':(5,4,'Valkyrie Queen'),A+'sun_spirit':(6,4,'Sun Spirit'),C+'aptrgangr':(5,4,'Aptrgangr'),C+'maledictus':(6,4,'Maledictus'),C+'scylla':(6,4,'Scylla'),
X+'shulker_mimic':(6,5,'Shulker Mimic'),C+'ender_golem':(6,5,'Ender Golem'),C+'ender_guardian':(7,5,'Ender Guardian'),B+'obsidilith':(7,5,'Obsidilith'),V+'ender_dragon':(7,5,'Smok Kresu'),X+'the_obliterator':(8,5,'The Obliterator'),C+'the_leviathan':(8,5,'The Leviathan')}
wr('kubejs/data/manianownia/tags/entity_type/bossowie.json',json.dumps({'values':[{'id':k,'required':False} for k in BOSS]},indent=1))
# mniejsi bossowie: kazdy zalicza sam (dobicie). Reszta: zalicza kazdy, kto choc raz trafil
MALI={X+'mossy_golem',X+'overgrown_colossus',M+'ferrous_wroughtnaut',M+'umvuthi',M+'sculptor',V+'elder_guardian',X+'frostbitten_golem',X+'dune_sentinel',X+'ancient_guardian','aquamirae:maze_mother',C+'coralssus',C+'wadjet',C+'kobolediator',X+'warped_fungussus',X+'lava_eater',X+'skeletosaurus',X+'withered_abomination',C+'ignited_revenant',C+'aptrgangr',X+'shulker_mimic',C+'ender_golem'}
assert MALI<=set(BOSS)
json.dump({k:{'poziom':a,'akt':b,'nazwa':c,'maly':k in MALI} for k,(a,b,c) in BOSS.items()},open('narzedzia/dane/bossowie.json','w'),ensure_ascii=False,indent=0)
# ---- poziomy budowli ----
DA='dungeons_arise:'; N='nova_structures:'
LV={1:['structory:old_manor','structory:ruin_grassy','structory:jungle_ruin','structory:swamp_ruin','structory:northern_ruin','structory:dense_forest_ruin','structory:taiga_ruin_surface','structory:taiga_ruin_underground','structory:graveyard','structory:abandoned_camp','aquamirae:pirate_shelter',DA+'mushroom_village','#bettermineshafts:better_mineshafts','betterdungeons:small_dungeon','betterwitchhuts:witch_hut','betterwitchhuts:witch_circle','explorify:campsite','explorify:ruins','explorify:tavern','explorify:mausoleum','explorify:dark_forest_settlement','explorify:watchtower/plains','explorify:watchtower/savanna','explorify:watchtower/taiga','#structory:all_structory_structures','#minecraft:pillager_outpost',DA+'illager_campsite',DA+'bandit_village',DA+'lighthouse',DA+'illager_windmill',DA+'abandoned_temple',DA+'greenwood_pub',DA+'mushroom_house','#nova_structures:firewatch_tower','#nova_structures:ruin_town','witcher_rpg:oak_ruins','witcher_rpg:dark_oak_ruins','witcher_rpg:witcher_grave_cave','witcher_rpg:witcher_grave_dark_oak','cataclysm:abandoned_village'],
2:['cataclysm:desert_occupied_village','witcher_rpg:feline_witcher_hideout','witcher_rpg:griffin_witcher_hideout','witcher_rpg:ursine_witcher_hideout','witcher_rpg:wolven_witcher_hideout','betterdungeons:skeleton_dungeon','betterdungeons:spider_dungeon','betterdungeons:zombie_dungeon','betterdeserttemples:desert_temple','betterjungletemples:jungle_temple',DA+'illager_fort',DA+'illager_corsair',DA+'illager_galley',DA+'bandit_towers',DA+'mushroom_mines',DA+'jungle_tree_house',DA+'mining_complex',DA+'bathhouse',DA+'giant_mushroom','#nova_structures:creeping_crypt','#nova_structures:illager_hideout','#nova_structures:desert_ruins','#nova_structures:jungle_ruins','#nova_structures:stray_fort','#nova_structures:witch_villa','#nova_structures:badlands_miner_outpost','#nova_structures:conduit_ruin','#terralith:mage_towers','terralith:mage_complex','#terralith:underground','friendsandfoes:iceologer_cabin','friendsandfoes:illusioner_shack','friendsandfoes:illusioner_training_grounds',M+'wrought_chamber',M+'frostmaw_spawn',M+'umvuthana_grove',M+'monastery',F+'yeti_hideout',X+'mossy_temple','aquamirae:pirate_ship','aquamirae:pirate_outpost','supplementaries:galleon'],
3:[DA+'infested_temple',DA+'typhon','#betterstrongholds:better_strongholds','#betteroceanmonuments:better_ocean_monuments','friendsandfoes:citadel',DA+'keep_kayra',DA+'foundry',DA+'shiraz_palace',DA+'plague_asylum',DA+'mechanical_nest',DA+'coliseum',DA+'thornborn_towers',DA+'mining_system',DA+'monastery',DA+'aviary',DA+'kisegi_sanctuary',DA+'ceryneian_hind',DA+'scorched_mines',DA+'undead_pirate_ship','#nova_structures:illager_manor','#nova_structures:lone_citadel','#nova_structures:undead_crypt','#nova_structures:toxic_lair','#nova_structures:trident_trial_monument','#witcher_rpg:feline_hideouts','#witcher_rpg:griffin_hideouts','#witcher_rpg:ursine_hideouts','#witcher_rpg:wolven_hideouts',B+'lich_tower',B+'void_blossom',F+'sandworm_nest',F+'kraken_ship',X+'frostbitten_temple',X+'ruined_pyramid',X+'collapsed_kingdom',X+'ancient_stronghold',C+'cursed_pyramid',C+'desert_temple',C+'desert_site',C+'abandoned_temple',C+'amethyst_nest'],
4:['#betterfortresses:better_fortresses','betterdungeons:small_nether_dungeon','#nova_structures:nether_keep','#nova_structures:nether_port','#nova_structures:nether_skeleton_structures','#nova_structures:piglin_structures','#nova_structures:piglin_donjon','#nova_structures:piglin_outstation',DA+'heavenly_challenger',DA+'heavenly_conqueror',DA+'heavenly_rider',F+'dragon_tower',F+'underworld_arena',X+'warped_fungussus_nest',X+'lava_eater_spawn',X+'skeletosaurus_nest',X+'soul_fortress_remains',C+'burning_arena',C+'soul_black_smith',C+'abandoned_spire',A+'bronze_dungeon'],
5:['#nova_structures:end_castle',X+'cloudy_temple',X+'shulker_tower',X+'ancient_tower_remains',C+'ancient_factory',C+'frosted_prison',C+'acropolis',C+'ruined_citadel',B+'gauntlet_arena',A+'silver_dungeon'],
6:[C+'sunken_city',B+'obsidilith_arena',X+'space_station',A+'gold_dungeon']}
for l,v in LV.items(): wr(f'kubejs/data/dungeon_difficulty/tags/worldgen/structure/level_{l}.json',json.dumps({'values':[{'id':i,'required':False} for i in v]},indent=1))
# ---- Dungeon Difficulty ----
d=json.loads(rd('difficulty_v2.json')); at=lambda a,v,op='MULTIPLY_BASE',r=0.0:{'attribute':a,'operation':op,'randomness':r,'value':v,'offset':0.0}
HP,DM=V+'generic.max_health',V+'generic.attack_damage'
rule=lambda t,a,x:{'entity_matches':{'attitude':'ANY','type':t},'attributes':a,'experience_multiplier':x}
d['per_player_difficulty'].update(cap=6,entities=[rule('',[at(HP,.15),at(DM,.04)],0.0),rule('#manianownia:bossowie',[at(HP,.30)],0.1)])
adv=next(t for t in d['difficulty_types'] if t['name']=='adventure'); adv['entities']=[rule('',[at(DM,.15),at(V+'generic.armor',1.0,'ADDITION'),at(HP,.22,r=.1)],0.2)]
d['difficulty_types'].append({'name':'boss','allow_loot_scaling':True,'entities':[rule('',[at(DM,.05),at(HP,.25)],0.15)]})
ls=d['loot_scaling']; ls['weapons'][0]['attributes']=[at('damage',.06,r=.03),at('power',.06,r=.03)]; ls['armor'][0]['attributes']=[at(V+'generic.armor',.05),at(HP,.5,'ADDITION')]
zone=lambda n:{'zone_matches':{'structure':f'#dungeon_difficulty:level_{n}'},'difficulty':{'name':'dungeon','level':n}}
ents=[{'entity_type':k,'loot_table':k.replace(':',':entities/'),'difficulty':{'name':'boss','level':v[0]}} for k,v in BOSS.items()]
dims=[]
def dim(i,base,extra=()):
    o={'world_matches':{'dimension':i},'zones':[zone(n) for n in(6,5,4,3,2,1)]+list(extra),'zone_specifiers':[],'entities':copy.deepcopy(ents)}
    if base: o['difficulty']={'name':'adventure','level':base}
    dims.append(o)
ow=next(x for x in d['dimensions'] if x['world_matches']['dimension']==V+'overworld')
dim(V+'overworld',0,[z for z in ow['zones'] if 'level_' not in json.dumps(z)]); dim(V+'the_nether',2); dim('aether:the_aether',3); dim(V+'the_end',4)
d['dimensions']=dims; wr('config/dungeon_difficulty/difficulty_v2.json',json.dumps(d,indent=1))
# ---- statystyki bossow w modach ----
s=json.loads(rd('bosses_of_mass_destruction.json5')); s['lichConfig']['health']=400.0; s['obsidilithConfig']['health']=450.0; s['gauntletConfig']['health']=400.0; s['voidBlossomConfig']['health']=400.0; s['lichConfig']['summonMechanic']['numEntitiesKilledToDropSoulStar']=12
wr('config/bosses_of_mass_destruction.json5',json.dumps(s,indent=1))
s=rd('block_factorys_bosses-server.toml')
for k,v in(('Sandworm',400),('Yeti',300),('Dragon',550),('Knight',500)): s,n=re.subn(rf'"{k} Health" = [\d.]+',f'"{k} Health" = {v}.0',s); assert n==1
s=s.replace('Roll ability" = true','Roll ability" = false'); wr('config/block_factorys_bosses-server.toml',s)
s=rd('cataclysm-common.toml'); MUL={'ancient_remnant':1.5,'ignis':1.6,'netherite_monstrosity':1.2,'leviathan':1.8,'the_leviathan':1.8,'ender_guardian':1.4,'harbinger':1.5,'the_harbinger':1.5,'maledictus':1.4,'scylla':1.4}
o=[];sec='';use=set()
for l in s.split('\n'):
    m=re.match(r'\s*\[(mobs\.[\w.]+)\]',l)
    if m: sec=m[1].split('.')[1]
    if re.match(r'\s*health_multiplier =',l) and sec in MUL and sec not in use: l=re.sub(r'[\d.]+$',str(MUL[sec]),l); use.add(sec)
    m=re.match(r'(\s*)(damage_cap|dps_cap) = ([\d.]+)',l)
    if m and float(m[3])<100: l=f'{m[1]}{m[2]} = 45.0'
    o.append(l)
print('cataclysm:',sorted(use)); wr('config/cataclysm-common.toml','\n'.join(o))
s=rd('legendary_monsters-common.toml'); s=re.sub(r'^(\s*"?(?:Cloud Golem |MiniBoss )?Damage ?Cap"? = )[\d.]+',lambda m:m[1]+('45' if 'MiniBoss' in m[1] else '45.0'),s,flags=re.M); print(len(re.findall(r'= 45',s)),'limitow LM'); wr('config/legendary_monsters-common.toml',s)
s=rd('mowziesmobs-common.toml'); s,n=re.subn(r'(\[mobs\.(?:frostmaw|umvuthi|ferrous_wroughtnaut|sculptor)\.combat_config\](?:(?!\[mobs).)*?health_multiplier = )[\d.]+',r'\g<1>1.8',s,flags=re.S); assert n==4; wr('config/mowziesmobs-common.toml',s)
# dane dla skryptu
wr('kubejs/server_scripts/a_dane_bossow.js','// Generowane przez narzedzia/bossowie.py\nconst BOSSOWIE_DANE = '+json.dumps({k:{'poziom':a,'akt':b,'nazwa':c,'maly':k in MALI} for k,(a,b,c) in BOSS.items()},ensure_ascii=False,indent=1)+'\n')
print(len(BOSS),'bossow',sum(map(len,LV.values())),'budowli')
