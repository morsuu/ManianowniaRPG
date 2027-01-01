// Dane karty postaci (j) i listy TAB (t) z serwera -> mod manianownia_ui (narzedzia/ui)
const $DaneKarty = Java.loadClass('pl.manianownia.ui.Dane')
const $TekstJson = Java.loadClass('net.minecraft.network.chat.Component$Serializer')
const $TabLista = Java.loadClass('pl.manianownia.ui.TabLista')
NetworkEvents.dataReceived('manianownia', e => {
  if (e.data.contains('t')) $TabLista.ustaw(String(e.data.getString('t')))
  if (e.data.contains('j')) $DaneKarty.ustaw(String(e.data.getString('j')))
  // osiagniecie: gra zna polska nazwe, serwer nie -> odsylamy ja na Discorda (serwer: osiagniecia.js)
  if (e.data.contains('o')) {
    let r = e.player.level.registryAccess(), tl = k => String($TekstJson.fromJsonLenient(String(e.data.getString(k)), r).getString())
    e.player.sendData('manianownia_os', { nr: e.data.getInt('o'), t: tl('ot'), d: tl('od') })
  }
})
