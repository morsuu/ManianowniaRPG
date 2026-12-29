// ManianowniaRPG: co daje szczescie (generic.luck). Te same liczby pokazuje karta postaci (KartaPostaci.java) - zmieniaj razem.
const SZCZ_LUP = 0.15, SZCZ_MONETY = 0.2, SZCZ_ROZBIJANIE = 0.1 // za kazdy punkt
const szczescie = p => { try { return Math.max(-3, Math.min(10, p.getAttributeTotalValue('minecraft:generic.luck'))) } catch (err) { return 0 } }
const szansa = (p, baza) => Math.random() < Math.min(0.95, baza * Math.max(0.2, 1 + SZCZ_LUP * szczescie(p)))
