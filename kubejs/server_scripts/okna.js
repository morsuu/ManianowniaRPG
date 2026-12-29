// ManianowniaRPG: okna wyboru klasy i podklasy + tytul przy nicku
const tytulOkna = id => { let t = Text.of(''); GUI.strony[id].forEach(s => { t.append(Text.of(s[0]).font('kubejs:' + s[1]).color('#' + s[2])) }); return t }
const uiIkona = (id, nazwa, opis) => {
  const it = Item.of('kubejs:ui_' + id).withCustomName(Text.of(nazwa).gold().italic(false))
  return opis ? it.withLore([Text.of(opis).gray().italic(false)]) : it
}
const przycisk = (g, kol, wier, item, fn) => g.slot(kol, wier, s => { s.item = item; s.leftClicked = e => fn(); s.rightClicked = e => fn() })
const pole = (g, x1, x2, y1, y2, item, fn, pomin) => { for (let x = x1; x <= x2; x++) for (let y = y1; y <= y2; y++) if (x + ',' + y != pomin) przycisk(g, x, y, item, fn) }
const zaTik = (p, fn) => p.server.scheduleInTicks(1, () => fn())

const oknoKlas = p => {
  p.openChestGUI(tytulOkna('klasy'), 6, g => {
    Object.keys(KLASY).forEach((id, i) => {
      const k = GUI.klasy[id], fn = () => zaTik(p, () => oknoKlasy(p, id))
      pole(g, i + 1, i + 1, 1, 5, uiIkona('pusty', k.nazwa), fn, (i + 1) + ',2')
      przycisk(g, i + 1, 2, uiIkona(id, k.nazwa), fn)
    })
  })
}
const oknoSzczegolow = (p, strona, d, wstecz, wybierz) => p.openChestGUI(tytulOkna(strona), 6, g => {
  przycisk(g, 1, 1, uiIkona(strona, d.nazwa, d.opis), () => null)
  pole(g, 0, 2, 5, 5, uiIkona('pusty', 'Wstecz'), wstecz)
  pole(g, 4, 8, 5, 5, uiIkona('pusty', 'Wybieram: ' + d.nazwa, 'Ten wybór jest na stałe.'), wybierz)
})
const oknoKlasy = (p, id) => oknoSzczegolow(p, id, GUI.klasy[id], () => zaTik(p, () => oknoKlas(p)), () => { p.closeMenu(); wybierzKlase(p, id) })
const oknoPodklas = p => {
  const kid = dane(p.server, p.uuid.toString()).getString('klasa'), u = GUI.uklad[kid]
  p.openChestGUI(tytulOkna('pod_' + kid), 6, g => Object.keys(u).forEach(id => {
    const d = GUI.pod[id], c = u[id], fn = () => zaTik(p, () => oknoPodklasy(p, id))
    pole(g, c, c, 1, 5, uiIkona('pusty', d.nazwa), fn, c + ',2')
    przycisk(g, c, 2, uiIkona(id, d.nazwa), fn)
  }))
}
const oknoPodklasy = (p, id) => oknoSzczegolow(p, id, GUI.pod[id], () => zaTik(p, () => oknoPodklas(p)), () => { p.closeMenu(); wybierzPod(p, id.substring(id.indexOf('_') + 1)) })

// ---------- tytul: [Podklasa poziom] przy nicku, w TAB i na czacie ----------
const poziomDrzewka = (p, id) => { const e = drzewko(id).getExperience(); return e.isPresent() ? e.get().getLevel(p) : 0 }
const poziomPostaci = (p, d) => 1 + poziomDrzewka(p, d.getString('klasa')) + (d.getString('pod') === '' ? 0 : poziomDrzewka(p, d.getString('klasa') + '_' + d.getString('pod')))
const ostatniTytul = {}
const odswiezTytul = p => {
  const d = dane(p.server, p.uuid.toString()), kid = d.getString('klasa'), nick = String(p.username), sb = p.server.getScoreboard(), nt = 'rpg_' + p.uuid.toString().substring(0, 12)
  const nazwa = kid === '' ? '' : (d.getString('pod') === '' ? GUI.klasy[kid].nazwa : GUI.pod[kid + '_' + d.getString('pod')].nazwa) + ' ' + poziomPostaci(p, d)
  let t = sb.getPlayerTeam(nt)
  const tyt = TYTULY[d.getString('tytul')], pelna = nazwa + '|' + d.getString('tytul')
  if (ostatniTytul[nick] === pelna && t && sb.getPlayersTeam(nick)) return nazwa
  if (!t) t = sb.addPlayerTeam(nt)
  t.setPlayerPrefix(nazwa === '' ? Text.of('') : Text.of('[' + nazwa + '] ').color(KLASY[kid].kolor))
  t.setPlayerSuffix(tyt ? Text.of(' «' + tyt.nazwa + '»').color('#' + tyt.kolor) : Text.of(''))
  sb.addPlayerToTeam(nick, t)
  ostatniTytul[nick] = pelna
  return nazwa
}
PlayerEvents.loggedIn(e => { ostatniTytul[String(e.player.username)] = null; odswiezTytul(e.player) })
PlayerEvents.tick(e => { if (e.player.tickCount % 100 == 50 && !e.player.level.isClientSide()) odswiezTytul(e.player) })
// KubeJS na czas okna chowa ekwipunek i oddaje go tick po zamknieciu, kasujac wszystko, co doszlo w miedzyczasie:
// dlatego nic nie podnosimy przy otwartym oknie, a zestaw startowy wpada z opoznieniem (klasy.js)
ItemEvents.canPickUp(e => { if (String(e.player.containerMenu).indexOf('CustomChestMenu') >= 0) e.cancel() })

// druzyna FTB laczy caly postep questow, a u nas kazdy robi swoje
ServerEvents.command(e => {
  const t = String(e.input || '').replace('/', '')
  if (/^(ftbteams )?party (create|join)|^ftbteams party (create|join)/.test(t)) {
    const g = e.parseResults.context.source.player
    if (g) g.tell(Text.of('Drużyny FTB są tu wyłączone: połączyłyby wam cały postęp questów. Duże bossy i tak zaliczacie razem.').yellow())
    e.cancel()
  }
})
