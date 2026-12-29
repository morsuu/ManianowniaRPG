// ManianowniaRPG: dane dla listy graczy pod TAB i statusu na Discordzie (rysuje mod manianownia_ui)
const KOLORY_KLAS = { mag: '3FB8D9', paladyn: 'E2B93B', kaplan: 'D9DBE6', wojownik: 'E05548', lotrzyk: '4FBF85', lucznik: '9FD15C', wiedzmin: 'D9923F' }
const NAZWY_AKTOW = ['Akt I: Pogranicze', 'Akt II: Morze i piaski', 'Akt III: Piekło', 'Akt IV: Niebo', 'Akt V: Pustka', 'Mityczni bossowie']
const NAZWY_WYMIAROW = { 'minecraft:overworld': 'Świat', 'minecraft:the_nether': 'Nether', 'minecraft:the_end': 'Kres', 'aether:the_aether': 'Aether' }
const aktGracza = p => { let n = 0; for (let i = 1; i <= 5; i++) if (p.tags.contains(KONCE_AKTOW[i])) n = i; return NAZWY_AKTOW[n] }
const wierszTab = p => {
  let d = dane(p.server, p.uuid.toString()), k = String(d.getString('klasa')), po = String(d.getString('pod')), t = TYTULY[d.getString('tytul')], w = String(p.level.dimension)
  return { u: p.uuid.toString(), n: String(p.username), k: k === '' ? '' : po === '' ? KLASY[k].nazwa : KLASY[k].pod[po], kk: KOLORY_KLAS[k] || 'ECE6F5', l: k === '' ? 0 : Math.round(poziomPostaci(p, d)), t: t ? t.nazwa : '', tk: t ? t.kolor : 'ECE6F5', a: k === '' ? '' : aktGracza(p), h: Math.ceil(p.health), m: Math.ceil(p.maxHealth), w: NAZWY_WYMIAROW[w] || w.split(':')[1] }
}
let tabCzas = 0, tabTps = 20
ServerEvents.tick(e => {
  let s = e.server; if (s.tickCount % 40 != 0) return
  let t = Date.now(); if (tabCzas) tabTps = tabTps * 0.6 + Math.min(20, 40000 / Math.max(1, t - tabCzas)) * 0.4; tabCzas = t
  if (s.players.length == 0) return
  let dz = s.overworld().getDayTime(), h = Math.floor(dz / 1000 + 6) % 24, mi = Math.floor((dz % 1000) * 0.06)
  let o = JSON.stringify({ max: s.getMaxPlayers(), tps: tabTps.toFixed(1), czas: 'Dzień ' + (Math.floor(dz / 24000) + 1).toFixed(0) + ', ' + (h < 10 ? '0' : '') + h.toFixed(0) + ':' + (mi < 10 ? '0' : '') + mi.toFixed(0), g: s.players.map(p => wierszTab(p)) })
  s.players.forEach(p => p.sendData('manianownia', { t: o }))
})
