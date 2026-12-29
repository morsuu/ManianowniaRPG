// ManianowniaRPG: tytuly. Jeden zalozony naraz, kazdy daje jedna albo dwie male premie. Okno: karta postaci (P).
const $Stats = Java.loadClass('net.minecraft.stats.Stats')
const stat = (p, k) => p.server.getPlayerList().getPlayerStats(p).getValue($Stats.CUSTOM.get($Stats[k]))
const ma = t => p => p.tags.contains(t) ? 1 : 0
const ile = (p, pre) => { let n = 0; p.tags.forEach(t => { if (String(t).indexOf(pre) == 0) n++ }); return n }
const km = p => Math.floor((stat(p, 'WALK_ONE_CM') + stat(p, 'SPRINT_ONE_CM') + stat(p, 'HORSE_ONE_CM')) / 100000)
const A_ = { hp: 'minecraft:generic.max_health', panc: 'minecraft:generic.armor', tward: 'minecraft:generic.armor_toughness', atak: 'minecraft:generic.attack_damage', szyb: 'minecraft:generic.attack_speed', ruch: 'minecraft:generic.movement_speed',
  szcz: 'minecraft:generic.luck', odrz: 'minecraft:generic.knockback_resistance', ogien: 'minecraft:generic.burning_time', upadek: 'minecraft:generic.safe_fall_distance', kop: 'minecraft:player.block_break_speed', woda: 'minecraft:generic.water_movement_efficiency', czar: 'spell_power:haste', luk: 'ranged_weapon:damage' }
// atak i szybkosc dzialaja dla kazdej klasy: wrecz, luk, czary, leczenie i znaki
const GRUPY_ = { atak: ['minecraft:generic.attack_damage', 'ranged_weapon:damage', 'spell_power:fire', 'spell_power:frost', 'spell_power:arcane', 'spell_power:healing', 'witcher_rpg:sign_intensity'], szyb: ['minecraft:generic.attack_speed', 'ranged_weapon:haste', 'spell_power:haste'] }
const P_ = 'add_multiplied_base', D_ = 'add_value'
// id: nazwa, kolor, jak zdobyc, ile trzeba, licznik, premie [atrybut, ile, dzialanie], opis premii
const TYTULY = {
  nowy: { nazwa: 'Nowa Twarz', kolor: 'ECE6F5', jak: 'Poznaj kapitana Bogusza.', cel: 1, licz: ma('npc_kapitan'), p: [['szcz', 0.5, D_]], opis: '+0,5 szczęścia' },
  yeti: { nazwa: 'Lodołamacz', kolor: '9FD8F0', jak: 'Pokonaj Skora, pana śniegów.', cel: 1, licz: ma('ubity_block_factorys_bosses_yeti'), p: [['odrz', 0.1, D_], ['panc', 1, D_]], opis: '+10% odporności na odrzut, +1 pancerza' },
  licz: { nazwa: 'Pogromca Licza', kolor: '8FA8FF', jak: 'Pokonaj Nocnego Licza.', cel: 1, licz: ma('ubity_bosses_of_mass_destruction_lich'), p: [['szyb', 0.04, P_], ['hp', 1, D_]], opis: '+4% szybkości ataku i czarów, +1 HP' },
  czerw: { nazwa: 'Czerwiobójca', kolor: 'E0C080', jak: 'Pokonaj Siroka.', cel: 1, licz: ma('ubity_block_factorys_bosses_sandworm'), p: [['ruch', 0.04, P_]], opis: '+4% szybkości ruchu' },
  morze: { nazwa: 'Wilk Morski', kolor: '4FA8C8', jak: 'Pokonaj Krakena.', cel: 1, licz: ma('ubity_block_factorys_bosses_kraken'), p: [['woda', 0.5, D_], ['szcz', 1, D_]], opis: 'Szybszy ruch w wodzie, +1 szczęścia' },
  faraon: { nazwa: 'Rabuś Grobowców', kolor: 'E8B85A', jak: 'Pokonaj Pradawne Szczątki w Przeklętej Piramidzie.', cel: 1, licz: ma('ubity_cataclysm_ancient_remnant'), p: [['szcz', 1.5, D_], ['kop', 0.08, P_]], opis: '+1,5 szczęścia, +8% szybkości kopania' },
  kowal: { nazwa: 'Łamacz Maszyn', kolor: 'B07A6A', jak: 'Pokonaj Netherytową Potworność.', cel: 1, licz: ma('ubity_cataclysm_netherite_monstrosity'), p: [['tward', 2, D_]], opis: '+2 twardości pancerza' },
  ignis: { nazwa: 'Gasiciel Piekła', kolor: 'FF8A4A', jak: 'Pokonaj Ignisa.', cel: 1, licz: ma('ubity_cataclysm_ignis'), p: [['ogien', -0.6, P_], ['atak', 0.03, P_]], opis: '-60% czasu płonięcia, +3% obrażeń' },
  niebo: { nazwa: 'Zdobywca Nieba', kolor: 'FFF0A0', jak: 'Pokonaj Ducha słońca.', cel: 1, licz: ma('ubity_aether_sun_spirit'), p: [['upadek', 6, D_], ['ruch', 0.04, P_]], opis: 'Bezpieczny upadek z +6 kratek, +4% ruchu' },
  smok: { nazwa: 'Smokobójca', kolor: 'C080FF', jak: 'Pokonaj Smoka Kresu.', cel: 1, licz: ma('ubity_minecraft_ender_dragon'), p: [['atak', 0.05, P_]], opis: '+5% obrażeń' },
  final: { nazwa: 'Zamykający Rozdarcia', kolor: 'F2C86B', jak: 'Pokonaj Lewiatana i zakończ kampanię.', cel: 1, licz: ma('ubity_cataclysm_the_leviathan'), p: [['hp', 4, D_], ['atak', 0.04, P_], ['szyb', 0.04, P_]], opis: '+4 HP, +4% obrażeń oraz szybkości ataku i czarów' },
  bossy20: { nazwa: 'Kolekcjoner Głów', kolor: 'E07070', jak: 'Pokonaj 20 różnych bossów.', cel: 20, licz: p => ile(p, 'ubity_'), p: [['szyb', 0.05, P_]], opis: '+5% szybkości ataku i czarów' },
  bossy40: { nazwa: 'Kat Bossów', kolor: 'C93B3B', jak: 'Pokonaj 40 różnych bossów.', cel: 40, licz: p => ile(p, 'ubity_'), p: [['atak', 0.05, P_], ['szyb', 0.05, P_]], opis: '+5% obrażeń oraz szybkości ataku i czarów' },
  mit1: { nazwa: 'Mityczny Łowca', kolor: 'E08AFF', jak: 'Pokonaj mitycznego bossa.', cel: 1, licz: p => ile(p, 'mit_ubity_'), p: [['atak', 0.05, P_], ['szyb', 0.03, P_]], opis: '+5% obrażeń, +3% szybkości ataku i czarów' },
  mit5: { nazwa: 'Żywa Legenda', kolor: 'FF6AD5', jak: 'Pokonaj 5 różnych mitycznych bossów.', cel: 5, licz: p => ile(p, 'mit_ubity_'), p: [['hp', 6, D_], ['atak', 0.06, P_], ['szyb', 0.04, P_]], opis: '+6 HP, +6% obrażeń, +4% szybkości ataku i czarów' },
  elity: { nazwa: 'Łowca Elit', kolor: 'B23AD0', jak: 'Zabij 25 wzmocnionych potworów (★).', cel: 25, licz: p => dane(p.server, p.uuid.toString()).getInt('elity'), p: [['atak', 0.03, P_], ['panc', 1, D_]], opis: '+3% obrażeń, +1 pancerza' },
  elity2: { nazwa: 'Gwiezdny Pogromca', kolor: 'F2A0FF', jak: 'Zabij 150 wzmocnionych potworów (★).', cel: 150, licz: p => dane(p.server, p.uuid.toString()).getInt('elity'), p: [['atak', 0.05, P_], ['hp', 2, D_]], opis: '+5% obrażeń, +2 HP' },
  noc: { nazwa: 'Postrach Nocy', kolor: '7A8AB0', jak: 'Zabij 1000 potworów.', cel: 1000, licz: p => stat(p, 'MOB_KILLS'), p: [['szyb', 0.04, P_], ['hp', 1, D_]], opis: '+4% szybkości ataku i czarów, +1 HP' },
  dom3: { nazwa: 'Gospodarz', kolor: '8FC070', jak: 'Miej dom poziomu 3.', cel: 1, licz: ma('dom_3'), p: [['hp', 2, D_]], opis: '+2 HP' },
  dom5: { nazwa: 'Pan na Włościach', kolor: 'B8E070', jak: 'Miej dom poziomu 5.', cel: 1, licz: ma('dom_5'), p: [['hp', 3, D_], ['kop', 0.12, P_]], opis: '+3 HP, +12% szybkości kopania' },
  lv15: { nazwa: 'Weteran', kolor: 'C0C0D0', jak: 'Osiągnij 15 poziom postaci.', cel: 15, licz: p => { let d = dane(p.server, p.uuid.toString()); return d.getString('klasa') === '' ? 0 : poziomPostaci(p, d) }, p: [['panc', 2, D_]], opis: '+2 pancerza' },
  podroz: { nazwa: 'Obieżyświat', kolor: '70D0B0', jak: 'Przejdź 50 kilometrów.', cel: 50, licz: km, p: [['ruch', 0.05, P_]], opis: '+5% szybkości ruchu' },
  ryby: { nazwa: 'Moczykij', kolor: '60A0E0', jak: 'Złów 50 ryb.', cel: 50, licz: p => stat(p, 'FISH_CAUGHT'), p: [['szcz', 2, D_]], opis: '+2 szczęścia' },
  handel: { nazwa: 'Handlarz', kolor: '50C878', jak: 'Zawrzyj 100 transakcji z wieśniakami.', cel: 100, licz: p => stat(p, 'TRADED_WITH_VILLAGER'), p: [['szcz', 1, D_], ['ruch', 0.02, P_]], opis: '+1 szczęścia, +2% ruchu' },
  zgony: { nazwa: 'Stały Klient Nagrobków', kolor: '9A8AA0', jak: 'Zgiń 30 razy. Zdarza się.', cel: 30, licz: p => stat(p, 'DEATHS'), p: [['hp', 2, D_], ['upadek', 3, D_]], opis: '+2 HP, bezpieczny upadek z +3 kratek' }
}
const atrybuty = a => GRUPY_[a] || [A_[a]]
const usunPremieTytulu = p => Object.keys(A_).forEach(a => atrybuty(a).forEach(i => { try { p.removeAttribute(i, 'manianownia:tytul') } catch (err) {} }))
const zalozPremieTytulu = p => {
  usunPremieTytulu(p)
  let t = TYTULY[dane(p.server, p.uuid.toString()).getString('tytul')]
  if (t) t.p.forEach(x => atrybuty(x[0]).forEach(i => p.modifyAttribute(i, 'manianownia:tytul', x[1], x[2])))
}
const ustawTytul = (p, id) => {
  let d = dane(p.server, p.uuid.toString())
  if (id !== '' && !d.getBoolean('t_' + id)) { p.tell(Text.of('Tego tytułu jeszcze nie masz.').red()); return 0 }
  d.putString('tytul', id); zalozPremieTytulu(p); odswiezTytul(p); wyslijKarte(p)
  p.displayClientMessage(id === '' ? Text.of('Tytuł zdjęty.').gray() : Text.of('Tytuł: «' + TYTULY[id].nazwa + '»  ' + TYTULY[id].opis).gold(), true)
  return 1
}
const sprawdzTytuly = p => {
  let d = dane(p.server, p.uuid.toString())
  Object.keys(TYTULY).forEach(id => {
    if (d.getBoolean('t_' + id) || TYTULY[id].licz(p) < TYTULY[id].cel) return
    d.putBoolean('t_' + id, true)
    p.server.tell(Text.of('✦ ' + p.username + ' zdobywa tytuł ').gold().append(Text.of('«' + TYTULY[id].nazwa + '»').color('#' + TYTULY[id].kolor)))
    p.tell(Text.of('  Załóż go w karcie postaci (P): ' + TYTULY[id].opis).gray())
  })
}
const wyslijKarte = p => {
  let d = dane(p.server, p.uuid.toString()), kid = d.getString('klasa'), pr = [], t = zostaloDomu(p), akt = TYTULY[d.getString('tytul')]
  if (akt) pr.push('Tytuł «' + akt.nazwa + '»: ' + akt.opis)
  let zw = daneZwoju(p); if (zw !== '') pr.push(ZW[zw].nazwa + ': ' + ZW[zw].plus + ', ' + ZW[zw].minus)
  if (t > 0) pr.push('Premia domu: jeszcze ' + czasTxt(Math.ceil(t / 1200)))
  if (p.tags.contains('ultimine')) pr.push('FTB Ultimine: kupione')
  let o = { ultimine: p.tags.contains('ultimine'), naglowek: kid === '' ? '' : (d.getString('pod') === '' ? KLASY[kid].nazwa : KLASY[kid].pod[d.getString('pod')]) + ', poziom ' + poziomPostaci(p, d), aktywny: d.getString('tytul'), premie: pr,
    tytuly: Object.keys(TYTULY).map(id => { let x = TYTULY[id], m = d.getBoolean('t_' + id); return { id: id, nazwa: x.nazwa, kolor: x.kolor, jak: x.jak, bonus: x.opis, ma: m, postep: m ? '' : Math.min(x.cel, Math.floor(x.licz(p))).toFixed(0) + '/' + x.cel.toFixed(0) } }) }
  o.tytuly.sort((a, b) => (b.ma ? 1 : 0) - (a.ma ? 1 : 0))
  p.sendData('manianownia', { j: JSON.stringify(o) })
  return 1
}
PlayerEvents.tick(e => { if (e.player.tickCount % 100 == 23 && !e.player.level.isClientSide()) { sprawdzTytuly(e.player); sprawdzTowar(e.player) } })
PlayerEvents.loggedIn(e => e.server.scheduleInTicks(20, () => { zalozPremieTytulu(e.player); wyslijKarte(e.player) }))
PlayerEvents.respawned(e => e.server.scheduleInTicks(2, () => zalozPremieTytulu(e.player)))
ServerEvents.commandRegistry(e => {
  let C = e.commands, t = C.literal('tytul').executes(c => { c.source.playerOrException.tell(Text.of('Tytuły zmieniasz w karcie postaci: klawisz P, zakładka „Tytuły”.').gold()); return 1 })
  t.then(C.literal('brak').executes(c => ustawTytul(c.source.playerOrException, '')))
  Object.keys(TYTULY).forEach(id => t.then(C.literal(id).executes(c => ustawTytul(c.source.playerOrException, id))))
  e.register(t); e.register(C.literal('karta').executes(c => { let p = c.source.playerOrException; sprawdzTytuly(p); return wyslijKarte(p) }))
})
