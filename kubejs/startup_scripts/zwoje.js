// Zwoje klasowe: jeden aktywny naraz, plus i minus. Dzialanie: server_scripts/a_zwoje.js, ikony: narzedzia/tekstury.py
global.ZWOJE = {
  mag_zar: { k: 'mag', nazwa: 'Zwój Żaru', plus: '+12% mocy ognia', minus: '-10% mocy mrozu', p: [['spell_power:fire', 0.12, '%'], ['spell_power:frost', -0.1, '%']] },
  mag_szron: { k: 'mag', nazwa: 'Zwój Szronu', plus: '+12% mocy mrozu', minus: '-10% mocy ognia', p: [['spell_power:frost', 0.12, '%'], ['spell_power:fire', -0.1, '%']] },
  mag_otchlan: { k: 'mag', nazwa: 'Zwój Szklanej Duszy', plus: '+12% mocy arkanów i +5% szybkości czarów', minus: '-4 HP', p: [['spell_power:arcane', 0.12, '%'], ['spell_power:haste', 0.05, '%'], ['minecraft:generic.max_health', -4, '+']] },
  paladyn_bastion: { k: 'paladyn', nazwa: 'Zwój Bastionu', plus: '+15% pancerza i +20% odporności na odrzut', minus: '-8% obrażeń', p: [['minecraft:generic.armor', 0.15, '%'], ['minecraft:generic.knockback_resistance', 0.2, '+'], ['minecraft:generic.attack_damage', -0.08, '%']] },
  paladyn_gniew: { k: 'paladyn', nazwa: 'Zwój Gniewu', plus: '+12% obrażeń', minus: '-12% pancerza', p: [['minecraft:generic.attack_damage', 0.12, '%'], ['minecraft:generic.armor', -0.12, '%']] },
  paladyn_swiatlo: { k: 'paladyn', nazwa: 'Zwój Światła', plus: '+15% mocy leczenia i światła', minus: '-6% szybkości ataku', p: [['spell_power:healing', 0.15, '%'], ['minecraft:generic.attack_speed', -0.06, '%']] },
  kaplan_laska: { k: 'kaplan', nazwa: 'Zwój Łaski', plus: '+14% mocy leczenia i światła', minus: '-5% szybkości ruchu', p: [['spell_power:healing', 0.14, '%'], ['minecraft:generic.movement_speed', -0.05, '%']] },
  kaplan_psalm: { k: 'kaplan', nazwa: 'Zwój Psalmu', plus: '+12% szybkości czarów', minus: '-5% mocy leczenia i światła', p: [['spell_power:haste', 0.12, '%'], ['spell_power:healing', -0.05, '%']] },
  kaplan_ofiara: { k: 'kaplan', nazwa: 'Zwój Ofiary', plus: '+6 HP', minus: '-5% szybkości czarów', p: [['minecraft:generic.max_health', 6, '+'], ['spell_power:haste', -0.05, '%']] },
  wojownik_furia: { k: 'wojownik', nazwa: 'Zwój Furii', plus: '+12% szybkości ataku', minus: '-12% pancerza', p: [['minecraft:generic.attack_speed', 0.12, '%'], ['minecraft:generic.armor', -0.12, '%']] },
  wojownik_kolos: { k: 'wojownik', nazwa: 'Zwój Kolosa', plus: '+8 HP', minus: '-6% szybkości ruchu', p: [['minecraft:generic.max_health', 8, '+'], ['minecraft:generic.movement_speed', -0.06, '%']] },
  wojownik_kat: { k: 'wojownik', nazwa: 'Zwój Kata', plus: '+12% obrażeń', minus: '-4 HP', p: [['minecraft:generic.attack_damage', 0.12, '%'], ['minecraft:generic.max_health', -4, '+']] },
  lotrzyk_cien: { k: 'lotrzyk', nazwa: 'Zwój Cienia', plus: '+10% szybkości ruchu i +25% odnawiania przewrotu', minus: '-4 HP', p: [['minecraft:generic.movement_speed', 0.1, '%'], ['combat_roll:recharge', 0.25, '%'], ['minecraft:generic.max_health', -4, '+']] },
  lotrzyk_zadlo: { k: 'lotrzyk', nazwa: 'Zwój Żądła', plus: '+12% obrażeń', minus: '-15% pancerza', p: [['minecraft:generic.attack_damage', 0.12, '%'], ['minecraft:generic.armor', -0.15, '%']] },
  lotrzyk_taniec: { k: 'lotrzyk', nazwa: 'Zwój Tańca Ostrzy', plus: '+14% szybkości ataku', minus: '-5% obrażeń', p: [['minecraft:generic.attack_speed', 0.14, '%'], ['minecraft:generic.attack_damage', -0.05, '%']] },
  lucznik_sokol: { k: 'lucznik', nazwa: 'Zwój Sokoła', plus: '+12% obrażeń z łuku', minus: '-5% szybkości ruchu', p: [['ranged_weapon:damage', 0.12, '%'], ['minecraft:generic.movement_speed', -0.05, '%']] },
  lucznik_wiatr: { k: 'lucznik', nazwa: 'Zwój Wiatru', plus: '+14% szybkości strzału', minus: '-5% obrażeń z łuku', p: [['ranged_weapon:haste', 0.14, '%'], ['ranged_weapon:damage', -0.05, '%']] },
  lucznik_lowca: { k: 'lucznik', nazwa: 'Zwój Łowcy', plus: '+10% szybkości ruchu i +5% obrażeń z łuku', minus: '-4 HP', p: [['minecraft:generic.movement_speed', 0.1, '%'], ['ranged_weapon:damage', 0.05, '%'], ['minecraft:generic.max_health', -4, '+']] },
  wiedzmin_znaki: { k: 'wiedzmin', nazwa: 'Zwój Znaków', plus: '+15% mocy znaków', minus: '-6% obrażeń', p: [['witcher_rpg:sign_intensity', 0.15, '%'], ['minecraft:generic.attack_damage', -0.06, '%']] },
  wiedzmin_srebro: { k: 'wiedzmin', nazwa: 'Zwój Srebra', plus: '+12% obrażeń', minus: '-10% mocy znaków', p: [['minecraft:generic.attack_damage', 0.12, '%'], ['witcher_rpg:sign_intensity', -0.1, '%']] },
  wiedzmin_mutagen: { k: 'wiedzmin', nazwa: 'Zwój Mutagenu', plus: '+6 HP i +5% szybkości ruchu', minus: '-12% pancerza', p: [['minecraft:generic.max_health', 6, '+'], ['minecraft:generic.movement_speed', 0.05, '%'], ['minecraft:generic.armor', -0.12, '%']] }
}
global.KLASA_ZWOJU = { mag: 'maga', paladyn: 'paladyna', kaplan: 'kapłana', wojownik: 'wojownika', lotrzyk: 'łotrzyka', lucznik: 'łucznika', wiedzmin: 'wiedźmina' }
StartupEvents.registry('item', e => Object.keys(global.ZWOJE).forEach(id => {
  let z = global.ZWOJE[id]
  e.create('zwoj_' + id).displayName(z.nazwa).rarity('rare').maxStackSize(1).tooltip(Text.of('Tylko dla ' + global.KLASA_ZWOJU[z.k]).gold())
    .tooltip(Text.of(z.plus).green()).tooltip(Text.of(z.minus).red()).tooltip(Text.of('Prawy klik: włącza. Działa jeden zwój naraz.').gray())
}))
