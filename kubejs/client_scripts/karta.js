// Dane karty postaci (j) i listy TAB (t) z serwera -> mod manianownia_ui (narzedzia/ui)
const $DaneKarty = Java.loadClass('pl.manianownia.ui.Dane')
const $TabLista = Java.loadClass('pl.manianownia.ui.TabLista')
NetworkEvents.dataReceived('manianownia', e => {
  if (e.data.contains('t')) $TabLista.ustaw(String(e.data.getString('t')))
  if (e.data.contains('j')) $DaneKarty.ustaw(String(e.data.getString('j')))
})
