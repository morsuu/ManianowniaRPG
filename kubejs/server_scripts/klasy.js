// ManianowniaRPG: wybor klasy i podklasy (kazdy gracz osobno, niezaleznie od druzyny FTB)
const $Ksiega = Java.loadClass('net.spell_engine.item.UniversalSpellBookItem')
const $Curios = Java.loadClass('top.theillusivec4.curios.api.CuriosApi')
const $TagKey = Java.loadClass('net.minecraft.tags.TagKey')
const $RKey = Java.loadClass('net.minecraft.resources.ResourceKey')
const $API = Java.loadClass('net.puffish.skillsmod.api.SkillsAPI')
const $FP = Java.loadClass('net.neoforged.neoforge.common.util.FakePlayerFactory')
const $GP = Java.loadClass('com.mojang.authlib.GameProfile')
const $UUID = Java.loadClass('java.util.UUID')
const $RL = Java.loadClass('net.minecraft.resources.ResourceLocation')

const KLASY = {
  mag: { nazwa: 'Mag', kolor: 'aqua', opis: 'Ogień, mróz i arkana. Ogromne obrażenia, mało zdrowia.', ksiegi: ['wizards:spell_book/fire', 'wizards:spell_book/frost', 'wizards:spell_book/arcane'], start: ['wizards:staff_wizard', '32x runes:fire_stone', '32x runes:frost_stone', '32x runes:arcane_stone'],
    pod: { ogien: 'Mag ognia', mroz: 'Mag mrozu', arkana: 'Mag arkanów' } },
  paladyn: { nazwa: 'Paladyn', kolor: 'yellow', opis: 'Tarcza drużyny. Blokuje, leczy i bije światłem.', ksiegi: ['paladins:spell_book/paladin'], druga: 'minecraft:shield', start: ['paladins:iron_mace', '32x runes:healing_stone'],
    pod: { obronca: 'Obrońca', msciciel: 'Mściciel' } },
  kaplan: { nazwa: 'Kapłan', kolor: 'white', opis: 'Leczy ekipę i pali wrogów światłem.', ksiegi: ['paladins:spell_book/priest'], start: ['paladins:acolyte_wand', '48x runes:healing_stone'],
    pod: { uzdrowiciel: 'Uzdrowiciel', inkwizytor: 'Inkwizytor' } },
  wojownik: { nazwa: 'Wojownik', kolor: 'red', opis: 'Pierwsza linia. Topory, okrzyki i furia.', ksiegi: ['rogues:spell_book/warrior'], start: ['rogues:stone_double_axe', 'minecraft:chainmail_chestplate'],
    pod: { gladiator: 'Gladiator', berserker: 'Berserker' } },
  lotrzyk: { nazwa: 'Łotrzyk', kolor: 'dark_green', opis: 'Szybki, zwinny i zabójczy z zaskoczenia.', ksiegi: ['rogues:spell_book/rogue'], druga: 'rogues:flint_dagger', start: ['rogues:flint_dagger'],
    pod: { zabojca: 'Zabójca', traper: 'Traper' } },
  lucznik: { nazwa: 'Łucznik', kolor: 'green', opis: 'Walka z dystansu, pułapki i duchy natury.', ksiegi: ['archers:spell_book/archer'], start: ['minecraft:bow', 'archers:flint_spear', '64x minecraft:arrow'],
    pod: { snajper: 'Snajper', bestie: 'Władca bestii' } },
  wiedzmin: { nazwa: 'Wiedźmin', kolor: 'gold', opis: 'Miecz, znaki i adrenalina.', ksiegi: ['witcher_rpg:spell_book/fencing', 'witcher_rpg:spell_book/signs'], start: ['witcher_rpg:iron_witcher_sword'],
    pod: { wilk: 'Szkoła Wilka', kot: 'Szkoła Kota', niedzwiedz: 'Szkoła Niedźwiedzia', gryf: 'Szkoła Gryfa' } }
}
const JEDZENIE = '16x minecraft:bread'

// ksiega z pierwszym czarem; reszte dodaje sie przy Stole Wiazania Zaklec
const PIERWSZY = {
  "wizards:spell_book/fire": "wizards:fire_breath",
  "wizards:spell_book/frost": "wizards:frost_nova",
  "wizards:spell_book/arcane": "wizards:arcane_missile",
  "rogues:spell_book/rogue": "rogues:slice_and_dice",
  "rogues:spell_book/warrior": "rogues:throw",
  "archers:spell_book/archer": "archers:power_shot",
  "paladins:spell_book/paladin": "paladins:flash_heal",
  "paladins:spell_book/priest": "paladins:holy_beam",
  "witcher_rpg:spell_book/fencing": "witcher_rpg:fast_attack",
  "witcher_rpg:spell_book/signs": "witcher_rpg:igni"
}
const zrobKsiege = pula => {
  const st = Item.of('spell_engine:spell_book')
  $Ksiega.applyFromTag(st, $TagKey.create($RKey.createRegistryKey($RL.parse('spell_engine:spell')), $RL.parse(pula)))
  return Item.of('spell_engine:spell_book' + st.componentString.replace('pool:"' + pula + '"', 'pool:"' + pula + '",spell_ids:["' + PIERWSZY[pula] + '"]'))
}

const dane = (server, uuid) => {
  const k = 'mrpg_' + uuid
  if (!server.persistentData.contains(k)) server.persistentData.put(k, {})
  return server.persistentData.getCompound(k)
}
const drzewko = id => $API.getCategory($RL.parse('puffish_skills:' + id)).orElseThrow()
const kat = (server, p, akcja, id) => { const c = drzewko(id); akcja === 'unlock' ? c.unlock(p) : akcja === 'lock' ? c.lock(p) : c.erase(p) }

const menuKlas = p => oknoKlas(p)
const menuPod = (p, d) => oknoPodklas(p)

// ksiega od razu do slotu, jesli jest wolny
const zalozKsiege = (p, st) => {
  const o = $Curios.getCuriosInventory(p); if (!o.isPresent()) return false
  const h = o.get().getStacksHandler('spell_book'); if (!h.isPresent() || !h.get().getStacks().getStackInSlot(0).empty) return false
  o.get().setEquippedCurio('spell_book', 0, st); return true
}
// zestaw startowy klasy, raz na gracza
const dajZestaw = (p, d) => {
  if (d.getBoolean('zestaw_dany')) return 0
  const k = KLASY[d.getString('klasa')]
  k.start.forEach(x => p.give(Item.of(x)))
  if (k.druga) { if (p.inventory.getItem(40).empty) p.inventory.setItem(40, Item.of(k.druga)); else p.give(Item.of(k.druga)) }
  k.ksiegi.forEach((x, i) => { if (i > 0 || !zalozKsiege(p, zrobKsiege(x))) p.give(zrobKsiege(x)) })
  p.give(Item.of(JEDZENIE))
  d.putBoolean('zestaw_dany', true)
  return 1
}
const dajDziennik = (p, d) => { if (d.getBoolean('dziennik_dany')) return; p.give(Item.of('ftbquests:book')); d.putBoolean('dziennik_dany', true) }
const wybierzKlase = (p, id) => {
  const s = p.server, d = dane(s, p.uuid.toString()), k = KLASY[id]
  if (d.getString('klasa') !== '') { p.tell(Text.of('Masz już klasę: ' + KLASY[d.getString('klasa')].nazwa).red()); return 0 }
  d.putString('klasa', id)
  kat(s, p, 'unlock', id)
  s.scheduleInTicks(6, () => dajZestaw(p, d))
  p.addTag('klasa_' + id); p.addTag('ma_klase')
  s.tell(Text.of('⚔ ' + p.username + ' wybiera klasę: ').gray().append(Text.of(k.nazwa).color(k.kolor).bold()))
  p.tell(Text.of('Księgę czarów masz już na sobie. Weź broń do ręki, a obok paska zobaczysz czary i ich klawisze. ' + (id == 'mag' ? 'Pierwszy prawy klik wybiera żywioł kostura. ' : '') + 'Drzewko: K.').green())
  return 1
}
const wybierzPod = (p, id) => {
  const s = p.server, d = dane(s, p.uuid.toString()), kid = d.getString('klasa')
  if (kid === '') { p.tell(Text.of('Najpierw wybierz klasę: /klasa').red()); return 0 }
  const kl = KLASY[kid]
  if (!kl.pod[id]) { p.tell(Text.of('To nie jest podklasa twojej klasy.').red()); return 0 }
  if (!d.getBoolean('pod_odblok')) { p.tell(Text.of('Podklasę odblokujesz w kampanii, pod koniec aktu I.').red()); return 0 }
  if (d.getString('pod') !== '') { p.tell(Text.of('Masz już podklasę: ' + kl.pod[d.getString('pod')]).red()); return 0 }
  d.putString('pod', id)
  kat(s, p, 'unlock', kid + '_' + id)
  p.addTag('podklasa_' + id); p.addTag('ma_podklase')
  s.tell(Text.of('★ ' + p.username + ' zostaje: ').gray().append(Text.of(kl.pod[id]).color(kl.kolor).bold()))
  return 1
}
const odblokujPod = p => {
  const d = dane(p.server, p.uuid.toString())
  d.putBoolean('pod_odblok', true)
  if (d.getString('klasa') !== '' && d.getString('pod') === '') menuPod(p, d)
  return 1
}
const odblokujMit = p => {
  const d = dane(p.server, p.uuid.toString()), k = d.getString('klasa')
  if (k === '') return 0
  kat(p.server, p, 'unlock', k + '_mit')
  p.tell(Text.of('✦ Czujesz mityczną moc. Otwórz drzewko (K) i wybierz jedną z trzech pasywek.').lightPurple())
  return 1
}
// zwrot punktow (klasa i postep zostaja)
const zwrotPunktow = p => {
  const d = dane(p.server, p.uuid.toString()), k = d.getString('klasa')
  if (k === '') return 0
  let l = ['podroznik', k, k + '_mit']
  if (d.getString('pod') !== '') l.push(k + '_' + d.getString('pod'))
  l.forEach(x => drzewko(x).resetSkills(p))
  p.tell(Text.of('Punkty umiejętności wróciły. Rozdaj je od nowa pod K.').green())
  return 1
}
// calkowita zmiana klasy (tylko OP)
const resetKlasy = p => {
  const d = dane(p.server, p.uuid.toString()), k = d.getString('klasa')
  if (k === '') return 0
  const ids = [k, k + '_mit'].concat(Object.keys(KLASY[k].pod).map(x => k + '_' + x))
  ids.forEach(x => { kat(p.server, p, 'erase', x); kat(p.server, p, 'lock', x) })
  p.removeTag('klasa_' + k); p.removeTag('podklasa_' + d.getString('pod'))
  d.putString('klasa', ''); d.putString('pod', '')
  menuKlas(p)
  return 1
}

ServerEvents.commandRegistry(e => {
  const C = e.commands, A = e.arguments
  const klasa = C.literal('klasa').executes(c => {
    const p = c.source.playerOrException, k = dane(p.server, p.uuid.toString()).getString('klasa')
    if (k !== '') { p.tell(Text.of('Masz już klasę: ' + KLASY[k].nazwa).gold()); return 0 }
    menuKlas(p); return 1
  })
  const pod = C.literal('podklasa').executes(c => {
    const p = c.source.playerOrException, d = dane(p.server, p.uuid.toString())
    if (d.getString('klasa') === '') { p.tell(Text.of('Najpierw wybierz klasę: /klasa').red()); return 0 }
    if (!d.getBoolean('pod_odblok')) { p.tell(Text.of('Podklasę odblokujesz w kampanii, po Nocnym Liczu.').red()); return 0 }
    if (d.getString('pod') !== '') { p.tell(Text.of('Masz już podklasę: ' + KLASY[d.getString('klasa')].pod[d.getString('pod')]).gold()); return 0 }
    menuPod(p, d); return 1
  })
  Object.keys(KLASY).forEach(id => {
    klasa.then(C.literal(id).executes(c => wybierzKlase(c.source.playerOrException, id)))
    Object.keys(KLASY[id].pod).forEach(x => pod.then(C.literal(x).executes(c => wybierzPod(c.source.playerOrException, x))))
  })
  e.register(klasa); e.register(pod)
  const op = C.literal('rpg').requires(s => s.hasPermission(2))
  const dla = (nazwa, fn) => op.then(C.literal(nazwa).then(C.argument('gracz', A.PLAYER.create(e)).executes(c => fn(A.PLAYER.getResult(c, 'gracz')))))
  dla('podklasa', odblokujPod); dla('mit', odblokujMit); dla('zwrot', zwrotPunktow); dla('reset', resetKlasy)
  op.then(C.literal('test').executes(c => { try {
    Object.keys(KLASY).forEach(id => {
      const k = KLASY[id]
      k.ksiegi.forEach(x => console.info('RPGTEST ' + id + ' ' + x + ' -> ' + zrobKsiege(x).toString() + ' ' + zrobKsiege(x).componentString))
      k.start.concat([JEDZENIE]).forEach(x => console.info('RPGTEST ' + id + ' ' + x + ' -> ' + Item.of(x).toString()))
    })
    Object.keys(KLASY).forEach(id => { [id, id + '_mit'].concat(Object.keys(KLASY[id].pod).map(x => id + '_' + x)).forEach(x => drzewko(x)) })
    Object.keys(KLASY).forEach(id => {
      const fp = $FP.get(c.source.level, new $GP($UUID.randomUUID(), 'Test_' + id)), d = dane(c.source.server, fp.uuid.toString())
      const a = wybierzKlase(fp, id), b = wybierzKlase(fp, id), z = wybierzPod(fp, Object.keys(KLASY[id].pod)[0]); odblokujPod(fp)
      const w = wybierzPod(fp, Object.keys(KLASY[id].pod)[0]), m = odblokujMit(fp), r = zwrotPunktow(fp)
      const kol = $API.streamUnlockedCategories(fp).map(x => x.getId().toString()).toList().toString()
      const q = resetKlasy(fp)
      console.info(`RPGFAKE ${id} wybor=${a} drugi=${b} za_wczesnie=${z} pod=${w} mit=${m} zwrot=${r} reset=${q} przedmioty=${fp.inventory.allItems.size()} ${kol} po=${$API.streamUnlockedCategories(fp).count()}`)
      c.source.server.persistentData.remove('mrpg_' + fp.uuid.toString())
    })
    } catch (err) { console.error('RPGFAKE BLAD ' + err + ' ' + err.stack) }
    return 1
  }))
  e.register(op)
})
PlayerEvents.loggedIn(e => {
  const p = e.player, d = dane(p.server, p.uuid.toString())
  if (d.getString('klasa') !== '') p.addTag('ma_klase')
  p.server.scheduleInTicks(40, () => {
    dajDziennik(p, d)
    // zaleglosc po 0.5.0, w ktorej zestaw znikal razem z oknem
    if (d.getString('klasa') !== '' && dajZestaw(p, d)) p.tell(Text.of('Masz zaległy zestaw startowy swojej klasy.').green())
  })
  if (d.getString('pod') !== '') p.addTag('ma_podklase')
  if (d.getString('klasa') === '') p.server.scheduleInTicks(60, () => { menuKlas(p); p.tell(Text.of('Zamknięte okno? Wpisz /klasa').gray()) })
  else if (d.getBoolean('pod_odblok') && d.getString('pod') === '') p.server.scheduleInTicks(60, () => menuPod(p, d))
})
// Kula Zapomnienia dziala tylko na drzewko, ktorego nie uzywamy (zwrot punktow: /rpg zwrot, pozniej quest)
ServerEvents.recipes(e => e.remove({ output: 'skill_tree_rpgs:orb_of_oblivion' }))
