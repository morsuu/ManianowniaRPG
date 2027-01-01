// ManianowniaRPG: wzmocnione potwory. ★ przy nazwie = mocniejszy, ale z nagroda. Pasek HP rysuje je na zloto (mod manianownia_ui).
const ELITY = {
  wsciekly: { nazwa: 'Wściekły', hp: 0.3, atak: 0.5, ruch: 0.1 },
  opancerzony: { nazwa: 'Opancerzony', hp: 0.6, panc: 8, odrz: 0.6 },
  olbrzymi: { nazwa: 'Olbrzymi', hp: 1.2, atak: 0.25, ruch: -0.08, skala: 0.35 },
  szybki: { nazwa: 'Zwinny', hp: 0.2, atak: 0.2, ruch: 0.35, skala: -0.12 },
  nieumierajacy: { nazwa: 'Niezłomny', hp: 0.8, atak: 0.15, efekt: 'minecraft:regeneration' },
  prastary: { nazwa: 'Prastary', hp: 2.2, atak: 0.6, ruch: 0.08, panc: 6, odrz: 0.8, skala: 0.25, efekt: 'minecraft:fire_resistance' }
}
const ZWYKLE_ELITY = ['wsciekly', 'opancerzony', 'olbrzymi', 'szybki', 'nieumierajacy']
const SZANSA_ELITY = 0.06, SZANSA_PRASTAREGO = 0.08 // prastary: 8% wsrod elit
const $Enemy = Java.loadClass('net.minecraft.world.entity.monster.Enemy')
const moznaElita = x => x.isLiving() && !x.isPlayer() && x instanceof $Enemy && !BOSSOWIE_DANE[String(x.type)] && x.maxHealth <= 80 && !x.hasCustomName() && String(x.type).indexOf('easy_npc') != 0
const zrobElite = (x, id) => {
  let w = ELITY[id], m = (a, n, op) => { if (n) try { x.modifyAttribute('minecraft:generic.' + a, 'manianownia:elita', n, op) } catch (err) {} }
  m('max_health', w.hp, 'add_multiplied_total'); m('attack_damage', w.atak, 'add_multiplied_total'); m('movement_speed', w.ruch, 'add_multiplied_base'); m('armor', w.panc, 'add_value'); m('knockback_resistance', w.odrz, 'add_value'); m('scale', w.skala, 'add_value')
  if (w.efekt) x.potionEffects.add(w.efekt, -1, 0, false, false)
  x.persistentData.putString('elita', id); x.setCustomName(Text.of('★ ' + w.nazwa + ' ').append(x.type.getDescription ? x.type.getDescription() : x.getName())); x.health = x.maxHealth
}
EntityEvents.spawned(e => {
  let x = e.entity
  if (!x.isLiving() || x.level.isClientSide() || x.persistentData.getBoolean('elita_los')) return
  if (!moznaElita(x)) return
  x.persistentData.putBoolean('elita_los', true)
  let daleko = String(x.level.dimension) != 'minecraft:overworld'
  if (Math.random() > SZANSA_ELITY * (daleko ? 1.5 : 1)) return
  zrobElite(x, Math.random() < SZANSA_PRASTAREGO ? 'prastary' : ZWYKLE_ELITY[Math.floor(Math.random() * ZWYKLE_ELITY.length)])
})
EntityEvents.death(e => {
  let x = e.entity
  if (x.level.isClientSide()) return
  let id = x.persistentData.getString('elita'), p = e.source.actual && e.source.actual.isPlayer() ? e.source.actual : null
  if (!p) return
  // zwykly potwor: co czwarty daje 1-2 miedziaki (lup monet z moda wylaczony, bo zombie dawal srednio 31)
  if (!id) { if (x instanceof $Enemy && !BOSSOWIE_DANE[String(x.type)] && Math.random() < 0.25 * (1 + SZCZ_MONETY * szczescie(p))) x.block.popItem(Item.of('lightmanscurrency:coin_copper', Math.random() < 0.5 ? 1 : 2)); return }
  let d = dane(p.server, p.uuid.toString()), pr = id === 'prastary', n = Math.max(1, Math.round((pr ? 3 : 4 + Math.floor(Math.random() * 5)) * (1 + SZCZ_MONETY * szczescie(p))))
  d.putInt('elity', d.getInt('elity') + 1)
  x.block.popItem(Item.of(pr ? 'lightmanscurrency:coin_iron' : 'lightmanscurrency:coin_copper', n))
  if (pr) x.block.popItem(Item.of('minecraft:experience_bottle', 4))
  p.giveExperiencePoints(pr ? 40 : 12)
})
