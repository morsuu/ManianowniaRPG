// ManianowniaRPG: osobisty lup z bossow, mityczne wersje i ulepszanie sprzetu
const $Skala = Java.loadClass('net.dungeon_difficulty.logic.ItemScaling')
const MAX_POZIOM = 12
const ZASIEG = 64

// co nalezy do jakiej klasy
const LUP_KLASY = {
  mag: /^wizards:|unique_staff_damage/,
  kaplan: /^paladins:.*(holy_|acolyte|priest|prior)|unique_staff_heal/,
  paladyn: /^paladins:.*(claymore|great_hammer|mace|kite_shield|paladin_armor|crusader)|unique_(claymore|hammer|mace|shield)/,
  wojownik: /^rogues:.*(double_axe|glaive|warrior|berserker)|^paladins:.*(claymore|great_hammer)|unique_(double_axe|glaive|claymore|hammer|shield)/,
  lotrzyk: /^rogues:.*(dagger|sickle|rogue_armor|assassin)|unique_(dagger|sickle)/,
  lucznik: /^archers:|unique_(longbow|heavy_crossbow|spear)/,
  wiedzmin: /^witcher_rpg:.*(sword|feline|ursine|griffin|wolven)|unique_longsword|^witcher_rpg:(aerondight|iris|ultimatum|winters_blade|azure_wrath|reach_of_the_damned)_sword/
}
// tier sprzetu dla aktu bossa
const TIER = { 1: ['tier_1', 'tier_1'], 2: ['tier_2', 'tier_1'], 3: ['tier_2', 'tier_3'], 4: ['tier_3', 'tier_4'], 5: ['tier_4', 'tier_3'] }
// bron 4. poziomu z tagu (rubin, aeternium) wymaga modow, ktorych nie mamy, wiec 4. poziom to bron z Aetheru
let BRON_AETHERU = null
const bronAetheru = () => { if (!BRON_AETHERU) BRON_AETHERU = Ingredient.of(/^(archers|rogues|paladins|wizards|witcher_rpg):aether_/).itemIds.toArray().map(x => String(x)); return BRON_AETHERU }
// epickie zestawy (Armory): premia za 2 i 4 czesci. Wiedzmin ma wlasne, arcymistrzowskie.
const ZESTAWY = { mag: ['astral_robe', 'scarlet_robe', 'glacier_robe', 'tempest_robe', 'smouldering_robe', 'rimeweave_robe'], paladyn: ['justicar_armor', 'lightbringer_armor'], kaplan: ['avatar_robe', 'absolution_robe'], wojownik: ['destroyer_armor', 'onslaught_armor'], lotrzyk: ['deathmantle_armor', 'slayer_armor'], lucznik: ['strider_armor', 'riftstalker_armor'] }
const SZANSA_ZESTAWU = { 4: 0.35, 5: 0.6 }
const epicka = k => ZESTAWY[k] ? 'armory_rpgs:' + losuj(ZESTAWY[k]) + '_' + losuj(['head', 'chest', 'legs', 'feet']) : null
const UNIKATY_WIEDZMINA = ['aerondight', 'iris', 'ultimatum', 'winters_blade', 'azure_wrath', 'reach_of_the_damned'].map(x => 'witcher_rpg:' + x + '_sword')
const unikat = k => k == 'wiedzmin' && Math.random() < 0.85 ? losuj(UNIKATY_WIEDZMINA) : sprzet(k, 'tier_5', 'weapons')
// bizuteria i relikwie: tylko to, z czego klasa korzysta (szafiry i obrona sa dla wszystkich)
const DODATKI = {
  mag: /jewelry:.*(topaz|tanzanite|_spell_|arcane|fire|frost)|relics_rpgs:.*(arcane|fire|frost|proc_crit_damage|spell|figurine_topaz|figurine_tanzanite)/,
  kaplan: /jewelry:.*(citrine|_spell_|healing)|relics_rpgs:.*(heal|spell|proc_crit_damage|figurine_citrine)/,
  paladyn: /jewelry:.*(ruby|citrine|attack|tank|healing|crit)|relics_rpgs:.*(heal|melee|attack|use_damage|physical|shield|block|figurine_citrine|figurine_ruby)/,
  wojownik: /jewelry:.*(ruby|diamond|attack|tank|dex|crit)|relics_rpgs:.*(melee|attack|use_damage|use_dex|physical|shield|block|figurine_ruby)/,
  lotrzyk: /jewelry:.*(ruby|diamond|attack|dex|crit)|relics_rpgs:.*(melee|attack|use_damage|use_dex|physical|figurine_ruby)/,
  lucznik: /jewelry:.*(jade|archer)|relics_rpgs:.*(ranged|attack_speed|use_dex|physical|figurine_jade)/,
  wiedzmin: /jewelry:.*(ruby|diamond|attack|tank|dex|crit)|relics_rpgs:.*(melee|attack|use_damage|use_dex|physical|spell_haste|figurine_ruby)/
}
const DODATKI_DLA_WSZYSTKICH = /jewelry:.*sapphire|relics_rpgs:.*(evasion$|lesser_roll|use_health|roll_damage|proc_defense|defense_danger|defense_health|figurine_sapphire)/
const dodatek = (k, tag) => { const l = zTagu(tag), w = DODATKI[k], m = l.filter(x => !w || w.test(x) || DODATKI_DLA_WSZYSTKICH.test(x)); return losuj(m.length ? m : l) }
const losuj = l => l.length ? l[Math.floor(Math.random() * l.length)] : null
const zTagu = t => Ingredient.of('#rpg_series:loot_tier/' + t).itemIds.toArray().map(x => String(x))
const klasaGracza = p => dane(p.server, p.uuid.toString()).getString('klasa')
const sprzet = (klasa, tier, rodzaj) => {
  const wz = LUP_KLASY[klasa]
  const l = (tier === 'tier_4' && rodzaj === 'weapons' ? bronAetheru() : zTagu(tier + '_' + rodzaj)).filter(x => !/broken|upgrade_crystal|diagram|ingot/.test(x))
  const moje = wz ? l.filter(x => wz.test(x)) : l
  return losuj(moje.length ? moje : [])
}
// zbroje wiedzminskie: jakosc wedlug aktu, szkola wedlug podklasy
const SZKOLY = { wilk: 'wolven', kot: 'feline', niedzwiedz: 'ursine', gryf: 'griffin' }
const JAKOSC = { 1: '', 2: 'enhanced_', 3: 'superior_', 4: 'mastercrafted_', 5: 'mastercrafted_', 6: 'grandmaster_' }
const zbrojaWiedzmina = (p, akt) => {
  const pod = dane(p.server, p.uuid.toString()).getString('pod')
  return 'witcher_rpg:' + JAKOSC[akt] + (SZKOLY[pod] || losuj(['wolven', 'feline', 'ursine', 'griffin'])) + '_' + losuj(['head', 'chest', 'legs', 'feet'])
}
const poziomuj = (st, poziom) => { if (poziom > 0) $Skala['rescale(net.minecraft.world.item.ItemStack,int)'](st, poziom); return st }
const daj = (p, id, poziom, opis) => {
  if (!id) return null
  const st = poziomuj(Item.of(id), poziom)
  p.give(st)
  p.tell(Text.of('  ◆ ').gold().append(st.hoverName).append(Text.of(poziom > 0 ? '  (poziom ' + poziom + ')' : '').aqua()).append(Text.of(opis || '').lightPurple()))
  return st
}
const lupZwoj = (p, baza) => { let z = klasaGracza(p) == '' || !szansa(p, baza) ? null : losowyZwoj(p); if (z) { p.give(Item.of('kubejs:zwoj_' + z)); p.tell(Text.of('  ◆ ' + ZW[z].nazwa).lightPurple()) } }
const lupZBossa = (p, b) => {
  const k = klasaGracza(p), t = TIER[b.akt][Math.random() < 0.65 ? 0 : 1]
  p.tell(Text.of('Twój łup: ' + b.nazwa).gold().bold())
  const bron = Math.random() < 0.45
  const id = k == 'wiedzmin' && !bron ? zbrojaWiedzmina(p, b.akt) : !bron && Math.random() < (SZANSA_ZESTAWU[b.akt] || 0) ? epicka(k) : !bron && b.akt >= 4 ? sprzet(k, 'tier_3', 'armors') : sprzet(k, t, bron ? 'weapons' : 'armors') || sprzet(k, t, bron ? 'armors' : 'weapons') || sprzet(k, 'tier_2', 'weapons')
  daj(p, id, b.poziom)
  if (szansa(p, 0.35)) daj(p, dodatek(k, (b.akt >= 5 ? 'tier_4' : b.akt >= 3 ? 'tier_3' : b.akt == 2 ? 'tier_2' : 'tier_1') + (Math.random() < 0.5 ? '_accessories' : '_relics')), 0)
  if (b.akt >= 4 && szansa(p, b.akt == 5 ? 0.25 : 0.12)) daj(p, unikat(k), b.poziom, '  UNIKAT!')
  const n = b.akt >= 3 ? 2 : 1
  p.give(Item.of('kubejs:odlamek_duszy', n))
  p.tell(Text.of('  ◆ Odłamek duszy x' + n).aqua())
  lupZwoj(p, b.maly ? 0.05 : 0.14)
}

// ---------- mityczne ----------
const MITY = {
  lich: { boss: 'bosses_of_mass_destruction:lich', nazwa: 'Mityczny Licz', hp: 1.5, dmg: 0.35 },
  paladyn: { boss: 'legendary_monsters:posessed_paladin', nazwa: 'Upadły Paladyn', hp: 1.6, dmg: 0.35 },
  ignis: { boss: 'cataclysm:ignis', nazwa: 'Ignis Nieugaszony', hp: 1.3, dmg: 0.3 },
  zwiastun: { boss: 'cataclysm:the_harbinger', nazwa: 'Mityczny Zwiastun', hp: 1.4, dmg: 0.35 },
  straznik: { boss: 'cataclysm:ender_guardian', nazwa: 'Strażnik Pustki', hp: 1.5, dmg: 0.3 },
  kolos: { boss: 'bosses_of_mass_destruction:obsidilith', nazwa: 'Obsydianowy Kolos', hp: 1.6, dmg: 0.3 }
}
const przywolaj = (level, x, y, z, id) => {
  const m = MITY[id], b = level.createEntity(m.boss)
  if (!b) return null
  b.setPosition(x, y, z)
  b.addTag('mit_' + id); b.addTag('mityczny')
  b.customName = Text.of('✦ ' + m.nazwa + ' ✦').lightPurple().bold(); b.setCustomNameVisible(true)
  b.setPersistenceRequired()
  b.spawn()
  b.modifyAttribute('minecraft:generic.max_health', 'kubejs:mit_hp', m.hp, 'add_multiplied_total')
  b.modifyAttribute('minecraft:generic.attack_damage', 'kubejs:mit_dmg', m.dmg, 'add_multiplied_total')
  b.setHealth(b.maxHealth)
  return b
}
const lupMityczny = (p, id) => {
  const k = klasaGracza(p), m = MITY[id]
  p.tell(Text.of('Mityczny łup: ' + m.nazwa).lightPurple().bold())
  const n = 1 + (Math.random() < 0.4 ? 1 : 0)
  p.give(Item.of('kubejs:esencja_mityczna', n)); p.tell(Text.of('  ◆ Mityczna esencja x' + n).lightPurple())
  if (szansa(p, 0.4)) daj(p, unikat(k), 9, '  UNIKAT!')
  else if (k == 'wiedzmin') daj(p, zbrojaWiedzmina(p, 6), 9)
  else daj(p, Math.random() < 0.6 ? epicka(k) : sprzet(k, 'tier_4', 'weapons'), 9)
  if (szansa(p, 0.35)) daj(p, dodatek(k, Math.random() < 0.5 ? 'tier_4_accessories' : 'tier_4_relics'), 0)
  lupZwoj(p, 0.4)
}

// kto trafil bossa (wlasnorecznie, czarem albo przyzwanym stworem)
const gracz = x => { if (!x) return null; if (x.isPlayer()) return x; const w = x.getOwner ? x.getOwner() : null; return w && w.isPlayer && w.isPlayer() ? w : null }
const zapiszTrafienie = (b, zrodlo) => { const g = gracz(zrodlo.actual) || gracz(zrodlo.immediate); if (g) { b.persistentData.putBoolean('hit_' + g.uuid.toString(), true); b.persistentData.putString('ostatni', g.uuid.toString()) } return g }
// Duch slonca obrywa odbitymi krysztalami, wiec trafienia nie da sie przypisac
const BEZ_TRAFIEN = ['aether:sun_spirit']
const smiercBossa = (b, wszyscy, zrodlo) => {
  const typ = String(b.type), dn = BOSSOWIE_DANE[typ]
  if (!dn || b.persistentData.getBoolean('nagrodzony')) return 0
  let mit = null
  Object.keys(MITY).forEach(k => { if (b.tags.contains('mit_' + k)) mit = k })
  const blisko = wszyscy.filter(p => !p.isSpectator() && p.distanceToSqr(b) < ZASIEG * ZASIEG)
  let trafili = blisko.filter(p => b.persistentData.getBoolean('hit_' + p.uuid.toString()))
  if (BEZ_TRAFIEN.indexOf(typ) >= 0 || trafili.length == 0) trafili = blisko
  if (trafili.length == 0) return 0
  b.persistentData.putBoolean('nagrodzony', true)
  if (mit) b.server.tell(Text.of('✦ ' + MITY[mit].nazwa + ' pokonany! ✦').lightPurple().bold())
  const ostatni = b.persistentData.getString('ostatni')
  const dobil = zrodlo && gracz(zrodlo.actual) ? gracz(zrodlo.actual).uuid.toString() : ostatni
  trafili.forEach(p => {
    if (mit) { lupMityczny(p, mit); p.addTag('mit_ubity_' + mit) } else lupZBossa(p, dn)
    // maly boss: quest zalicza tylko ten, kto dobil
    if (!dn.maly || mit || dobil === '' || dobil === p.uuid.toString()) p.addTag('ubity_' + typ.replace(':', '_'))
    else p.tell(Text.of('To mniejszy boss: quest zalicza ten, kto go dobije. Teraz twoja kolej!').gray())
  })
  return trafili.length
}
// niektore mody (Bosses'Rise) nie zglaszaja obrazen po fakcie, wiec notujemy tez sam cios
const notujCios = e => { if (BOSSOWIE_DANE[String(e.entity.type)] && !e.entity.level.isClientSide()) zapiszTrafienie(e.entity, e.source) }
EntityEvents.beforeHurt(e => notujCios(e))
EntityEvents.afterHurt(e => notujCios(e))
// doswiadczenie klas: zabojca dostaje pelne z drzewka, reszta w poblizu 60%
const podzielXp = (ofiara, zabojca) => {
  const xp = Math.round((Math.min(ofiara.maxHealth, 1200) / 20 + 5) * 0.6)
  ofiara.level.players.filter(p => !p.isSpectator() && !p.uuid.equals(zabojca.uuid) && p.distanceToSqr(ofiara) < 48 * 48).forEach(p => dajXp(p, xp))
}
const dajXp = (p, xp) => {
  const d = dane(p.server, p.uuid.toString()), k = d.getString('klasa'), l = ['podroznik']
  if (k !== '') l.push(k)
  if (d.getString('pod') !== '') l.push(k + '_' + d.getString('pod'))
  l.forEach(x => { const e = drzewko(x).getExperience(); if (e.isPresent()) e.get().addTotal(p, xp) })
}
// Bossowie z animacja smierci (Yeti, Kraken, Rycerz...) potrafia zniknac bez zdarzenia smierci: dobity i usuniety ze swiata = pokonany
NativeEvents.onEvent('net.neoforged.neoforge.event.entity.EntityLeaveLevelEvent', e => zniknalBoss(e.entity, e.level))
function zniknalBoss(b, lv) {
  if (!lv || lv.isClientSide() || !BOSSOWIE_DANE[String(b.type)] || b.persistentData.getBoolean('nagrodzony')) return
  const r = String(b.getRemovalReason())
  if ((r !== 'DISCARDED' && r !== 'KILLED') || b.health > Math.max(1, b.maxHealth * 0.01) || b.persistentData.getString('ostatni') === '') return
  const srv = lv.server, kto = lv.players
  srv.scheduleInTicks(1, () => smiercBossa(b, kto, null))
}
EntityEvents.death(e => {
  const b = e.entity
  if (b.level.isClientSide() || b.isPlayer()) return
  if (BOSSOWIE_DANE[String(b.type)]) smiercBossa(b, b.level.players, e.source)
  const z = gracz(e.source.actual)
  if (z && b.isMonster()) podzielXp(b, z)
})
// Aquamirae zostawia tym bossom domyslne 20 zdrowia
const LATKI = { 'aquamirae:captain_cornelia': [380, 10, 8], 'aquamirae:maze_mother': [180, 9, 4] }
Object.keys(LATKI).forEach(id => EntityEvents.spawned(id, e => {
  const b = e.entity, l = LATKI[id]
  if (b.getAttributeBaseValue('minecraft:generic.max_health') > 20) return
  b.setAttributeBaseValue('minecraft:generic.max_health', l[0]); b.setAttributeBaseValue('minecraft:generic.attack_damage', l[1]); b.setAttributeBaseValue('minecraft:generic.armor', l[2])
  b.setHealth(b.maxHealth)
}))

const zlamPieczec = (p, l, pos, item, id) => {
  if (String(l.dimension) == 'aether:the_aether') { p.tell(Text.of('Pieczęć nie działa w Aetherze.').red()); return 0 }
  const blisko = l.getEntities().filter(x => x.tags.contains('mityczny') && x.distanceToSqr(p) < 40000)
  if (blisko.length > 0) { p.tell(Text.of('W pobliżu walczy już mityczny boss!').red()); return 0 }
  if (!l.canSeeSky(pos.above(4))) { p.tell(Text.of('Potrzebujesz otwartego nieba i dużo miejsca.').red()); return 0 }
  if (!przywolaj(l, pos.getX() + 0.5, pos.getY() + 1.5, pos.getZ() + 0.5, id)) { p.tell(Text.of('Pieczęć milczy...').red()); return 0 }
  item.shrink(1)
  p.server.tell(Text.of('✦ ' + p.username + ' łamie pieczęć! Nadchodzi ' + MITY[id].nazwa + '! ✦').lightPurple().bold())
  return 1
}
BlockEvents.rightClicked(e => {
  const m = String(e.item.id)
  if (e.hand != 'MAIN_HAND' || !m.startsWith('kubejs:pieczec_')) return
  zlamPieczec(e.player, e.level, e.block.pos, e.item, m.replace('kubejs:pieczec_', ''))
  e.cancel()
})

// esencja: +1 poziom przedmiotu trzymanego w drugiej rece
const ulepsz = (p, esencja) => {
  const st = p.inventory.getItem(40) // wprost ze slotu: Better Combat ukrywa bron dwureczna
  if (st.empty) { p.tell(Text.of('Włóż broń albo pancerz do drugiej ręki.').red()); return 0 }
  const lv = $Skala.getScaleFactor(st)
  if (lv >= MAX_POZIOM) { p.tell(Text.of('Ten przedmiot ma już maksymalny poziom (' + MAX_POZIOM + ').').gold()); return 0 }
  $Skala['rescale(net.minecraft.world.item.ItemStack,int)'](st, lv + 1)
  if ($Skala.getScaleFactor(st) != lv + 1) { p.tell(Text.of('Tego przedmiotu nie da się ulepszyć.').red()); return 0 }
  if (esencja) esencja.shrink(1)
  p.tell(Text.of('✦ ').lightPurple().append(st.hoverName).append(Text.of(' ma teraz poziom ' + (lv + 1) + '!').lightPurple()))
  return 1
}
ItemEvents.rightClicked('kubejs:esencja_mityczna', e => { if (e.hand == 'MAIN_HAND') { ulepsz(e.player, e.item); e.cancel() } })

ServerEvents.recipes(e => {
  const pieczec = (id, srodek, rog) => e.shaped('kubejs:pieczec_' + id, ['ROR', 'OSO', 'ROR'], { O: 'kubejs:odlamek_duszy', S: srodek, R: rog })
  pieczec('lich', 'minecraft:skeleton_skull', 'minecraft:amethyst_shard')
  pieczec('paladyn', 'minecraft:totem_of_undying', 'minecraft:soul_lantern')
  pieczec('ignis', 'minecraft:magma_block', 'minecraft:blaze_rod')
  pieczec('zwiastun', 'minecraft:nether_star', 'minecraft:redstone_block')
  pieczec('straznik', 'minecraft:end_crystal', 'minecraft:ender_eye')
  pieczec('kolos', 'minecraft:dragon_breath', 'minecraft:crying_obsidian')
})

ServerEvents.commandRegistry(e => {
  const C = e.commands
  e.register(C.literal('rpgtest').requires(s => s.hasPermission(4)).executes(c => { try { return testBossow(c) } catch (err) { console.error('LUPTEST BLAD ' + err + ' ' + err.stack); return 0 } }))
})
function sprawdzZbroje() {
  let akty = Object.keys(JAKOSC), sz = Object.keys(SZKOLY), cz = ['head', 'chest', 'legs', 'feet'], n = 0
  for (let a = 0; a < akty.length; a++) for (let z = 0; z < sz.length; z++) for (let q = 0; q < 4; q++) {
    let i = 'witcher_rpg:' + JAKOSC[akty[a]] + SZKOLY[sz[z]] + '_' + cz[q]
    if (Item.of(i).empty) console.error('LUPTEST brak ' + i); else n++
  }
  console.info('LUPTEST zbroje wiedzmina ok: ' + n)
}
const testBossow = c => {
    const lv = c.source.level, s = c.source.server
    Object.keys(KLASY).forEach(id => {
      const fp = $FP.get(lv, new $GP($UUID.randomUUID(), 'T_' + id)), d = dane(s, fp.uuid.toString())
      d.putString('klasa', id)
      const w = [1, 2, 3, 4, 5].map(a => TIER[a][0]).concat(['tier_4', 'tier_5']).map(t => t + ':' + ['weapons', 'armors'].map(r => zTagu(t + '_' + r).filter(x => LUP_KLASY[id].test(x)).length).join('/'))
      console.info('LUPTEST ' + id + ' ' + w.join(' '))
      const st = poziomuj(Item.of(sprzet(id, 'tier_2', 'weapons')), 5)
      Object.keys(BOSSOWIE_DANE).forEach(b => lupZBossa(fp, BOSSOWIE_DANE[b])); Object.keys(MITY).forEach(m => lupMityczny(fp, m))
      fp.inventory.setItem(40, st); const a = $Skala.getScaleFactor(st), u = ulepsz(fp, null)
      console.info('LUPTEST2 ' + id + ' ' + st.id + ' poziom ' + a + ' -> ' + $Skala.getScaleFactor(fp.inventory.getItem(40)) + ' ok=' + u )
      s.persistentData.remove('mrpg_' + fp.uuid.toString())
    })
    sprawdzZbroje()
    Object.keys(MITY).forEach(id => { const b = przywolaj(lv, 8, 200, 8, id); console.info('MITTEST ' + id + ' ' + (b ? b.maxHealth + ' hp=' + b.health + ' dmg=' + b.getAttributeValue('minecraft:generic.attack_damage') : 'BRAK')); if (b) b.discard() })
    const fp = $FP.get(lv, new $GP($UUID.randomUUID(), 'Lowca')), $BP = Java.loadClass('net.minecraft.core.BlockPos')
    dane(s, fp.uuid.toString()).putString('klasa', 'mag'); fp.setPosition(8, 200, 8)
    const it = Item.of('kubejs:pieczec_lich'), r1 = zlamPieczec(fp, lv, new $BP(8, 250, 8), it, 'lich')
    const it2 = Item.of('kubejs:pieczec_kolos')
    const zywe = lv.getEntities().filter(x => x.tags.contains('mityczny'))
    console.info('SMIERCTEST pieczec=' + r1 + ' zostalo=' + it.count + ' zywe=' + zywe.length + ' gracze=' + lv.players.length)
    if (zywe.length > 0) { console.info('SMIERCTEST drugi_blokada=' + zlamPieczec(fp, lv, new $BP(8, 250, 8), it2, 'kolos') + ' lupow=' + smiercBossa(zywe[0], [fp], null) + ' drugi_raz=' + smiercBossa(zywe[0], [fp], null) + ' tagi=' + fp.tags + ' eq=' + fp.inventory.allItems) ; zywe[0].kill() }
    s.persistentData.remove('mrpg_' + fp.uuid.toString())
    return 1
}

// bossowie z podstawki sa za slabi na swoje akty: mnoznik zdrowia, raz na bossa
const WZMOCNIENIE = { 'minecraft:ender_dragon': 2.6, 'minecraft:wither': 1.5 }
EntityEvents.spawned(e => {
  const m = WZMOCNIENIE[String(e.entity.type)]
  if (!m || e.level.isClientSide() || e.entity.persistentData.getBoolean('wzmocniony')) return
  const b = e.entity
  b.persistentData.putBoolean('wzmocniony', true)
  b.setAttributeBaseValue('minecraft:generic.max_health', b.getAttributeBaseValue('minecraft:generic.max_health') * m)
  e.server.scheduleInTicks(3, () => { b.health = b.maxHealth })
})
