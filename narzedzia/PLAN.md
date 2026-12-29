# Plan paczki (ustalenia z morsu)
- Klasy: Mag (ogien/mroz/arkana), Paladyn, Kaplan, Wojownik, Lotrzyk, Lucznik, Wiedzmin (wilk/kot/niedzwiedz/gryf). Podklasa z questa pod koniec aktu I.
- Akty: I Pogranicze (Wroughtnaut, Skor, Night Lich), II Morze i piaski (Cornelia, Sirok, Kraken, Ancient Remnant), III Pieklo (Helvar, Ashlord, Netherite Monstrosity, Ignis), IV Niebo (Valkyrie Queen, Sun Spirit), V Pustka (Ender Guardian, Obsidilith, Smok, Leviathan), potem mityczne wersje.
- Questy: prowadza za raczke. KAZDY mod z zawartoscia ma swoje questy, zeby nic nie umknelo (bez FOMO). Kampania mowi, co dalej; poboczne ucza modow w momencie, gdy sa potrzebne. Nic nie znika na czas. Nagrody zbalansowane do etapu, czesto cos odblokowuja.
- Nie za latwo, grind ma miec sens. 4 graczy, czasem 5-6. Najslabszy PC: i5-5200U, HD 5500, 8 GB.
- Klawisze: po kazdej zmianie modow `python3 narzedzia/klawisze.py`; kazda zmiane skrotu wypisac graczom (options.txt nie nadpisuje sie sam).
- Jeden system unikow: Combat Roll. Roll z Bosses'Rise wylaczony, wiec jego bonusy do liczby rolli w loocie trzeba zastapic.
- Drzewka: `python3 narzedzia/drzewka.py` (NIE brac ze starej paczki). Efekty z modow skill-tree i witcher, wlasny uklad. Punkty: klasa 10, podklasa 11, Podroznik 11, zawsze MNIEJ niz koszt calego drzewka (trzeba wybierac).
- Wybor klasy: kubejs/server_scripts/klasy.js, osobno dla kazdego gracza. Questy odblokowuja przez: `/rpg podklasa <gracz>` (koniec aktu I), `/rpg mit <gracz>` (akt IV), `/rpg zwrot <gracz>` (zwrot punktow). Mistrzowska ksiega wiedzmina (witcher_rpg:master_spell_book) = dobra nagroda z questa.
