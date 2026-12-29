// ManianowniaRPG: /spawn, /home, /tpa za monety. 4 s bez ruchu, nie w walce.
const CENY_PODROZY = { spawn: 5, home: 5, tpa: 10 }
const CZEKANIE = 80, PO_WALCE = 200, ODSTEP = 600
const ostatniaWalka = {}, ostatniaPodroz = {}, wDrodze = {}, prosby = {}
EntityEvents.afterHurt(e => {
  if (e.entity.level.isClientSide()) return
  let t = e.entity.server.tickCount, a = e.source.actual
  if (e.entity.isPlayer() && a) ostatniaWalka[e.entity.uuid.toString()] = t
  if (a && a.isPlayer()) ostatniaWalka[a.uuid.toString()] = t
})
const podroz = (p, cena, dokad) => {
  let u = p.uuid.toString(), s = p.server, t = s.tickCount, blad = x => { p.tell(Text.of(x).red()); return 0 }
  if (wDrodze[u]) return blad('Już się szykujesz do drogi.')
  if (t - (ostatniaWalka[u] || -9999) < PO_WALCE) return blad('Najpierw skończ walkę (10 s spokoju).')
  if (t - (ostatniaPodroz[u] || -9999) < ODSTEP) return blad('Odpocznij jeszcze ' + Math.ceil((ODSTEP - t + ostatniaPodroz[u]) / 20) + ' s.')
  let x = p.x, y = p.y, z = p.z; wDrodze[u] = true
  p.tell(Text.of('Stój spokojnie 4 sekundy... (' + cenaTxt(cena) + ')').gold())
  s.scheduleInTicks(CZEKANIE, () => {
    wDrodze[u] = false
    if (p.isRemoved() || !p.isAlive()) return
    if (Math.abs(p.x - x) + Math.abs(p.y - y) + Math.abs(p.z - z) > 1.5) { blad('Ruszyłeś się, więc nic z tego.'); return }
    if (s.tickCount - (ostatniaWalka[u] || -9999) < CZEKANIE) { blad('Przerwała ci walka.'); return }
    let c = dokad(); if (!c) return
    if (!zaplac(p, cena)) return
    ostatniaPodroz[u] = s.tickCount
    s.runCommandSilent(`execute in ${c.dim} run tp ${p.username} ${c.x} ${c.y} ${c.z}`)
    s.runCommandSilent(`execute at ${p.username} run playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.5 1.2`)
  })
  return 1
}
const celSpawn = p => () => {
  let d = obozDane(p.server), sp = p.server.overworld().getSharedSpawnPos()
  return d.getBoolean('jest') ? { dim: 'minecraft:overworld', x: d.getInt('x') + 0.5, y: d.getInt('y'), z: d.getInt('z') + 5 } : { dim: 'minecraft:overworld', x: sp.getX() + 0.5, y: sp.getY(), z: sp.getZ() + 0.5 }
}
const doDomu = p => {
  let d = dane(p.server, p.uuid.toString()), r = p.getRespawnPosition()
  if (d.getInt('dom_lv') > 0) return podroz(p, CENY_PODROZY.home, () => ({ dim: d.getString('dom_dim'), x: d.getInt('dom_x') + 0.5, y: d.getInt('dom_y') + 0.6, z: d.getInt('dom_z') + 0.5 }))
  if (r) return podroz(p, CENY_PODROZY.home, () => ({ dim: String(p.getRespawnDimension().location()), x: r.getX() + 0.5, y: r.getY() + 0.6, z: r.getZ() + 0.5 }))
  p.tell(Text.of('Nie masz domu ani łóżka. Prześpij się gdzieś albo użyj Klucza do domu.').yellow()); return 0
}
const klik = (t, k, kol) => Text.of(t).color(kol).clickRunCommand(k)
const poprosTpa = (p, cel) => {
  if (p.uuid.equals(cel.uuid)) { p.tell(Text.of('Do siebie nie trzeba teleportu.').yellow()); return 0 }
  prosby[cel.uuid.toString()] = { kto: p.uuid.toString(), t: p.server.tickCount }
  p.tell(Text.of('Wysłano prośbę do ' + cel.username + '. Zapłacisz ' + cenaTxt(CENY_PODROZY.tpa) + ' dopiero po przeniesieniu.').gold())
  cel.tell(Text.of(p.username + ' chce się do ciebie przenieść.  ').gold().append(klik('[Zgoda] ', '/tpaccept', '#7FD88A')).append(klik('[Odmowa]', '/tpdeny', '#E07070')))
  return 1
}
const odpowiedzTpa = (cel, zgoda) => {
  let u = cel.uuid.toString(), q = prosby[u]; delete prosby[u]
  if (!q || cel.server.tickCount - q.t > 1200) { cel.tell(Text.of('Nie masz żadnej prośby (wygasa po minucie).').yellow()); return 0 }
  let p = cel.server.players.filter(x => x.uuid.toString() === q.kto)[0]
  if (!p) { cel.tell(Text.of('Tego gracza już nie ma.').yellow()); return 0 }
  if (!zgoda) { p.tell(Text.of(cel.username + ' odmawia.').red()); return 1 }
  cel.tell(Text.of('Zgoda wysłana.').green())
  return podroz(p, CENY_PODROZY.tpa, () => cel.isRemoved() ? null : { dim: String(cel.level.dimension), x: cel.x, y: cel.y, z: cel.z })
}
ServerEvents.commandRegistry(e => {
  let C = e.commands, A = e.arguments, g = c => c.source.playerOrException
  e.register(C.literal('spawn').executes(c => podroz(g(c), CENY_PODROZY.spawn, celSpawn(g(c)))))
  e.register(C.literal('home').executes(c => doDomu(g(c))))
  e.register(C.literal('tpa').then(C.argument('gracz', A.PLAYER.create(e)).executes(c => poprosTpa(g(c), A.PLAYER.getResult(c, 'gracz')))))
  e.register(C.literal('tpaccept').executes(c => odpowiedzTpa(g(c), true))); e.register(C.literal('tpdeny').executes(c => odpowiedzTpa(g(c), false)))
})
