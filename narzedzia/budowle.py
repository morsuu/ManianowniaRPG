"""Zageszcza budowle z questow, zeby dalo sie do nich dojsc: odstepy (config Cristel Lib) i dodatkowe biomy Terralith (tagi).
Bazy odstepow (domyslne wartosci modow) leza w narzedzia/dane/cristellib."""
import json,os,re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OD={ # zestaw: (odstep, minimum) w chunkach
'cataclysm':{'cursed_pyramid':(28,14),'acropolis':(44,24),'frosted_prison':(44,24),'burning_arena':(44,24),'sunken_city':(56,32),'ancient_factory':(80,48),'ruined_citadel':(44,22)},
'bosses_of_mass_destruction':{'lich_tower':(44,20)},
'legendary_monsters':{'ancient_stronghold':(44,22),'cloudy_temple':(56,32),'collapsed_kingdom':(64,36),'ruined_pyramid':(34,16),'frostbitten_temple':(34,20),'space_station':(70,40),'shulker_tower':(50,28)},
'dungeons_arise':{'major_structures':(36,26),'minor_structures':(40,30)},
'mowziesmobs':{'monasteries':(16,7),'frostmaw_spawns':(22,8)},
'block_factorys_bosses':{'dragon_tower':(60,24),'sandworm_nest':(24,12)},
'mr_dungeons_andtaverns':{'creeping_crypt':(60,12),'firewatch_towers':(36,14),'minecraft:woodland_mansions':(56,20)},
'terralith':{'mage':(23,12)}}
for mod,z in OD.items():
    d=json.load(open(f'narzedzia/dane/cristellib/{mod}.json'))
    for k,(a,b) in z.items():
        if k not in d: print('brak zestawu',mod,k); continue
        assert a<=d[k]['spacing'],(mod,k,d[k]); d[k]['spacing']=a; d[k]['separation']=b
    os.makedirs(f'config/cristellib/{mod}',exist_ok=True); json.dump(d,open(f'config/cristellib/{mod}/structure_placement_config.json5','w'),indent=1)
T='terralith:'
PUST=[T+x for x in('ancient_sands','desert_canyon','desert_oasis','desert_spires','lush_desert','sandstone_valley','gravel_desert','red_oasis')]
SNIEG=['minecraft:snowy_taiga','minecraft:snowy_plains']+[T+x for x in('snowy_maple_forest','snowy_shield','wintry_forest','wintry_lowlands','siberian_taiga','siberian_grove','snowy_cherry_grove','ice_marsh','alpha_islands_winter')]
CIEPLE=['minecraft:lukewarm_ocean','minecraft:deep_lukewarm_ocean',T+'deep_warm_ocean']
RUW=['minecraft:dark_forest','minecraft:old_growth_spruce_taiga','minecraft:old_growth_pine_taiga']+[T+x for x in('cloud_forest','forested_highlands','birch_taiga','shield','lush_valley')]
DZUNGLA=[T+x for x in('tropical_jungle','rocky_jungle','jungle_mountains','amethyst_rainforest')]
TG={'cataclysm:has_structure/cursed_pyramid_biomes':PUST,'cataclysm:has_structure/acropolis_biomes':CIEPLE,'cataclysm:has_structure/frosted_prison_biomes':SNIEG,
'bosses_of_mass_destruction:has_structure/lich_tower':SNIEG+['minecraft:grove','minecraft:taiga'],'block_factorys_bosses:sandworm_nest':PUST,'block_factorys_bosses:yeti_hideout':SNIEG,
'legendary_monsters:has_structure/ruined_pyramid_biomes':PUST,'legendary_monsters:has_structure/frostbitten_temple_biomes':SNIEG,'legendary_monsters:has_structure/ancient_stronghold_biomes':RUW,'legendary_monsters:has_structure/mossy_temple_biomes':DZUNGLA+['minecraft:bamboo_jungle'],
'legendary_monsters:has_structure/cloudy_temple_biomes':[T+x for x in('alpine_highlands','rocky_mountains','emerald_peaks','sakura_valley','sakura_grove','highlands','temperate_highlands','yosemite_cliffs')]}
for k,v in TG.items():
    ns,p=k.split(':'); f=f'kubejs/data/{ns}/tags/worldgen/biome/{p}.json'; os.makedirs(os.path.dirname(f),exist_ok=True); json.dump({'values':[{'id':x,'required':False} for x in v]},open(f,'w'),indent=1)
print(sum(map(len,OD.values())),'zestawow',len(TG),'tagow biomow')
