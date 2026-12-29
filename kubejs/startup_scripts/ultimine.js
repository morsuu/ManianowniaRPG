// FTB Ultimine dziala dopiero po zakupie w /sklep (tag "ultimine"). Klient tagow nie zna, wiec serwer mowi mu o tym w danych karty postaci.
const $Ograniczenia = Java.loadClass('dev.ftb.mods.ftbultimine.api.restriction.RegisterRestrictionHandlerEvent')
let daneKarty = null
$Ograniczenia.REGISTER.register(r => r.register(p => {
  if (!p.level.isClientSide()) return p.tags.contains('ultimine')
  if (daneKarty === null) daneKarty = Java.loadClass('pl.manianownia.ui.Dane')
  return daneKarty.ultimine
}))
