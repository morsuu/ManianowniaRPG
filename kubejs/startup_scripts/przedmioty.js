// ManianowniaRPG: przedmioty endgame
StartupEvents.registry('item', e => {
  e.create('odlamek_duszy').displayName('Odłamek duszy').rarity('uncommon').tooltip(Text.of('Zostaje po bossie. Składnik mitycznych pieczęci.').gray())
  e.create('esencja_mityczna').displayName('Mityczna esencja').rarity('epic').glow(true)
    .tooltip(Text.of('Trzymaj w głównej ręce, a sprzęt w drugiej.').gray()).tooltip(Text.of('Prawy klik: poziom przedmiotu +1 (do 12).').lightPurple())
  e.create('klucz_domu').displayName('Klucz do domu').maxStackSize(1).tooltip(Text.of('Prawy klik na łóżku: ocenia dom i włącza jego premie.').gray())
  const P = { lich: 'Mitycznego Licza', paladyn: 'Upadłego Paladyna', ignis: 'Ignisa Nieugaszonego', zwiastun: 'Mitycznego Zwiastuna', straznik: 'Strażnika Pustki', kolos: 'Obsydianowego Kolosa' }
  Object.keys(P).forEach(k => e.create('pieczec_' + k).displayName('Pieczęć ' + P[k]).rarity('epic').maxStackSize(1)
    .tooltip(Text.of('Prawy klik na ziemi: przyzywa mitycznego bossa.').gray()).tooltip(Text.of('Zbierz ekipę i dużo miejsca!').red()))
})
