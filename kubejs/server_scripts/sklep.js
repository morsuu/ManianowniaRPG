// ManianowniaRPG: /sklep. Cena w miedziakach; raz = kupujesz jeden raz na zawsze; od = tag wymagany do zakupu
const TOWARY = [
  { ikona: 'minecraft:diamond_pickaxe', nazwa: 'FTB Ultimine (na zawsze)', cena: 300, raz: 'ultimine', opis: ['Trzymaj ` (klawisz nad Tabem) i kop:', 'cała żyła, drzewo albo pole naraz.', 'Kopanie wielu bloków męczy (głód).'], daj: p => { p.addTag('ultimine'); wyslijKarte(p) } },
  { ikona: 'minecraft:experience_bottle', nazwa: 'Zwrot punktów umiejętności', cena: 50, opis: ['Wszystkie punkty z drzewek wracają.'], daj: p => zwrotPunktow(p) },
  { ikona: 'runes:arcane_stone', nazwa: 'Pakiet run', cena: 20, opis: ['Po 16 z każdej podstawowej.'], daj: p => ['arcane', 'fire', 'frost', 'healing'].forEach(x => p.give(Item.of('runes:' + x + '_stone', 16))) },
  { ikona: 'minecraft:spectral_arrow', nazwa: 'Kołczan strzał', cena: 20, opis: ['64 zwykłe i 16 widmowych.'], daj: p => { p.give(Item.of('minecraft:arrow', 64)); p.give(Item.of('minecraft:spectral_arrow', 16)) } },
  { ikona: 'minecraft:golden_apple', nazwa: '4 złote jabłka', cena: 40, opis: ['Na trudną walkę.'], daj: p => p.give(Item.of('minecraft:golden_apple', 4)) },
  { ikona: 'minecraft:enchanted_book', nazwa: 'Zakuta wiedza', cena: 50, opis: ['32 butelki doświadczenia.'], daj: p => p.give(Item.of('minecraft:experience_bottle', 32)) },
  { ikona: 'jewelry:sapphire', nazwa: 'Trzy klejnoty', cena: 100, opis: ['Rubin, szafir i topaz.'], daj: p => ['ruby', 'sapphire', 'topaz'].forEach(x => p.give(Item.of('jewelry:' + x))) },
  { ikona: 'minecraft:totem_of_undying', nazwa: 'Totem nieśmiertelności', cena: 200, od: 'ma_podklase', opis: ['Drogo, ale śmierć kosztuje więcej.'], daj: p => p.give(Item.of('minecraft:totem_of_undying')) },
  { ikona: 'minecraft:netherite_ingot', nazwa: 'Sztabka netherytu', cena: 400, od: 'ma_podklase', opis: ['Dla tych, którzy nie znoszą kopania.'], daj: p => p.give(Item.of('minecraft:netherite_ingot')) },
  { ikona: 'kubejs:odlamek_duszy', nazwa: '2 odłamki duszy', cena: 300, od: 'ma_podklase', opis: ['Skrót do pieczęci dla bogatych.'], daj: p => p.give(Item.of('kubejs:odlamek_duszy', 2)) },
  { ikona: 'kubejs:esencja_mityczna', nazwa: 'Mityczna esencja', cena: 3000, od: 'ubity_cataclysm_the_leviathan', opis: ['Dla bardzo bogatych.'], daj: p => p.give(Item.of('kubejs:esencja_mityczna')) }
]
const kup = (p, t) => {
  if (t.raz && p.tags.contains(t.raz)) { p.tell(Text.of('To już masz na zawsze.').yellow()); return 0 }
  if (t.od && !p.tags.contains(t.od)) { p.tell(Text.of('Jeszcze nie teraz. Odblokujesz to dalej w kampanii.').yellow()); return 0 }
  if (!zaplac(p, t.cena)) return 0
  t.daj(p); p.server.runCommandSilent(`execute at ${p.username} run playsound minecraft:entity.villager.yes player ${p.username} ~ ~ ~ 0.7 1`)
  p.tell(Text.of('Kupione: ' + t.nazwa + ' za ' + cenaTxt(t.cena) + '.').green()); return 1
}
// KubeJS chowa ekwipunek na czas okna, wiec zakup idzie dopiero po jego zamknieciu
const oknoSklepu = p => {
  p.openChestGUI(tytulOkna('sklep'), 6, g => TOWARY.forEach((t, i) => {
    let l = t.opis.map(x => Text.of(x).gray().italic(false)), ma = t.raz && p.tags.contains(t.raz), zamk = t.od && !p.tags.contains(t.od)
    l.push(ma ? Text.of('Kupione').green().italic(false) : zamk ? Text.of('Odblokujesz dalej w kampanii').red().italic(false) : Text.of('Cena: ' + cenaTxt(t.cena)).gold().italic(false))
    przycisk(g, 1 + i % 7, 1 + Math.floor(i / 7), Item.of(t.ikona).withCustomName(Text.of(t.nazwa).color('#F2C86B').italic(false)).withLore(l), () => { p.closeMenu(); p.server.scheduleInTicks(6, () => kup(p, t)) })
  }))
  return 1
}
ServerEvents.commandRegistry(e => {
  let C = e.commands
  e.register(C.literal('sklep').executes(c => oknoSklepu(c.source.playerOrException)))
  e.register(C.literal('rpg').requires(s => s.hasPermission(2)).then(C.literal('okno_sklep').then(C.argument('gracz', e.arguments.PLAYER.create(e)).executes(c => { let p = e.arguments.PLAYER.getResult(c, 'gracz'); p.server.scheduleInTicks(3, () => oknoSklepu(p)); return 1 }))))
})
