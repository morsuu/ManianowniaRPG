# Plan paczki (ustalenia z morsu)
- Klasy: Mag (ogien/mroz/arkana), Paladyn, Kaplan, Wojownik, Lotrzyk, Lucznik, Wiedzmin (wilk/kot/niedzwiedz/gryf). Podklasa z questa pod koniec aktu I.
- Akty: I Pogranicze (Wroughtnaut, Skor, Night Lich), II Morze i piaski (Cornelia, Sirok, Kraken, Ancient Remnant), III Pieklo (Helvar, Ashlord, Netherite Monstrosity, Ignis), IV Niebo (Valkyrie Queen, Sun Spirit), V Pustka (Ender Guardian, Obsidilith, Smok, Leviathan), potem mityczne wersje.
- Questy: prowadza za raczke. KAZDY mod z zawartoscia ma swoje questy, zeby nic nie umknelo (bez FOMO). Kampania mowi, co dalej; poboczne ucza modow w momencie, gdy sa potrzebne. Nic nie znika na czas. Nagrody zbalansowane do etapu, czesto cos odblokowuja.
- Nie za latwo, grind ma miec sens. 4 graczy, czasem 5-6. Najslabszy PC: i5-5200U, HD 5500, 8 GB.
- Klawisze: po kazdej zmianie modow `python3 narzedzia/klawisze.py`; kazda zmiane skrotu wypisac graczom (options.txt nie nadpisuje sie sam).
- Jeden system unikow: Combat Roll. Roll z Bosses'Rise wylaczony, wiec jego bonusy do liczby rolli w loocie trzeba zastapic.
- Drzewka: `python3 narzedzia/drzewka.py` (NIE brac ze starej paczki). Efekty z modow skill-tree i witcher, wlasny uklad. Punkty: klasa 10, podklasa 11, Podroznik 11, zawsze MNIEJ niz koszt calego drzewka (trzeba wybierac).
- Wybor klasy: kubejs/server_scripts/klasy.js, osobno dla kazdego gracza. Questy odblokowuja przez: `/rpg podklasa <gracz>` (koniec aktu I), `/rpg mit <gracz>` (akt IV), `/rpg zwrot <gracz>` (zwrot punktow). Mistrzowska ksiega wiedzmina (witcher_rpg:master_spell_book) = dobra nagroda z questa.
- Bossowie: `python3 narzedzia/bossowie.py` (poziomy 1-8, akty, statystyki, budowle poziom 1-6, skalowanie na gracza: moby +15% zdrowia, bossowie +45%). Lup osobisty pod klase, mityczne pieczecie i esencja (+1 poziom, max 12): kubejs/server_scripts/bossowie.js. Test: `/rpgtest`.
- Gracz dostaje tagi `ubity_<mod>_<boss>` i `mit_ubity_<id>`: questy moga na nich polegac.
- Liczby bossow sa wstepne, do strojenia po graniu.
- Questy: `python3 narzedzia/questy.py` (15 rozdzialow). ID sprawdzane z narzedzia/dane/zrzut_*.json; po zmianie modow odswiez zrzuty. Postep wspolny dla druzyny FTB, nagrody osobiste. Bossowie zaliczani tagami `ubity_*`.
- Dom: kubejs/server_scripts/dom.js, klucz na lozku, 12 kategorii po 3 pkt + 1 za rodzaj ozdoby, progi 15/32/50/70/90.

## 0.5.0: zasady postępu, okna, styl
- Questy: każdy osobno (drużyny FTB zablokowane w `okna.js`). Duży boss zalicza i daje łup każdemu, kto trafił choć raz; mniejszy boss (`MALI` w `bossowie.py`) zalicza tylko dobijającemu, łup dostają wszyscy trafiający.
- XP klas: zabójca 100%, reszta w 48 kratkach 60% (skrypt, nie `team_sharing`).
- Okna klas: `gui.py` rysuje tło jako glify czcionki w tytule skrzyni; logika w `okna.js`. Tytuł przy nicku: zespół scoreboardu `rpg_*`, poziom = 1 + klasa + podklasa.
- Styl: `styl.py` (fiolet + złoto) rysuje menu, przyciski, pasek, tła questów i drzewek. Menu Aquamirae i Cumulus wyłączone w configu.
- W KubeJS licznik ticków to `tickCount`, nie `age`.

## 0.6.0: przegląd w prawdziwej grze
- Klasy: mag startuje kosturem (różdżka nowicjusza ma tylko ogień), paladyn buława + tarcza, łotrzyk sztylet w obu rękach, księga zakłada się sama.
- `budowle.py`: odstępy (Cristel Lib) i biomy Terralith dla budowli z questów. Sprawdzone `loc.py` na 3 ziarnach.
- `nazwy_budowli.py`: polskie nazwy w Kompasie Odkrywcy = nazwy w questach. `lint.py` szuka martwych odwołań.
- Bosses'Rise (Yeti, Kraken, Rycerz) znika bez zdarzenia śmierci: `zniknalBoss` w `bossowie.js` łapie EntityLeaveLevelEvent.
- Gwiazda dusz co 12 zabójstw (4 ołtarze w wieży). Smok Kresu x2.6, Wither x1.5 zdrowia.

## 0.7.0: napisy i obóz
- `tlumacz_reszte.py <katalog modów>`: ręczne napisy z `dane/tlumaczenia/*.txt` + składane nazwy mebli i dachów -> kubejs/assets/manianownia_pl. Pilnuje kluczy i znaczników (%s, {x}). Celowo pominięte: ustawienia modów, jaja spawnujące, podpisy dźwięków.
- `postacie.py`: presety Easy NPC (Bogusz, Dobrawa, Mira). Presety MUSZĄ leżeć w `data/<ns>/easy_npc/preset/`. Easy NPC sprawdza tylko, że gracz MA tag, więc etapy rozmów liczy `oboz.js` (`etap_*`, dane w `a_dane_postaci.js`).
- `oboz.js`: obóz stawia się sam przy pierwszym wejściu gracza, do 56 kratek od startu, na płaskim i niezabudowanym terenie. `/oboz` podaje miejsce, `/rpg oboz` (OP) stawia go tam, gdzie stoisz.

## 0.8.0: lista 14 punktów
- `narzedzia/ui/`: własny mod kliencki (Java, `zbuduj.sh <libraries klienta>` -> mods/manianownia-ui-1.0.0.jar): paski HP (F6/F7), karta postaci (P). Dane z serwera: `wyslijKarte` w `a_tytuly.js` -> `client_scripts/karta.js` -> `Dane.ustaw`. Jar jest też na serwerze (klasa `Pamiec` dla dziennika lagów).
- Płatności: `a_monety.js`, `zaplac(gracz, miedziaki)` bierze z portfela, potem z ekwipunku. Portfele zbierają monety od najtańszego (config lightmanscurrency-server.txt), dlatego sklep to teraz okno /sklep, a nie questy.
- `elity.js`: 6% potworów (9% poza światem), z tego 8% prastarych. Nazwa zaczyna się od ★ i po tym poznaje je mod UI.
- `logi.js`: kubejs/logi/lagi.json (ZACIECIE > 2 s, LAG < 15 TPS przez minutę, PAD po nieczystym zamknięciu), `/rpg lagi`.
- Rhino: w funkcjach wołanych wiele razy `let`, nie `const`. `java.lang.Runtime` i `getGameTime()` są niedostępne (`level.time`).
- Na NeoForge nie ma pluginów Bukkit, więc komendy i ekonomia muszą być w paczce.

## 0.9.0: szczęście, rozbijanie, zwoje, towar po aktach
- Szczęście (`a_szczescie.js`): za punkt +15% szans na rzadki łup bossów, +20% monet z elit, +10% z rozbijania. Vanilla: tylko wędkowanie i garstka skrzyń. Te same liczby są wpisane w `KartaPostaci.java`.
- Rozbijanie (`rozbij.js`): monety TYLKO za przedmioty z poziomem (Dungeon Difficulty), inaczej dałoby się je wykuwać. Unikaty zaznacza się ręcznie, dają odłamek duszy.
- Mennica z Lightman's Currency wyłączona (config lightmanscurrency-common.txt): 1 szmaragd = szmaragdowa moneta psuł całą ekonomię.
- Zwoje (`startup_scripts/zwoje.js`, `a_zwoje.js`): 3 na klasę, premie procentowe liczą się od sprzętu (łuk, zbroja), więc bez niego są zerowe.
- `sklep.js`: pole `akt` = towar po bossie kończącym akt.
- Easy NPC trzyma kopię rozmów w świecie: `odswiezPostacie` wstawia postacie od nowa, gdy zmieni się WERSJA_POSTACI.
- Następne: arena z falami (0.10.0).

## 0.9.1: martwe atrybuty i wybór sprzętu
- Nowe mody: Armory (16 zestawów, poziom 5 zbroi) i Relics (48 relikwii, slot spell_trinket był pusty).
- Tag `tier_4_weapons` jest w grze PUSTY (rubin/aeternium wymagają BetterEnd/BetterNether). 4. poziom = broń `*:aether_*` (`bronAetheru`).
- Martwe w tej paczce: spell_power lightning/soul/air/water/earth/nature, kryształy ulepszeń mrpg_lib. Klejnoty podmienione, zaklęcia typhoon/stonebloom i kryształy wycięte z tagów (`martwe.js`). Nie usuwać zaklęć ani klejnotów z rejestru: przedmioty graczy by przepadły.
- Tytuły: `atak` i `szyb` obejmują wszystkie klasy (GRUPY_). Dom poziom 5: siła zależna od klasy.
- Biżuteria i relikwie z bossów są dobierane do klasy (`DODATKI`).

## 0.9.2: obóz zawsze staje
- `szukajPlacu` ocenia miejsce (spadek, drzewa, woda) i zawsze bierze najlepsze w promieniu 104 kratek; wycina drzewa na placu, robi nasyp. Robi to serwer 3 s po starcie, bez graczy. Punkt startu świata przenosi się do obozu. `/rpg oboz_szukaj` = od nowa.
- Craftserve daje NeoForge 21.1.268 (my budujemy na 269): serwer i połączenie klienta 269 -> 268 sprawdzone. Nie dodawać modów wymagających 269+.

## 0.9.3: lista TAB i status na Discordzie
- `ui/TabLista.java` + `server_scripts/tab.js`: dane co 2 s kanalem `manianownia` (klucz `t`), `client_scripts/karta.js` rozdziela. Bez danych przez 15 s wraca zwykla lista.
- `ui/Discord.java`: IPC w osobnym watku, bez dodatkowego moda; Application ID w `config/manianownia-discord.properties` (pusty = wylaczone). Wylacznik w karcie postaci (Ustawienia).

## 0.9.4
- Wpisany Application ID statusu na Discordzie.

## 0.9.5
- Questy domu: poprawiony czas premii (1,5-3,5 h).

## 0.9.6
- Logo (instalacja/logo.png) w statusie Discorda, server-icon z logo. Przy zmianie obrazka zmienic NAZWE pliku, bo Discord trzyma stary w pamieci.

## 0.9.7: czat gra <-> Discord
- mc2discord (side = "server" w lock.json, gracze go nie pobieraja). Ustawienia z tokenem istnieja TYLKO na serwerze w config/mc2discord.toml, NIGDY w repo (publiczne).
- broadcast_commands bez tellraw, bo skrypty wysylaja nim prywatne komunikaty.

## 0.9.8: ladne osiagniecia na Discordzie
- `server_scripts/osiagniecia.js`: karta (EMBED) z glowa gracza; nazwe po polsku podaje gra gracza (kanal `manianownia_os`), po 3 s bez odpowiedzi idzie angielska. Subskrypcja kanalu: `osiagniecie` (zamiast `player_advancement`).
- Na serwerze dwa bloki [[Channels.Channel]] z tym samym id: czat = WEBHOOK, reszta = EMBED.

## 0.9.9: naprawa ekonomii
- Lightman's Currency samo dorzucalo monety: zombie sr. 20 miedz., enderman 230, skrzynia z lochu 1300, bastion 80 000. Lup z mobow wylaczony (`loot.entities.enabled=false`), skrzynie tylko T1 (sr. 16) i T2 (sr. 110). Zwykly potwor: 25% na 1-2 miedziaki (elity.js).
- Skrzynie Lootr sa osobne dla kazdego gracza, wiec kazda moneta w skrzyni liczy sie razy liczba graczy.
