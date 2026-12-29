// ManianowniaRPG: dziennik lagow i padow serwera -> kubejs/logi/lagi.json (najnowsze na gorze) oraz logs/kubejs/server.log
const LOGI = 'kubejs/logi/lagi.json', STAN = 'kubejs/logi/stan.json'
const $Pamiec = Java.loadClass('pl.manianownia.ui.Pamiec')
const $Data = Java.loadClass('java.time.LocalDateTime')
const teraz = () => String($Data.now()).substring(0, 19).replace('T', ' ')
const wpisLogu = (typ, tekst, wiecej) => {
  let w = []; try { let s = JsonIO.read(LOGI); if (s && s.wpisy) s.wpisy.forEach(x => { if (w.length < 149) w.push(x) }) } catch (err) {}
  let n = Object.assign({ kiedy: teraz(), typ: typ, co: tekst }, wiecej || {}); w.unshift(n)
  JsonIO.write(LOGI, { wpisy: w }); console.warn('[' + typ + '] ' + tekst + ' ' + JSON.stringify(wiecej || {}))
}
// co jest na serwerze: najliczniejsze byty i najgestsze miejsce
const zdjecie = s => {
  let typy = {}, miejsca = {}; let n = 0
  s.getAllLevels().forEach(l => l.getAllEntities().forEach(x => {
    n++; let t = String(x.type), m = String(l.dimension) + ' x ' + (Math.floor(x.x / 32) * 32 + 16) + ' z ' + (Math.floor(x.z / 32) * 32 + 16)
    typy[t] = (typy[t] || 0) + 1; miejsca[m] = (miejsca[m] || 0) + 1
  }))
  let top = (o, k) => Object.keys(o).sort((a, b) => o[b] - o[a]).slice(0, k).map(x => x + ': ' + o[x].toFixed(0))
  return { byty: n.toFixed(0), najwiecej: top(typy, 6), najgesciej: top(miejsca, 3), gracze: s.players.map(p => p.username + ' @ ' + p.level.dimension + ' ' + Math.round(p.x) + ' ' + Math.round(p.y) + ' ' + Math.round(p.z)), pamiec: String($Pamiec.opis()) }
}
let poprzedniTik = 0, suma = 0, tikow = 0, ostatniWpis = 0
ServerEvents.loaded(e => {
  try { let st = JsonIO.read(STAN); if (st && String(st.stan) === 'dziala') wpisLogu('PAD', 'Poprzednim razem serwer nie zamknął się normalnie (ostatni znak życia: ' + st.kiedy + '). Szczegóły: najnowszy plik w crash-reports albo koniec logs/latest.log z tamtej godziny (logs/*.gz).', { gracze: st.gracze }) } catch (err) { console.warn('logi: ' + err) }
  JsonIO.write(STAN, { stan: 'dziala', kiedy: teraz() }); poprzedniTik = 0
})
ServerEvents.unloaded(e => JsonIO.write(STAN, { stan: 'zamkniety', kiedy: teraz() }))
ServerEvents.tick(e => {
  let s = e.server, t = Date.now(), dt = poprzedniTik ? t - poprzedniTik : 50; poprzedniTik = t
  if (s.tickCount < 1200) return
  if (s.players.length > 0 && dt > 2000 && t - ostatniWpis > 15000) { ostatniWpis = t; wpisLogu('ZACIECIE', 'Serwer stanął na ' + (dt / 1000).toFixed(1) + ' s.', zdjecie(s)) }
  suma += Math.min(dt, 60000); tikow++
  if (tikow >= 1200) {
    let tps = Math.min(20, 1000 * tikow / suma); suma = 0; tikow = 0
    JsonIO.write(STAN, { stan: 'dziala', kiedy: teraz(), tps: tps.toFixed(1), gracze: s.players.map(p => String(p.username)) })
    if (s.players.length > 0 && tps < 15) wpisLogu('LAG', 'Średnio ' + tps.toFixed(1) + ' TPS przez ostatnią minutę (norma: 20).', zdjecie(s))
  }
})
ServerEvents.commandRegistry(e => {
  let C = e.commands
  e.register(C.literal('rpg').requires(s => s.hasPermission(2)).then(C.literal('lagi').executes(c => {
    let m = t => c.source.sendSystemMessage(t), s = JsonIO.read(LOGI), z = zdjecie(c.source.server)
    m(Text.of('Teraz: ' + z.byty + ' bytów, pamięć ' + z.pamiec + '. Najgęściej: ' + z.najgesciej[0]).gold())
    if (!s || !s.wpisy || s.wpisy.length == 0) { m(Text.of('Dziennik jest pusty, czyli dobrze.').green()); return 1 }
    let i = 0; s.wpisy.forEach(w => { if (i++ < 6) m(Text.of(w.kiedy + '  ' + w.typ + ': ' + w.co).gray()) })
    m(Text.of('Całość: kubejs/logi/lagi.json. Głębiej: /spark profiler').gray()); return 1
  })))
})
// osiagniecia, ktorych mod sam nie oglasza na czacie
PlayerEvents.advancement(e => {
  let w = e.advancement, a = w.advancement(), d = a.display()
  if (!d.isPresent() || a.parent().isEmpty()) return
  if (d.get().shouldAnnounceChat() && e.level.gameRules.getBoolean(Java.loadClass('net.minecraft.world.level.GameRules').RULE_ANNOUNCE_ADVANCEMENTS)) return
  e.server.tell(Text.of(e.player.username + ' zdobywa osiągnięcie ').append(Text.of('[').green()).append(d.get().getTitle().copy().green().hover(d.get().getDescription())).append(Text.of(']').green()))
})
