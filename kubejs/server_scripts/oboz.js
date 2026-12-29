// ManianowniaRPG: oboz kampanii przy punkcie startu. Trzy postacie (narzedzia/postacie.py), kamien podrozny i ognisko.
const NATURALNE = /grass_block|dirt|podzol|mycelium|(^|:|_)sand$|sandstone|stone$|gravel|moss_block|terracotta|snow_block|granite|diorite|andesite|calcite|mud$|clay$/
const PRZESTRZEN = /air$|grass$|fern$|flower|poppy|dandelion|tulip|daisy|bluet|orchid|allium|cornflower|lilac|peony|rose_bush|lily_of|bush$|^minecraft:snow$|vine|mushroom$|leaf_litter|petals/
const $HM = Java.loadClass('net.minecraft.world.level.levelgen.Heightmap$Types')
const $WA = Java.loadClass('net.blay09.mods.waystones.api.WaystonesAPI')
const $WV = Java.loadClass('net.blay09.mods.waystones.api.WaystoneVisibility')
const obozDane = s => { let pd = s.persistentData; if (!pd.contains('mrpg_oboz')) pd.put('mrpg_oboz', {}); return pd.getCompound('mrpg_oboz') }
const DRZEWA = /_log$|_wood$|leaves$|wart_block$|_stem$|mushroom_block$|^minecraft:(bamboo|cactus|sugar_cane|pumpkin|melon|cocoa)$/
const WODA = /^minecraft:(water|seagrass|tall_seagrass|kelp|kelp_plant|ice|packed_ice|blue_ice|frosted_ice|lily_pad|bubble_column)$/
// schodzi przez trawe i drzewa do gruntu: { y: pierwsza wolna kratka, drzewo, woda } albo null, gdy cos tu zbudowano
const ziemia = (l, x, z) => {
  let y = l.getHeight($HM.WORLD_SURFACE, x, z), drzewo = 0
  for (let i = 0; i < 48 && y > l.minBuildHeight + 1; i++) {
    let id = String(l.getBlock(x, y - 1, z).id)
    if (DRZEWA.test(id)) drzewo = 1
    else if (!PRZESTRZEN.test(id)) return WODA.test(id) ? { y: y, drzewo: drzewo, woda: 1 } : NATURALNE.test(id) ? { y: y, drzewo: drzewo, woda: 0 } : null
    y--
  }
  return null
}
// ocena placu 9x9 (mniej = lepiej): roznica wysokosci, potem drzewa, na koncu woda
const ocenPlac = (l, x, z) => {
  let mn = 999, mx = -999, suma = 0, n = 0, drz = 0, wod = 0
  for (let dx = -4; dx <= 4; dx += 2) for (let dz = -4; dz <= 4; dz += 2) {
    let g = ziemia(l, x + dx, z + dz); if (!g) return null
    mn = Math.min(mn, g.y); mx = Math.max(mx, g.y); suma += g.y; n++; drz += g.drzewo; wod += g.woda
  }
  return { r: mx - mn, y: Math.round(suma / n), ocena: (mx - mn) + drz * 0.15 + wod * 2 }
}
// coraz szersze kregi: pierwsze bardzo dobre miejsce wygrywa, a jak takiego nie ma, najlepsze ze sprawdzonych
const szukajPlacu = (l, sx, sz) => {
  let naj = null
  for (let r = 8; r <= 104; r += 8) {
    for (let k = 0; k < 16; k++) {
      let x = Math.round(sx + r * Math.cos(k * Math.PI / 8)), z = Math.round(sz + r * Math.sin(k * Math.PI / 8)), o = ocenPlac(l, x, z)
      if (o && (!naj || o.ocena + r / 40 < naj.ocena)) naj = { x: x, y: o.y, z: z, r: o.r, ocena: o.ocena + r / 40 }
    }
    if (naj && naj.ocena <= 2 + r / 16) return naj
  }
  return naj
}
const postawPostacie = (k, x, y, z) => {
  // poprzednie postacie (po przestawieniu obozu) znikaja, nowe dostaja znacznik
  ;[['humanoid/kapitan', 0, 2], ['humanoid_slim/kowalka', 3, -2], ['humanoid_slim/mira', -2, -3]].forEach(n => {
    let gdzie = `${x + n[1] + 0.5} ${y} ${z + n[2] + 0.5}`
    k(`easy_npc preset import_new data manianownia:easy_npc/preset/${n[0]}.npc.snbt ${gdzie}`)
    k(`execute positioned ${gdzie} run tag @e[type=easy_npc:${n[0].split('/')[0]},distance=..1.5] add mrpg_oboz`)
  })
}
// po zmianie rozmow w paczce postacie w gotowym obozie trzeba wstawic od nowa (Easy NPC trzyma stara kopie w swiecie)
const odswiezPostacie = s => {
  let d = obozDane(s); if (!d.getBoolean('jest') || d.getString('postacie') === WERSJA_POSTACI) return
  let x = d.getInt('x'), y = d.getInt('y'), z = d.getInt('z'), wym = d.getString('dim') || 'minecraft:overworld', k = c => s.runCommandSilent('execute in ' + wym + ' run ' + c)
  d.putString('postacie', WERSJA_POSTACI); k(`forceload add ${x - 5} ${z - 5} ${x + 5} ${z + 5}`)
  s.scheduleInTicks(60, () => { k(`kill @e[tag=mrpg_oboz]`); postawPostacie(k, x, y, z); k(`forceload remove ${x - 5} ${z - 5} ${x + 5} ${z + 5}`) })
}
const postawOboz = (s, l, x, y, z) => {
  let k = c => s.runCommandSilent('execute in ' + l.dimension + ' run ' + c)
  let b = (dx, dy, dz, id) => k(`setblock ${x + dx} ${y + dy} ${z + dz} ${id}`)
  k(`forceload add ${x - 5} ${z - 5} ${x + 5} ${z + 5}`)
  k(`kill @e[tag=mrpg_oboz]`)
  // drzewa nad placem i tuz obok (zeby nie wisialy korony), potem sam plac i nasyp pod nim
  for (let h = 0; h < 32; h += 8) ['#minecraft:logs', '#minecraft:leaves'].forEach(t => k(`fill ${x - 7} ${y + h} ${z - 7} ${x + 7} ${y + h + 7} ${z + 7} air replace ${t}`))
  k(`fill ${x - 4} ${y} ${z - 4} ${x + 4} ${y + 11} ${z + 4} air`)
  k(`fill ${x - 4} ${y - 12} ${z - 4} ${x + 4} ${y - 2} ${z + 4} dirt keep`)
  k(`fill ${x - 4} ${y - 1} ${z - 4} ${x + 4} ${y - 1} ${z + 4} coarse_dirt`)
  for (let dx = -4; dx <= 4; dx++) for (let dz = -4; dz <= 4; dz++) {
    let d = Math.abs(dx) + Math.abs(dz)
    if (d >= 7) b(dx, -1, dz, 'grass_block'); else if ((dx * 7 + dz * 13 + 91) % 3 == 0) b(dx, -1, dz, 'dirt_path')
  }
  b(0, 0, 0, 'campfire'); b(2, 0, 1, 'spruce_log[axis=z]'); b(2, 0, 0, 'spruce_log[axis=z]'); b(-2, 0, 0, 'spruce_log[axis=z]'); b(-2, 0, 1, 'spruce_log[axis=z]')
  // namiot Miry
  ;[[-4, -4], [-1, -4], [-4, -2], [-1, -2]].forEach(q => { b(q[0], 0, q[1], 'spruce_fence'); b(q[0], 1, q[1], 'spruce_fence') })
  for (let dx = -4; dx <= -1; dx++) for (let dz = -4; dz <= -2; dz++) b(dx, 2, dz, (dx + 4) % 2 == 0 ? 'purple_wool' : 'yellow_wool')
  b(-4, 0, -3, 'bookshelf'); b(-1, 0, -3, 'lectern[facing=south]'); b(-2, 0, -4, 'purple_carpet'); b(-3, 0, -4, 'purple_carpet')
  // kuznia
  b(4, 0, -4, 'blast_furnace[facing=south,lit=true]'); b(3, 0, -4, 'smithing_table'); b(4, 0, -3, 'anvil[facing=north]'); b(2, 0, -4, 'barrel[facing=up]'); b(4, 1, -4, 'lantern')
  // kamien podrozny, sztandary, latarnie
  b(0, 0, -4, 'waystones:waystone[facing=south,half=lower]'); b(0, 1, -4, 'waystones:waystone[facing=south,half=upper]')
  s.scheduleInTicks(10, () => {
    try { $WA.getWaystoneAt(l, new BlockPos(x, y, z - 4)).ifPresent(w => { w.setName(Text.of('Obóz Bogusza')); w.setVisibility($WV.GLOBAL) }) } catch (err) { console.error('Oboz: kamien ' + err) }
  })
  ;[[-4, 4], [4, 4]].forEach(q => { b(q[0], 0, q[1], 'spruce_fence'); b(q[0], 1, q[1], 'spruce_fence'); b(q[0], 2, q[1], 'lantern') })
  b(-3, 0, 4, 'purple_banner[rotation=0]'); b(3, 0, 4, 'purple_banner[rotation=0]')
  postawPostacie(k, x, y, z)
  k(`forceload remove ${x - 5} ${z - 5} ${x + 5} ${z + 5}`)
  let d = obozDane(s); d.putBoolean('jest', true); d.putInt('x', x); d.putInt('y', y); d.putInt('z', z); d.putString('postacie', WERSJA_POSTACI); d.putString('dim', String(l.dimension))
}
const gdzieOboz = p => {
  let d = obozDane(p.server)
  if (!d.getBoolean('jest')) { p.tell(Text.of('Nie ma jeszcze obozu. Admin postawi go komendą /rpg oboz.').yellow()); return 0 }
  p.tell(Text.of(`Obóz kapitana Bogusza: x ${d.getInt('x')}, z ${d.getInt('z')}. Wrócisz tu z każdego Kamienia podróżnego.`).gold()); return 1
}
// oboz staje sam, zanim ktokolwiek wejdzie: szukanie miejsca wczytuje teren i na chwile zatrzymuje serwer
const znajdzOboz = s => {
  let d = obozDane(s); if (d.getBoolean('jest')) return true
  let l = s.overworld(), sp = l.getSharedSpawnPos(), m = szukajPlacu(l, sp.getX(), sp.getZ())
  if (!m) { console.warn('Oboz: brak miejsca w promieniu 104 kratek od startu. Postaw go komenda /rpg oboz.'); return false }
  postawOboz(s, l, m.x, m.y, m.z)
  // nowi gracze zaczynaja przy obozie
  s.runCommandSilent(`setworldspawn ${m.x} ${m.y} ${m.z + 6}`); s.runCommandSilent('gamerule spawnRadius 2')
  console.info('Oboz: x ' + m.x + ' y ' + m.y + ' z ' + m.z + ', ocena miejsca ' + m.ocena.toFixed(1)); return true
}
let obozSprawdzony = false
ServerEvents.tick(e => { if (obozSprawdzony || e.server.tickCount < 60) return; obozSprawdzony = true; znajdzOboz(e.server) })
PlayerEvents.loggedIn(e => {
  let s = e.server; odswiezPostacie(s)
  s.scheduleInTicks(100, () => { let p = e.player, d = dane(s, p.uuid.toString()); if (!d.getBoolean('zna_oboz') && obozDane(s).getBoolean('jest')) { d.putBoolean('zna_oboz', true); gdzieOboz(p) } })
})

const napraw = p => {
  let i = p.mainHandItem
  if (i.isEmpty() || !i.isDamageableItem()) { p.tell(Text.of('Weź do ręki to, co mam naprawić.').yellow()); return 0 }
  if (!i.isDamaged()) { p.tell(Text.of('Przecież to jest jak nowe.').yellow()); return 0 }
  if (!zaplac(p, 40)) return 0
  i.setDamageValue(0); p.server.runCommandSilent(`execute at ${p.username} run playsound minecraft:block.anvil.use player ${p.username} ~ ~ ~ 0.7 1`)
  p.tell(Text.of('Jak nowe. Następnym razem bij wroga, nie skały.').green()); return 1
}
const zwrotPlatny = p => zaplac(p, 50) ? zwrotPunktow(p) : 0
ServerEvents.commandRegistry(e => {
  let C = e.commands, A = e.arguments
  e.register(C.literal('oboz').executes(c => gdzieOboz(c.source.playerOrException)))
  let op = C.literal('rpg').requires(s => s.hasPermission(2))
  let dla = (n, fn) => op.then(C.literal(n).then(C.argument('gracz', A.PLAYER.create(e)).executes(c => fn(A.PLAYER.getResult(c, 'gracz')))))
  let jako = (n, kom) => dla(n, p => { p.server.scheduleInTicks(3, () => p.server.runCommandSilent(`execute as ${p.username} run ${kom}`)); return 1 })
  dla('napraw', napraw); dla('zwrot_platny', zwrotPlatny); jako('okno_klas', 'klasa'); jako('okno_podklas', 'podklasa'); jako('ksiega', 'ftbquests open_book')
  op.then(C.literal('oboz_szukaj').executes(c => { let d = obozDane(c.source.server); d.putBoolean('jest', false); return znajdzOboz(c.source.server) ? 1 : 0 }))
  op.then(C.literal('oboz').executes(c => { let p = c.source.playerOrException, q = p.blockPosition(); postawOboz(p.server, p.level, q.getX(), q.getY(), q.getZ()); return gdzieOboz(p) }))
  e.register(op)
})

// etap rozmowy: pierwszy krok, ktorego gracz jeszcze nie ma (dane z narzedzia/postacie.py)
const ustawEtapy = p => {
  Object.keys(ETAPY_POSTACI).forEach(kto => {
    let akt = ''
    ETAPY_POSTACI[kto].forEach(k => { if (akt === '' && !p.tags.contains(k[1]) && (k[2] === '' || p.tags.contains(k[2]))) akt = k[0] })
    ETAPY_POSTACI[kto].forEach(k => {
      let t = 'etap_' + kto + '_' + k[0], jest = p.tags.contains(t)
      if (k[0] === akt) { if (!jest) p.addTag(t) } else if (jest) p.removeTag(t)
    })
  })
}
PlayerEvents.tick(e => { if (e.player.tickCount % 20 == 7 && !e.player.level.isClientSide()) ustawEtapy(e.player) })
