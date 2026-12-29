// ManianowniaRPG: rozbijanie zbednego sprzetu u Dobrawy. Monety tylko za przedmioty z poziomem (z lochow i bossow), zeby nie dalo sie ich wykuwac.
let TIERY = null
const tiery = () => {
  if (TIERY) return TIERY
  TIERY = {}
  for (let t = 0; t <= 5; t++) ['weapons', 'armors', 'accessories', 'relics'].forEach(r => zTagu('tier_' + t + '_' + r).forEach(i => { if (!TIERY[i]) TIERY[i] = { t: t, r: r === 'relics' ? 'accessories' : r } }))
  return TIERY
}
const tierSprzetu = st => {
  let id = String(st.id), x = tiery()[id]
  if (/upgrade_crystal|diagram/.test(id)) return null
  if (x) return x
  if (id.startsWith('kubejs:zwoj_')) return { t: 3, r: 'zwoj' }
  if (UNIKATY_WIEDZMINA.indexOf(id) >= 0) return { t: 5, r: 'weapons' }
  if (/^(archers|rogues|paladins|wizards|witcher_rpg):aether_/.test(id)) return { t: 4, r: 'weapons' }
  if (id.startsWith('armory_rpgs:') && st.isDamageableItem()) return { t: 4, r: 'armors' }
  if (id.startsWith('witcher_rpg:') && st.isDamageableItem()) return { t: /grandmaster/.test(id) ? 4 : /mastercrafted|superior/.test(id) ? 3 : /enhanced/.test(id) ? 2 : 1, r: 'armors' }
  if (!st.isDamageableItem()) return null
  let t = /netherite/.test(id) ? 3 : /diamond/.test(id) ? 2 : /iron|chainmail|golden|turtle/.test(id) ? 1 : /leather|stone|wooden/.test(id) ? 0 : null
  if (t === null) t = id.startsWith('minecraft:') ? null : $Skala.getScaleFactor(st) > 0 ? 2 : null
  return t === null ? null : { t: t, r: 'weapons' }
}
const zestawKlasy = (k, id) => id.startsWith('armory_rpgs:') && (ZESTAWY[k] || []).some(z => id.indexOf(z) > 0)
const dlaMnie = (p, id) => { let w = LUP_KLASY[String(klasaGracza(p))]; let k = String(klasaGracza(p)); return !w || w.test(id) || zestawKlasy(k, id) || (/^(jewelry|relics_rpgs):/.test(id) && (DODATKI[k].test(id) || DODATKI_DLA_WSZYSTKICH.test(id))) || id.startsWith('kubejs:zwoj_' + klasaGracza(p)) }
const klasowy = id => /^(armory_rpgs|jewelry|relics_rpgs):/.test(id) || Object.keys(LUP_KLASY).some(k => LUP_KLASY[k].test(id))
// { cu, mat: [[id, ile, szansa]] } albo null
const wycen = (p, st) => {
  if (st.isEmpty()) return null
  let x = tierSprzetu(st); if (!x) return null
  let id = String(st.id), lv = Math.max(0, $Skala.getScaleFactor(st)), s = 1 + SZCZ_ROZBIJANIE * szczescie(p), m = []
  if (x.r === 'zwoj') return { cu: Math.round(60 * s), mat: [] }
  if (lv < 1 && x.t < 1) return null
  let cu = lv > 0 ? Math.max(1, Math.round((2 + x.t * 3) * (1 + lv * 0.2) * s)) : 0, sz = z => Math.min(1, (lv > 0 ? z : z * 0.5) * s)
  if (x.r === 'accessories') m.push(['minecraft:gold_ingot', Math.max(1, x.t), sz(1)])
  else if (x.t === 5) m.push(['kubejs:odlamek_duszy', 1, 1])
  else if (lv > 0 && /^(wizards|paladins):/.test(id)) m.push(['runes:' + (id.startsWith('wizards') ? 'arcane' : 'healing') + '_stone', 4 * (x.t + 1), 1])
  else if (x.t === 0) m.push(['minecraft:iron_nugget', 3, 1])
  else if (x.t === 1) m.push(['minecraft:iron_ingot', 1, sz(1)])
  else if (x.t === 2) m.push(['minecraft:diamond', 1, sz(0.5)])
  else m.push(['minecraft:netherite_scrap', 1, sz(x.t === 3 ? 0.3 : 0.6)])
  if (lv > 0 && st.isEnchanted()) m.push(['minecraft:experience_bottle', 2, 1])
  return { cu: cu, mat: m }
}
const opisWyceny = w => {
  let o = []; if (w.cu > 0) o.push(Text.of(cenaTxt(w.cu)).gold().italic(false))
  w.mat.forEach(m => o.push(Text.of((m[2] < 1 ? Math.round(m[2] * 100) + '% na ' : '') + m[1] + 'x ').gray().append(Item.of(m[0]).hoverName).italic(false))); return o
}
const rozbij = (p, lista) => {
  let cu = 0, mat = {}, n = 0
  lista.forEach(q => {
    let st = p.inventory.getItem(q.slot); if (st.isEmpty() || String(st.id) !== q.id || st.count !== 1) return
    let w = wycen(p, st); if (!w) return
    cu += w.cu; n++; w.mat.forEach(m => { if (Math.random() < m[2]) mat[m[0]] = (mat[m[0]] || 0) + m[1] })
    p.inventory.setItem(q.slot, Item.of('minecraft:air'))
  })
  if (n == 0) return 0
  let reszta = cu; [['gold', 100], ['iron', 10], ['copper', 1]].forEach(m => { let k = Math.floor(reszta / m[1]); reszta -= k * m[1]; while (k > 0) { let i = Math.min(64, k); p.give(Item.of('lightmanscurrency:coin_' + m[0], i)); k -= i } })
  Object.keys(mat).forEach(i => p.give(Item.of(i, mat[i])))
  p.addTag('rozbijal'); p.server.runCommandSilent(`execute at ${p.username} run playsound minecraft:block.anvil.use player ${p.username} ~ ~ ~ 0.7 0.8`)
  let t = Text.of('Rozbite: ' + n + ' szt.').gold(); if (cu > 0) t.append(Text.of('  ' + cenaTxt(cu)).yellow())
  Object.keys(mat).forEach(i => t.append(Text.of('  ' + Math.round(mat[i]) + 'x ').gray()).append(Item.of(i).hoverName)); p.tell(t); return n
}
// ekwipunek glowny (bez paska, zbroi i drugiej reki) -> siatka 9x3
const oknoRozbij = p => {
  let l = []
  for (let i = 9; i < 36; i++) { let st = p.inventory.getItem(i), w = st.count === 1 ? wycen(p, st) : null; if (w) l.push({ slot: i, id: String(st.id), st: st.copy(), w: w, zaz: false, obcy: klasowy(String(st.id)) && !dlaMnie(p, String(st.id)), unikat: tierSprzetu(st).t >= 5 }) }
  if (l.length == 0) { p.tell(Text.of('Nie masz w plecaku nic do rozbicia. Paska i założonych rzeczy nie ruszam.').yellow()); return 0 }
  pokazRozbij(p, l); return 1
}
const pokazRozbij = (p, l) => p.openChestGUI(tytulOkna('rozbij'), 6, g => {
  l.forEach(q => {
    let o = opisWyceny(q.w); if (q.unikat) o.push(Text.of('To UNIKAT. Na pewno?').lightPurple().italic(false)); if (q.obcy) o.push(Text.of('Nie dla twojej klasy').darkGray().italic(false))
    o.push(q.zaz ? Text.of('✔ ZAZNACZONE').red().bold().italic(false) : Text.of('Kliknij, żeby zaznaczyć').yellow().italic(false))
    let ik = q.zaz ? Item.of('minecraft:red_stained_glass_pane').withCustomName(q.st.hoverName) : q.st.copy()
    przycisk(g, q.slot % 9, Math.floor(q.slot / 9), ik.withLore(o), () => { q.zaz = !q.zaz; zaTik(p, () => pokazRozbij(p, l)) })
  })
  let z = l.filter(q => q.zaz), cu = 0; z.forEach(q => { cu += q.w.cu })
  pole(g, 0, 8, 4, 4, uiIkona('pusty', 'Zaznacz sprzęt innych klas', 'Unikaty musisz zaznaczyć ręcznie.'), () => { l.forEach(q => { if (q.obcy && !q.unikat) q.zaz = true }); zaTik(p, () => pokazRozbij(p, l)) })
  pole(g, 0, 2, 5, 5, uiIkona('pusty', 'Zamknij'), () => p.closeMenu())
  pole(g, 4, 8, 5, 5, uiIkona('pusty', z.length == 0 ? 'Najpierw coś zaznacz' : 'Rozbij: ' + z.length + ' szt.', cu > 0 ? 'Monety: ' + cenaTxt(cu) : null), () => { if (z.length == 0) return; p.closeMenu(); p.server.scheduleInTicks(6, () => rozbij(p, z)) })
})
ServerEvents.commandRegistry(e => e.register(e.commands.literal('rpg').requires(s => s.hasPermission(2)).then(e.commands.literal('okno_rozbij').then(e.commands.argument('gracz', e.arguments.PLAYER.create(e)).executes(c => { let p = e.arguments.PLAYER.getResult(c, 'gracz'); p.server.scheduleInTicks(3, () => oknoRozbij(p)); return 1 })))))
