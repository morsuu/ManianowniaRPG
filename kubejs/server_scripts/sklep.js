// ManianowniaRPG: /sklep. Cena w miedziakach; raz = kupujesz jeden raz na zawsze; od = tag wymagany do zakupu
// akty: po bossie zamykajacym akt sklep dostaje nowy towar (osobno dla kazdego gracza)
const KONCE_AKTOW = ['', 'ubity_bosses_of_mass_destruction_lich', 'ubity_cataclysm_ancient_remnant', 'ubity_cataclysm_ignis', 'ubity_aether_sun_spirit', 'ubity_cataclysm_the_leviathan']
const NAZWY_BOSSOW_AKTU = ['', 'Nocnym Liczu', 'Pradawnych Szczątkach', 'Ignisie', 'Duchu słońca', 'Lewiatanie']
const otwarte = (p, t) => !t.akt || p.tags.contains(KONCE_AKTOW[t.akt])
const prosty = (id, ile) => p => p.give(Item.of(id, ile || 1))
const TOWARY = [
  { ikona: 'minecraft:diamond_pickaxe', nazwa: 'FTB Ultimine (na zawsze)', cena: 300, raz: 'ultimine', opis: ['Trzymaj ` (klawisz nad Tabem) i kop:', 'cała żyła, drzewo albo pole naraz.', 'Kopanie wielu bloków męczy (głód).'], daj: p => { p.addTag('ultimine'); wyslijKarte(p) } },
  { ikona: 'minecraft:experience_bottle', nazwa: 'Zwrot punktów umiejętności', cena: 50, opis: ['Wszystkie punkty z drzewek wracają.'], daj: p => zwrotPunktow(p) },
  { ikona: 'runes:arcane_stone', nazwa: 'Pakiet run', cena: 20, opis: ['Po 16 z każdej podstawowej.'], daj: p => ['arcane', 'fire', 'frost', 'healing'].forEach(x => p.give(Item.of('runes:' + x + '_stone', 16))) },
  { ikona: 'minecraft:spectral_arrow', nazwa: 'Kołczan strzał', cena: 20, opis: ['64 zwykłe i 16 widmowych.'], daj: p => { p.give(Item.of('minecraft:arrow', 64)); p.give(Item.of('minecraft:spectral_arrow', 16)) } },
  { ikona: 'minecraft:golden_apple', nazwa: '4 złote jabłka', cena: 40, opis: ['Na trudną walkę.'], daj: p => p.give(Item.of('minecraft:golden_apple', 4)) },
  { ikona: 'minecraft:enchanted_book', nazwa: 'Zakuta wiedza', cena: 50, opis: ['32 butelki doświadczenia.'], daj: p => p.give(Item.of('minecraft:experience_bottle', 32)) },
  { ikona: 'jewelry:sapphire', nazwa: 'Trzy klejnoty', cena: 100, opis: ['Rubin, szafir i topaz.'], daj: p => ['ruby', 'sapphire', 'topaz'].forEach(x => p.give(Item.of('jewelry:' + x))) },
  { ikona: 'minecraft:totem_of_undying', nazwa: 'Totem nieśmiertelności', cena: 200, akt: 1, opis: ['Drogo, ale śmierć kosztuje więcej.'], daj: p => p.give(Item.of('minecraft:totem_of_undying')) },
  { ikona: 'minecraft:netherite_ingot', nazwa: 'Sztabka netherytu', cena: 400, akt: 2, opis: ['Dla tych, którzy nie znoszą kopania.'], daj: p => p.give(Item.of('minecraft:netherite_ingot')) },
  { ikona: 'kubejs:odlamek_duszy', nazwa: '2 odłamki duszy', cena: 300, akt: 1, opis: ['Skrót do pieczęci dla bogatych.'], daj: p => p.give(Item.of('kubejs:odlamek_duszy', 2)) },
  { ikona: 'kubejs:esencja_mityczna', nazwa: 'Mityczna esencja', cena: 3000, akt: 5, opis: ['Dla bardzo bogatych.'], daj: prosty('kubejs:esencja_mityczna') },
  { ikona: 'minecraft:writable_book', nazwa: 'Zwoje klasowe', cena: 200, akt: 1, opis: ['Coś za coś: premia i kara.', 'Pokazuje 3 zwoje twojej klasy.'], okno: p => oknoZwojow(p) },
  { ikona: 'waystones:waystone', nazwa: 'Kamień podróżny', cena: 120, akt: 1, opis: ['Postaw przy domu i skacz między kamieniami.'], daj: prosty('waystones:waystone') },
  { ikona: 'travelersbackpack:gold_tier_upgrade', nazwa: 'Złoty plecak', cena: 80, akt: 1, opis: ['Ulepszenie plecaka do złotego poziomu.', 'Wymaga plecaka żelaznego.'], daj: prosty('travelersbackpack:gold_tier_upgrade') },
  { ikona: 'travelersbackpack:diamond_tier_upgrade', nazwa: 'Diamentowy plecak', cena: 250, akt: 2, opis: ['Ulepszenie plecaka do diamentowego poziomu.', 'Wymaga plecaka złotego.'], daj: prosty('travelersbackpack:diamond_tier_upgrade') },
  { ikona: 'toms_storage:wireless_terminal', nazwa: 'Terminal bezprzewodowy', cena: 200, akt: 2, opis: ['Otwiera magazyn z daleka (klawisz N).'], daj: prosty('toms_storage:wireless_terminal') },
  { ikona: 'relics_rpgs:lesser_evasion', nazwa: 'Losowa relikwia', cena: 250, akt: 2, opis: ['Zawsze pasuje do twojej klasy.', 'Zakładasz ją w slot relikwii.'], daj: p => p.give(Item.of(dodatek(String(klasaGracza(p)), 'tier_2_relics'))) },
  { ikona: 'waystones:warp_stone', nazwa: 'Kamień teleportacji', cena: 300, akt: 3, opis: ['Przenosi do poznanych kamieni', 'z każdego miejsca, w kółko.'], daj: prosty('waystones:warp_stone') },
  { ikona: 'travelersbackpack:netherite_tier_upgrade', nazwa: 'Netherytowy plecak', cena: 600, akt: 3, opis: ['Ulepszenie plecaka do najwyższego poziomu.', 'Wymaga plecaka diamentowego.'], daj: prosty('travelersbackpack:netherite_tier_upgrade') },
  { ikona: 'minecraft:elytra', nazwa: 'Elytra', cena: 1500, akt: 4, opis: ['Skrzydła, zanim dolecisz do miasta Kresu.'], daj: prosty('minecraft:elytra') },
  { ikona: 'minecraft:firework_rocket', nazwa: '32 rakiety', cena: 60, akt: 4, opis: ['Paliwo do elytry.'], daj: prosty('minecraft:firework_rocket', 32) }
]
const oknoZwojow = p => {
  let k = String(klasaGracza(p)), a = daneZwoju(p); if (k === '') { p.tell(Text.of('Najpierw wybierz klasę: /klasa').yellow()); return 0 }
  p.openChestGUI(tytulOkna('zwoje'), 6, g => Object.keys(ZW).filter(i => ZW[i].k === k).forEach((i, n) => {
    let z = ZW[i], l = [a === i ? Text.of('Aktywny. Kliknij, żeby zdjąć.').aqua().italic(false) : Text.of('Cena: ' + cenaTxt(200)).gold().italic(false)]
    przycisk(g, 2 + n * 2, 2, Item.of('kubejs:zwoj_' + i).withCustomName(Text.of(z.nazwa).color('#F2C86B').italic(false)).withLore(l), () => { p.closeMenu(); p.server.scheduleInTicks(6, () => a === i ? zdejmijZwoj(p) : kup(p, { nazwa: z.nazwa, cena: 200, akt: 1, daj: prosty('kubejs:zwoj_' + i) })) })
  })); return 1
}
const sprawdzTowar = p => {
  let d = dane(p.server, p.uuid.toString()), byl = d.getInt('sklep_akt'), n = 0
  for (let i = 1; i <= 5; i++) if (p.tags.contains(KONCE_AKTOW[i])) n = i
  if (n <= byl) return
  d.putInt('sklep_akt', n)
  let nowe = TOWARY.filter(t => t.akt > byl && t.akt <= n && otwarte(p, t)).map(t => t.nazwa)
  p.server.tell(Text.of('✦ ' + p.username + ' zamyka rozdarcie: koniec aktu ' + ['', 'I', 'II', 'III', 'IV', 'V'][n] + '! ✦').gold().bold())
  p.tell(Text.of('Nowy towar w /sklep: ').green().append(Text.of(nowe.join(', ')).yellow()))
  p.server.runCommandSilent(`execute at ${p.username} run playsound minecraft:ui.toast.challenge_complete player ${p.username} ~ ~ ~ 0.8 1`)
}
const kup = (p, t) => {
  if (t.raz && p.tags.contains(t.raz)) { p.tell(Text.of('To już masz na zawsze.').yellow()); return 0 }
  if (!otwarte(p, t)) { p.tell(Text.of('Dostępne po ' + NAZWY_BOSSOW_AKTU[t.akt] + ' (akt ' + t.akt + ').').yellow()); return 0 }
  if (t.okno) return t.okno(p)
  if (!zaplac(p, t.cena)) return 0
  t.daj(p); p.server.runCommandSilent(`execute at ${p.username} run playsound minecraft:entity.villager.yes player ${p.username} ~ ~ ~ 0.7 1`)
  p.tell(Text.of('Kupione: ' + t.nazwa + ' za ' + cenaTxt(t.cena) + '.').green()); return 1
}
// KubeJS chowa ekwipunek na czas okna, wiec zakup idzie dopiero po jego zamknieciu
const oknoSklepu = p => {
  p.openChestGUI(tytulOkna('sklep'), 6, g => TOWARY.forEach((t, i) => {
    let l = t.opis.map(x => Text.of(x).gray().italic(false)), ma = t.raz && p.tags.contains(t.raz), zamk = !otwarte(p, t)
    l.push(ma ? Text.of('Kupione').green().italic(false) : zamk ? Text.of('Dostępne po ' + NAZWY_BOSSOW_AKTU[t.akt] + ' (akt ' + t.akt + ')').red().italic(false) : Text.of('Cena: ' + cenaTxt(t.cena)).gold().italic(false))
    przycisk(g, 1 + i % 7, 1 + Math.floor(i / 7), Item.of(t.ikona).withCustomName(Text.of(t.nazwa).color('#F2C86B').italic(false)).withLore(l), () => { p.closeMenu(); p.server.scheduleInTicks(6, () => kup(p, t)) })
  }))
  return 1
}
ServerEvents.commandRegistry(e => {
  let C = e.commands
  e.register(C.literal('sklep').executes(c => oknoSklepu(c.source.playerOrException)))
  e.register(C.literal('rpg').requires(s => s.hasPermission(2)).then(C.literal('okno_sklep').then(C.argument('gracz', e.arguments.PLAYER.create(e)).executes(c => { let p = e.arguments.PLAYER.getResult(c, 'gracz'); p.server.scheduleInTicks(3, () => oknoSklepu(p)); return 1 }))))
})
