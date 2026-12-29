// ManianowniaRPG: zwoje klasowe (lista w startup_scripts/zwoje.js). Aktywny zwoj siedzi w danych gracza, przedmiot znika; zmiana oddaje stary.
const ZW = global.ZWOJE
const ATR_ZWOJOW = (() => { let o = {}; Object.keys(ZW).forEach(i => ZW[i].p.forEach(x => { o[x[0]] = true })); return Object.keys(o) })()
const daneZwoju = p => { let id = String(dane(p.server, p.uuid.toString()).getString('zwoj')); return ZW[id] ? id : '' }
const zalozPremieZwoju = p => {
  ATR_ZWOJOW.forEach(a => { try { p.removeAttribute(a, 'manianownia:zwoj') } catch (err) {} })
  let id = daneZwoju(p)
  // zmiana klasy wylacza zwoj, ale go nie kasuje
  if (id !== '' && ZW[id].k === String(klasaGracza(p))) ZW[id].p.forEach(x => p.modifyAttribute(x[0], 'manianownia:zwoj', x[1], x[2] === '%' ? 'add_multiplied_base' : 'add_value'))
  if (p.health > p.maxHealth) p.health = p.maxHealth
}
const zdejmijZwoj = p => {
  let id = daneZwoju(p); if (id === '') { p.tell(Text.of('Nie masz aktywnego zwoju.').yellow()); return 0 }
  dane(p.server, p.uuid.toString()).putString('zwoj', ''); zalozPremieZwoju(p); p.give(Item.of('kubejs:zwoj_' + id)); p.tell(Text.of(ZW[id].nazwa + ' wraca do ekwipunku.').gray()); wyslijKarte(p); return 1
}
const wlaczZwoj = (p, id, item) => {
  if (ZW[id].k !== String(klasaGracza(p))) { p.tell(Text.of('Ten zwój jest tylko dla ' + global.KLASA_ZWOJU[ZW[id].k] + '. Możesz go rozbić u Dobrawy albo oddać komuś.').yellow()); return 0 }
  let stary = daneZwoju(p); if (stary === id) { p.tell(Text.of('Ten zwój już działa.').yellow()); return 0 }
  item.shrink(1); dane(p.server, p.uuid.toString()).putString('zwoj', id); p.addTag('ma_zwoj'); zalozPremieZwoju(p)
  if (stary !== '') p.give(Item.of('kubejs:zwoj_' + stary))
  p.server.runCommandSilent(`execute at ${p.username} run playsound minecraft:block.enchantment_table.use player ${p.username} ~ ~ ~ 0.8 1`)
  p.tell(Text.of('✦ ' + ZW[id].nazwa + ': ').gold().append(Text.of(ZW[id].plus).green()).append(Text.of(', ' + ZW[id].minus).red()))
  wyslijKarte(p); return 1
}
// losowy zwoj klasy gracza, inny niz aktywny
const losowyZwoj = p => { let k = String(klasaGracza(p)), a = daneZwoju(p); return losuj(Object.keys(ZW).filter(i => ZW[i].k === k && i !== a)) }
Object.keys(ZW).forEach(id => ItemEvents.rightClicked('kubejs:zwoj_' + id, e => { if (!e.player.level.isClientSide()) wlaczZwoj(e.player, id, e.item); e.cancel() }))
PlayerEvents.loggedIn(e => e.server.scheduleInTicks(21, () => zalozPremieZwoju(e.player)))
PlayerEvents.respawned(e => e.server.scheduleInTicks(3, () => zalozPremieZwoju(e.player)))
ServerEvents.commandRegistry(e => e.register(e.commands.literal('zwoj').executes(c => { let p = c.source.playerOrException, id = daneZwoju(p); p.tell(Text.of(id === '' ? 'Nie masz aktywnego zwoju. Znajdziesz je u bossów i w /sklep.' : ZW[id].nazwa + ': ' + ZW[id].plus + ', ' + ZW[id].minus + '. Zdejmiesz go przez /zwoj zdejmij.').gold()); return 1 })
  .then(e.commands.literal('zdejmij').executes(c => zdejmijZwoj(c.source.playerOrException)))))
