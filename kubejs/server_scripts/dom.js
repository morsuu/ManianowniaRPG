// ManianowniaRPG: domki. Klucz do domu na lozku = ocena domu, przebywanie w domu = premie.
const KATEGORIE = {
  'światło': /lantern|lamp|sconce|candle|chandelier|torch|glowstone|sea_light/, 'siedzenia': /chair|couch|stool|bench|sofa/, 'stół lub biurko': /(^|_)table|desk|counter/,
  'schowki': /chest|barrel|drawer|cupboard|cabinet|shelf|wardrobe|storage_terminal/, 'kuchnia': /farmersdelight:(stove|cooking_pot|skillet|cutting_board)|kitchen|sink|smoker/,
  'rośliny': /potted_|planter|flower_box|flower_pot/, 'okna': /window|glass_pane|curtain|blind|shutter/, 'dach (Macaws)': /mcwroofs/, 'drzwi': /door$/,
  'ozdoby': /carpet|rug|painting|globe|jar|flag|clock|statue|tatami|vase|hourglass|banner|cushion/, 'warsztat': /workbench|enchanting_table|spell_binding|anvil|jewelers_kit|crafting_altar|smithing/, 'łóżko': /_bed$/
}
const MODY_DEKO = /^(mcw\w+|handcrafted|supplementaries|farmersdelight|amendments|friendsandfoes):/
const PROGI = [15, 32, 50, 70, 90]
const NAZWY_DOMU = ['Szałas', 'Chata', 'Dom', 'Dworek', 'Rezydencja', 'Siedziba bohatera']

const ocenDom = (level, pos) => {
  let typy = {}, kat = {}
  let X = pos.getX(), Y = pos.getY(), Z = pos.getZ()
  for (let x = -10; x <= 10; x++) for (let y = -3; y <= 9; y++) for (let z = -10; z <= 10; z++) {
    let id = String(level.getBlock(X + x, Y + y, Z + z).id)
    if (id == 'minecraft:air' || typy[id]) continue
    typy[id] = true
  }
  let ids = Object.keys(typy)
  let brak = Object.keys(KATEGORIE).filter(k => !ids.some(i => KATEGORIE[k].test(i)))
  let deko = Math.min(64, ids.filter(i => MODY_DEKO.test(i)).length)
  let punkty = (Object.keys(KATEGORIE).length - brak.length) * 3 + deko
  let poziom = 0; PROGI.forEach((p, i) => { if (punkty >= p) poziom = i + 1 })
  return { punkty: punkty, poziom: poziom, brak: brak, deko: deko }
}
const pokazDom = (p, w) => {
  p.tell(Text.of('⌂ Twój dom: ' + NAZWY_DOMU[w.poziom] + '  (' + w.punkty + ' pkt, poziom ' + w.poziom + '/5)').gold().bold())
  p.tell(Text.of('  Rodzaje ozdobnych bloków: ' + w.deko + ' (każdy nowy rodzaj to +1 pkt)').gray())
  if (w.brak.length > 0) p.tell(Text.of('  Brakuje (po 3 pkt): ' + w.brak.join(', ')).yellow())
  if (w.poziom < 5) p.tell(Text.of('  Do następnego poziomu: ' + (PROGI[w.poziom] - w.punkty) + ' pkt').aqua())
}
const maDach = (level, pos) => { for (let i = 2; i <= 24; i++) if (String(level.getBlock(pos.getX(), pos.getY() + i, pos.getZ()).id) != 'minecraft:air') return true; return false }
const ustawDom = (p, level, pos) => {
  if (!maDach(level, pos)) { p.tell(Text.of('Łóżko musi stać pod dachem.').red()); return 0 }
  let w = ocenDom(level, pos), d = dane(p.server, p.uuid.toString())
  d.putInt('dom_x', pos.getX()); d.putInt('dom_y', pos.getY()); d.putInt('dom_z', pos.getZ()); d.putString('dom_dim', String(level.dimension)); d.putInt('dom_lv', w.poziom)
  for (let i = 1; i <= w.poziom; i++) p.addTag('dom_' + i)
  pokazDom(p, w)
  if (w.poziom > 0) p.tell(Text.of('  Posiedź w domu minutę, a wyjdziesz wypoczęty.').green())
  return 1
}
BlockEvents.rightClicked(e => {
  if (e.hand != 'MAIN_HAND' || e.item.id != 'kubejs:klucz_domu') return
  if (!/_bed$/.test(String(e.block.id))) { e.player.tell(Text.of('Użyj klucza na łóżku.').yellow()); return }
  ustawDom(e.player, e.level, e.block.pos); e.cancel()
})
// 1,5 h na poziomie 1, 3,5 h na poziomie 5; premia wraca tez po smierci
// sila z domu: magowi i lucznikowi zwykla Sila nic nie daje
const SILA_DOMU = { mag: 'spell_power:generic', kaplan: 'spell_power:generic', lucznik: 'ranged_weapon:damage' }
const minutyDomu = lv => 60 + lv * 30
const czasTxt = m => (m >= 60 ? Math.floor(m / 60) + ' h ' : '') + (m % 60 > 0 ? Math.round(m % 60) + ' min' : '')
const zostaloDomu = p => Math.max(0, dane(p.server, p.uuid.toString()).getLong('dom_koniec') - p.server.overworld().time)
const premia = (p, lv, tiki) => {
  let t = tiki || 20 * 60 * minutyDomu(lv), f = (id, a) => p.potionEffects.add(id, t, a, true, false)
  f('minecraft:health_boost', lv >= 5 ? 2 : lv >= 3 ? 1 : 0)
  if (lv >= 2) f('minecraft:haste', 0)
  if (lv >= 3) f('minecraft:luck', 0)
  if (lv >= 4) f('minecraft:speed', 0)
  if (lv >= 5) f(SILA_DOMU[String(klasaGracza(p))] || 'minecraft:strength', 0)
}
const czasWDomu = {}
PlayerEvents.tick(e => {
  let p = e.player
  if (p.tickCount % 100 != 0 || p.level.isClientSide()) return
  let d = dane(p.server, p.uuid.toString()), lv = d.getInt('dom_lv'), u = p.uuid.toString()
  if (lv < 1) return
  let dx = p.x - d.getInt('dom_x'), dy = p.y - d.getInt('dom_y'), dz = p.z - d.getInt('dom_z')
  if (String(p.level.dimension) != d.getString('dom_dim') || dx * dx + dz * dz > 256 || dy * dy > 144) { czasWDomu[u] = 0; return }
  p.potionEffects.add('minecraft:regeneration', 140, 0, true, false)
  czasWDomu[u] = (czasWDomu[u] || 0) + 1
  if (czasWDomu[u] % 12 != 0) return
  premia(p, lv)
  d.putLong('dom_koniec', p.server.overworld().time + 1200 * minutyDomu(lv))
  if (czasWDomu[u] == 12) p.tell(Text.of('⌂ Jesteś wypoczęty! Premia domu na ' + czasTxt(minutyDomu(lv)).trim() + '. Nie przepada po śmierci.').green())
})

PlayerEvents.respawned(e => { let p = e.player, t = zostaloDomu(p); if (t > 100) p.server.scheduleInTicks(5, () => premia(p, dane(p.server, p.uuid.toString()).getInt('dom_lv'), t)) })
ServerEvents.commandRegistry(e => e.register(e.commands.literal('dom').executes(c => {
  let p = c.source.playerOrException, d = dane(p.server, p.uuid.toString())
  if (d.getInt('dom_lv') < 1) { p.tell(Text.of('Nie masz jeszcze domu. Kliknij łóżko pod dachem Kluczem do domu.').yellow()); return 0 }
  p.tell(Text.of('⌂ ' + NAZWY_DOMU[d.getInt('dom_lv')] + ', poziom ' + d.getInt('dom_lv') + '/5, x ' + d.getInt('dom_x') + ', z ' + d.getInt('dom_z')).gold())
  let t = zostaloDomu(p); p.tell(Text.of(t > 0 ? '  Premia domu jeszcze przez ' + czasTxt(Math.ceil(t / 1200)) : '  Premia wygasła. Posiedź w domu minutę.').gray()); return 1
})))
