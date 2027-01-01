// ManianowniaRPG: osiagniecia na Discordzie jako karta z glowa gracza i polska nazwa.
// Serwer zna tylko angielskie nazwy, wiec pyta gre gracza (client_scripts/karta.js); bez odpowiedzi w 3 s idzie angielska.
// W config/mc2discord.toml kanal musi miec subskrypcje "osiagniecie".
const $TekstJsonS = Java.loadClass('net.minecraft.network.chat.Component$Serializer')
const MA_DISCORDA = Platform.isLoaded('mc2discord')
const $Wiadomosci = MA_DISCORDA ? Java.loadClass('fr.denisd3d.mc2discord.core.MessageManager') : null
const $Mozliwe = MA_DISCORDA ? Java.loadClass('fr.denisd3d.mc2discord.shadow.discord4j.discordjson.possible.Possible') : null
let osCzeka = {}, osNr = 0
const bezZnakow = (t, n) => String(t).replace(/[\r\n]+/g, ' ').replace(/[*_`~|<>@\\]/g, '').substring(0, n)
const naDiscorda = (nick, uuid, tytul, opis) => {
  let tekst = '🏆 **' + bezZnakow(tytul, 100) + '**' + (opis ? '\n' + bezZnakow(opis, 250) : '')
  if (!MA_DISCORDA) { console.info('Discord: ' + nick + ' ' + tekst); return }
  try { $Wiadomosci.sendMessage(['osiagniecie', 'info'], tekst, $Mozliwe.of(nick + ' zdobywa osiągnięcie'), $Mozliwe.of('https://mc-heads.net/avatar/' + uuid + '/64')).subscribe() } catch (err) { console.warn('osiagniecia: ' + err) }
}
PlayerEvents.advancement(e => {
  let a = e.advancement.advancement(), d = a.display()
  if (!d.isPresent() || a.parent().isEmpty()) return
  let p = e.player, s = e.server, r = p.level.registryAccess(), ti = d.get().getTitle(), op = d.get().getDescription(), nr = ++osNr
  osCzeka[nr] = { u: p.uuid.toString(), n: String(p.username), t: String(ti.getString()), d: String(op.getString()) }
  p.sendData('manianownia', { o: NBT.i(nr), ot: String($TekstJsonS.toJson(ti, r)), od: String($TekstJsonS.toJson(op, r)) })
  s.scheduleInTicks(60, () => { let c = osCzeka[nr]; if (c) { delete osCzeka[nr]; naDiscorda(c.n, c.u, c.t, c.d) } })
})
NetworkEvents.dataReceived('manianownia_os', e => {
  let nr = e.data.getInt('nr'), c = osCzeka[nr]
  if (!c || c.u !== e.player.uuid.toString()) return
  delete osCzeka[nr]; naDiscorda(c.n, c.u, String(e.data.getString('t')) || c.t, String(e.data.getString('d')))
})
