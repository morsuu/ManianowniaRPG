// ManianowniaRPG: rzeczy, ktore w tej paczce nic nie daja (sa dla klas z modow, ktorych nie mamy), znikaja z lupu i zaklinania.
// Klejnoty blyskawic i dusz sa podmienione w data/jewelry/gem_cut.
ServerEvents.tags('item', e => ['ascetic', 'general', 'ravager', 'virtuoso', 'warden'].forEach(x => e.remove('rpg_series:loot_tier/tier_5_armors', 'mrpg_lib:' + x + '_upgrade_crystal')))
ServerEvents.tags('enchantment', e => ['mrpg_lib:typhoon', 'mrpg_lib:stonebloom'].forEach(x => ['non_treasure', 'in_enchanting_table', 'on_random_loot', 'tradeable', 'on_traded_equipment'].forEach(t => e.remove('minecraft:' + t, x))))
