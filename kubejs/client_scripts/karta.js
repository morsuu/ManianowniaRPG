// Dane karty postaci z serwera -> okno moda manianownia_ui (narzedzia/ui)
const $DaneKarty = Java.loadClass('pl.manianownia.ui.Dane')
NetworkEvents.dataReceived('manianownia', e => $DaneKarty.ustaw(String(e.data.getString('j'))))
