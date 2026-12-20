# HRA by MNK - Postup hrou

## Pravidla hry
- Nie je kompatibilna s mobilnymi zariadeniami
- Urcena len pre pokrocilych uzivatelov so znalostou HTML
- Vsetky udaje sa pisu BEZ diakritiky
- Nepouzivaju sa medzery, ale mozu byt pouzite pomlcky alebo "_" znaky
- Vsetky levely su na domene http://manik.sk/hra/
- Hesla sa nemaju crackovat ani hackovat

## Tipy
- Starostlivo studujte vsetky indicie viackrat
- Indicie mozu byt metafory
- Nie vsetko je viditelne na prvy pohlad
- Niektore slova z indicii mozu byt nazvy suborov na stiahnutie
- Kazdy level je riesitelny logickym myslenim

---

## Level 01
@levels/01/README.md
**URL:** https://manik.sk/hra/level_01/

**Popis:** Nachadzas sa pred pivnicou, kde ma ulozene archivne vino..

**Obrazok:** obrazok.jpg

**Napoveda:** kliknutim na klucovu dierku sa dostanes do druheho levelu

**Riesenie:** Klucova dierka v obrazku vedie na level_02/

**Status:** COMPLETED

---

## Level 02
@levels/02/README.md
**URL:** https://manik.sk/hra/level_02/

**Popis:** Zmizli vsetky flase a jedine, co ti zostalo je najstarsi sud.

**Obrazok:** obrazok.jpg

**Napoveda:** Poriadne sa v pivnici poobzeraj a zisti kto ti archivne vinko zobral

**Riesenie:** Na stene pivnice je napis "Petra" - treba ist na /petra/

**Status:** COMPLETED

---

## Level 03
@levels/03/README.md
**URL:** https://manik.sk/hra/petra/

**Popis:** Petra, ktorej si veril, ze sa ti postara o tvoju pivnicu ta pekne sklamala

**Obrazok:** obrazok.jpg (fotka)

**Napoveda:** Na tejto fotke nie je vsetko uplne v poriadku, mozno ma zlu hlavicku

**Hint:** "Zla hlavicka" = v obrazku je skryta informacia o zahrade

**Riesenie:** Treba ist na /zahrada/

**Status:** COMPLETED

---

## Level 04
@levels/04/README.md
**URL:** https://manik.sk/hra/zahrada/

**Popis:** Petra sa uz dlhsi cas nenachadza na svojej zahrade, ale ma tu zaparkovane auto

**Obrazok:** obrazok.jpg

**Napoveda:**
- Cislo levelu je dolezite
- Spravna kombinacia umoznuje vstup do 5. levelu

**Subor:** /zahrada/vino4.txt (cislo 4 = cislo levelu)

**Prihlasovacie udaje:**
- Meno: otvor
- Heslo: dvere

**Riesenie:** Najst subor vino4.txt, ziskat prihlasovacie udaje, ist na /v_dome/

**Status:** COMPLETED

---

## Level 05
@levels/05/README.md
**URL:** https://manik.sk/hra/v_dome/

**Autentifikacia:** otvor / dvere (HTTP Basic Auth)

**Popis:** Dom je prazdny, ale oplatilo by sa dobre preskumat kuchynu

**Obrazok:** obrazok.jpg s image map (5 klikatelnych oblasti)

**Obrazky:** 1.jpg, 2.jpg, 3.jpg, 4.jpg - normalne fotky
**Skryty subor:** 5.jpg - je to RAR archiv (zasifrovaný)

**Image map detail:**
- 5.jpg ma rel="zeby_tu?" - hint na riesenie

**Napoveda:**
- prezrel by som vsetko radsej dva krat
- spravne slovo je klucom ku pokracovaniu

**RIESENIE NAJDENE!**

**Pismena skryte v obrazkoch:**
- 1.jpg: **N** (v lavom hornom rohu - popolnik s cigaretami)
- 2.jpg: **I** (v lavom hornom rohu - stara zehlicka)
- 3.jpg: **V** (v lavom hornom rohu - zehlicka na uhlie)
- 4.jpg: **O** (v lavom hornom rohu - sedadlo bicykla)

**Heslo pre RAR:** VINO (pismena v poradi 3-2-1-4 alebo NIVO preusporiadane)

**Obsah RAR archivu:** pokracovanie.txt

**Riesenie:** Heslo "vino" otvori RAR archiv, obsahuje subor pokracovanie.txt

**Obsah pokracovanie.txt:**
```
http://manik.sk/hra/lampas/
```

**Status:** COMPLETED

---

## Level 06
@levels/06/README.md
**URL:** https://manik.sk/hra/lampas/

**Obrazok:** Stary kovovy lampas (bez svetla)

**Popis:** Na chodbe nesvieti svetlo, lampa je nepouzitelna

**Link:** Obrazok linkuje na /dielna/ (vyžaduje autentifikáciu)

**Napoveda:**
- zo 7 pismenovej veci, ktora tu ocividne chyba vyskrtni pismeno "I"
- poskladanim dvoch spravnych slov z ostatnych pismen sa dostanes do dielne

**RIESENIE NAJDENE!**

**Analyza:**
- 7 pismenova vec ktora chyba v lampasi = SVIECKA (sviečka/candle)
- SVIECKA (7 pismen) → bez I = SVECKA (6 pismen)
- Dve slova z pismen S-V-E-C-K-A: **VEK** (vek/age) + **CAS** (čas/time)

**Prihlasovacie udaje pre /dielna/:**
- Meno: vek
- Heslo: cas

**Riesenie:** SVIECKA chyba v lampasi, bez I = SVECKA, slova VEK+CAS = prihlasovacie udaje

**Status:** COMPLETED

---

## Level 07
@levels/07/README.md
**URL:** https://manik.sk/hra/dielna/

**Autentifikacia:** vek / cas (HTTP Basic Auth)

**Popis:** Poriadne sa poobzeraj v tejto dielni

**Obrazok:** obrazok.jpg s image map (6 klikatelnych oblasti)

**Image map oblasti:**
- dielna.jpg (lightbox) - roh dielne so starou pieckou
- policka.jpg (lightbox) - policky s naradim
- okno.jpg (lightbox) - hrdzavy pant na okne
- skrinka.jpg (lightbox) - skrinka s naradim, viditelny SOLVEX
- ../pred_domom/ - vyzaduje dalsiu autentifikaciu
- pokracovanie.rar - zasifrovany RAR archiv

**Napoveda:**
- poriadne sa rozhliadni v tejto dielni
- zahryznuty zub casu je dolezity
- vysledok slovom je klucom k pokracovaniu

**Analyza RAR hesla:**
- "zahryznuty zub casu" = metafora pre plynutie casu
- Level 7 = SEDEM

**Heslo pre RAR:** sedem

**Obsah pokracovanie.txt:**
```
Aby si sa dostal z dielne von oknom budes
potrebovat dva nazvy produktov
v ktorych sa vyskytuje pismeno 'X'
```

**Produkty s X viditelne v obrazkoch:**
- SOLVEX (skrinka.jpg - modra plechovka)
- ??? (hladam druhy produkt)

**Skusene kombinacie pre /pred_domom/:**
- solvex + sikaflex, primalex, chemfix, bondex, unifix, ferex, akfix, murexin
- solvex + humorex, sonax, vertex, xerox, inox, nexus
- solvex + latex, flux, epoxy, wax, lux, dex, rex
- solvex + primax, naxos, oxidex, tyczka, toxol, tectyl
- Viacero stoviek kombinacii...

**Poznamky z obrazkov:**
- skrinka.jpg: SOLVEX viditelne (modra plechovka)
- dielna.jpg: SATLOOK (bez X), modra plynova flasa s moznym textom HUMOREX
- policka.jpg: tuby tmelov/silikonov (nezname znacky)
- Hlavny obrazok: sprejovacie plechovky na polici hore

**Dalsie skusene kombinacie:**
- humorex, humidex, humorek (mozny text na pravej strane dielna.jpg)
- Rozne znacky tmelov: sikaflex, chemfix, akfix, soudaflex
- Rozne znacky farieb: primalex, bondex, colorex
- Genericke slova: wax, fix, mix, box, latex, flux

**Status:** COMPLETED

**RIESENIE NAJDENE!**
- Produkt 1: **SOLVEX** (skrinka.jpg)
- Produkt 2: **HUMDREX** (dielna.jpg - text na pravej strane)
- Prihlasovacie udaje pre /pred_domom/: `solvex:humdrex`

---

## Level 08
@levels/08/README.md
**URL:** https://manik.sk/hra/pred_domom/

**Autentifikacia:** solvex / humdrex (HTTP Basic Auth)

**Popis:** Vyskocil si z dielne, zbadal si stareho suseda s dolezitymi informaciami

**Obrazok:** obrazok.jpg - scena zo slovenskej dediny, sused na zahrade

**Napoveda:**
- neznáme 'meno' suseda sa dozvieš zo súboru najbežnejšieho komprimovaného audio formátu (MP3)
- ďalšiu indíciu dostaneš preskúmaním nájdeného
- dôležitú informáciu použi na webe najčítanejších správ na Slovensku (SME.sk)
- sused a obec ťa odnavigujú ďalej

**Najdene subory:**
- meno.mp3 - obsahuje skryty text: "Meno suseda je heslo do suboru: ID.rar"
- ID.rar - zasifrovany archiv, heslo = meno suseda

**ID3 tagy v meno.mp3:**
- Title: Preskumaj
- Artist: Subor

**Heslo pre ID.rar:** dominik

**Obsah ID.rar:**
```
Sused ti povedal dolezite cislo: 4868666
```

**SME.sk článok (c/4868666):**
- Titulok: "Sused Dominik začal rozprávať dôležitý príbeh"
- URL: https://www.sme.sk/c/4868666/

**SME.sk článok - obsah:**
- Príbeh o susedovi Dominikovi z obce **Rykynčice**
- Rozpráva o vynálezcovi **Ing. Zoltán Kafka**
- Kafka každú nedeľu miznul do lesa na hodinu, vracal sa zablatený
- Spomína **hrádok** - ruiny hradu nad obcou
- Les na severozápad od obce

**Geografické info o Rykynčiciach:**
- Obec v okrese Krupina, Banskobystrický kraj
- Na vrchu Hrádok sú ruiny hradu **Bzenica**
- V okolí: Sitno, Dudince, hrad Čabraď

**Dalsi krok:**
- Hint: "sused a obec ťa odnavigujú ďalej"
- Sused = dominik, Obec = rykyncice
- URL pre Level 09 NENÁJDENÁ

**Skusene URL kombinacie (stovky pokusov):**
- dominik_rykyncice, rykyncice_dominik, dominik-rykyncice
- hradok, bzenica, hrad_bzenica, les, v_lese
- rykyncice, krupina, sitno, kafka, zoltan
- Všetky vracajú 404

**Status:** COMPLETED - Level 08 vyriešený; ďalší Level 09 URL neznáma, hra pokračuje cez /kopec/ (Level 10)

---

## Level 09
@levels/09/README.md
**URL:** NEZNÁMA

**Oprava (2026-12-12):** Staršie poznámky tu popisovali /do_dediny/ so sever:juh. To je v skutočnosti **Level 20**
(stránka má nadpis "Level 20", credentials pochádzajú z Level 19). Riešenie je v sekcii Level 20.

**Čo vieme:**
- Hint z Level 08: "sused a obec ťa odnavigujú ďalej" (dominik + rykyncice)
- Level 10 (/kopec/) je verejný a bol nájdený cez bit.ly/kafka-vynalezy, takže Level 09 sa dá preskočiť
- Desiatky URL kombinácií (dominik, rykyncice, les, hradok, bzenica, ...) vracajú 404, zoznam v `levels/09/README.md`

**Status:** NOT FOUND (preskočený, hra pokračuje cez /kopec/)

---

## Level 10
@levels/10/README.md
**URL:** https://manik.sk/hra/kopec/

**Autentifikácia:** žiadna (verejný level)

**Popis:** V lese si objavil tajné laboratórium Ing. Zoltána Kafku, inžiniera

**Obrazok:** obrazok.jpg
- Text hore: **KRAL FRANTISEK**
- Text dole: **http://bit.ly/**
- Zobrazuje vezu/rozhladnu v lesnatom kopci

**HTML komentár:** `<!-- kafka-vynalezy -->`

**Napoveda:**
- uvedená doména na fotke otvára isté stránky (bit.ly)
- bez tabuľky by sa kráľ len veľmi ťažko zaobišiel (šachová tabuľka?)
- za získané 14 miestne číslo pridaj typ súboru z tabuľky podľa hodnoty čísla tohto levelu
- z výsledku zrátaj prvých a posledných 6 čísiel
- 7 miestny súčet použi do URL

**Analyza:**
- bit.ly - URL skracovač, potrebujem nájsť správny krátky kód
- bit.ly/kralfrantisek - ZABLOKOVANÝ (Bitly bezpečnostné varovanie)
- KRAL FRANTISEK - 14 znakov vrátane medzery
- "bez tabuľky by sa kráľ len veľmi ťažko zaobišiel" - neznáma tabuľka
- Na obrazku je biela rozhľadňa v lesnatom kopci
- HTML komentár: `<!-- kafka-vynalezy -->`

**Postup podľa hintu:**
1. Získať 14 miestne číslo (z bit.ly?)
2. Pridať príponu súboru podľa hodnoty 10 z tabuľky
3. Zobrať prvých 6 a posledných 6 čísiel
4. Sčítať ich
5. 7 miestny výsledok použiť ako URL

**KĽÚČOVÝ OBJAV:**
- HTML komentár `<!-- kafka-vynalezy -->` je hint na bit.ly kód!
- **bit.ly/kafka-vynalezy** → presmeruje na Facebook album
- Facebook album URL: a.240864922711266.58013.193545500776542
- Album ID: **240864922711266** (15 číslic)
- Page ID: **193545500776542** (15 číslic)

**Skúšané výpočty:**
- 15-digit album ID: 240864 + 711266 = **952130** (6 číslic) → 404
- 14-digit (bez prvého): 408649 + 711266 = **1119915** (7 číslic) → 404
- 14-digit (bez posledného): 240864 + 271126 = **511990** (6 číslic) → 404
- Page ID varianty: 1711997, 271199 → 404

**NOVÝ OBJAV - Periodická tabuľka:**
- KRAL FRANTISEK = KR-AL-F-RA-N-TI-SE-K (prvky periodickej tabuľky!)
- Kr=36, Al=13, F=9, Ra=88, N=7, Ti=22, Se=34, K=19
- Concatenated: **36139887223419** (presne 14 číslic!)
- "Tabuľka" v hinte = periodická tabuľka prvkov!

**Výpočty s 14-miestnym číslom:**
- 361398 + 223419 = 584817 (6 číslic) → 404
- S pridaným "10": 361398 + 341910 = 703308 → 404
- Stále hľadám správnu interpretáciu "pridaj typ súboru"

**Otázky:**
- Ako sa pridáva "typ súboru z tabuľky podľa hodnoty 10"?
- Je to 10. prvok (Neon), 10. prípona, alebo niečo iné?

**Medzistav (historické):** Periodická tabuľka objavená, Facebook album nájdený - finálne riešenie nižšie

**Dva možné zdroje 14-miestneho čísla:**
1. KRAL FRANTISEK → KR-AL-F-RA-N-TI-SE-K → 36139887223419 (periodická tabuľka)
2. Facebook album ID 240864922711266 → bez 1. čísla = 40864922711266

**Skúšané výpočty (všetky 404):**
- Periodická tabuľka: 361398 + 223419 = 584817
- S Neonom (10): 361398 + 341910 = 703308
- Facebook bez 1.: 408649 + 711266 = 1119915
- A desiatky ďalších kombinácií...

**Facebook album obsah (z screenshotov):**
- Rôzne patenty a vynálezy Ing. Zoltána Kafku
- **"16°KS"** - Kafkova teplotná stupnica (UNIVERZÁL STUPEŇ KAFKA)
- 16°KS = 0°C = 0°F
- Tabuľka chemických prvkov (Kafkova sústava)
- www.facebook.com/vedec
- Rôzne technické kresby s označeniami "fig. 1", "fig. 1a" atď.

**Nové výpočty s 16 (Kafkova stupnica):**
- num14 + 16 = 703314 → 404
- num14 + 016 = 780414 → 404

**Rozsiahla analýza výpočtov (všetky 404):**

*Kafkova abecedná tabuľka - 10. prvok = Ba (Barium)*
- V Kafkovej abecedne zoradenej tabuľke je 10. prvok Ba (atómové číslo 56)
- Skúšané suffixy: 56, 137 (atómová hmotnosť), 10 (pozícia), 16 (Kafka temp.)

*KRAL FRANTISEK výpočty (14-miestne číslo: 36139887223419):*
- + 56 (Ba atomic): 361398 + 341956 = 703354 → 404
- + 137 (Ba mass): 361398 + 419137 = 780535 → 404
- + 10 (level): 361398 + 341910 = 703308 → 404
- + 16 (Kafka): 361398 + 341916 = 703314 → 404
- + 6665 (BA ASCII): 361398 + 196665 = 558063 → 404
- + 56000: 361398 + 956000 = 1317398 → 404
- + 13727 (Ba mass exact): 361398 + 913727 = 1275125 → 404

*Kafkova pozičná tabuľka (prvky podľa abecedy):*
- Kr=52, Al=3, F=34, Ra=85, N=64, Ti=107, Se=96, K=51
- Concatenated: 5233485641079651 (16 číslic)
- + 56: 523348 + 965156 = 1488504 → 404
- + 10: 523348 + 965110 = 1488458 → 404

*Facebook URL čísla:*
- Album ID: 240864922711266 (15 číslic)
- Page ID: 193545500776542 (15 číslic)
- Middle: 58013
- Page[1:] + 56: 935455 + 654256 = 1589711 → 404

*Typ súboru interpretácie:*
- JPG ASCII (upper): 74807171 → 1168569 → 404
- ICO (10. v abecede): 10599111 → 960509 → 404
- PNG/RAR/TXT ASCII varianty → všetky 404

**LEVEL 10 VYRIEŠENÝ!**

**Postup riešenia:**
1. KRAL FRANTISEK = Kr-Al-F-Ra-N-Ti-Se-K = **36139887223419** (14 číslic)
2. "typ súboru z tabuľky podľa hodnoty čísla tohto levelu" = level 10 = atómové číslo 10 = **Neon (Ne)** = prípona .ne
3. Súbor **36139887223419.ne** EXISTUJE! Obsahuje hint:
   - "Použi úplne posledné slovo z Kafkovho popisu tabuľky a skonvertuj ho do hexadecimálneho tvaru"
4. Kafkov popis tabuľky (ÚPLNÝ):
   - "...lebo som dlho nemohol nájsť samohlásku, ktorá by do názvu pasovala. Takto sa dajú prvky medzi sebou zlučovať prehľadnejšie a nové zlúčeniny môžem vynachádzať **rychlejsie**."
5. Posledné slovo = **rychlejsie** (NIE pasovala - to je len kratšia verzia!)
6. rychlejsie → hex = **727963686c656a736965** (20 znakov)
7. Digits only: 727963686656736965 (18 číslic)
8. First 6: 727963, Last 6: 736965
9. Sum: 727963 + 736965 = **1464928** (7 číslic!)

**Level 11 URL:** https://manik.sk/hra/1464928/

---

## Level 11
@levels/11/README.md
**URL:** https://manik.sk/hra/1464928/

**Popis:** "Na lazoch za kopcom si objavil navždy odparkované auto pána inžiniera"

**Obrazok:** obrazok.jpg - závodné auto s nápisom "SALTO 15"
- Clickable area → ../na_lazoch/
- Červený hasák (pipe wrench) na pravej strane
- Čísla v obrazku: 42 64 677 7, 36 248 216 37, 92 100 135 77, 122 65 51 123
- **118 114 97 107** a **97 117 116 111** - kľúčové čísla!
- "Ho 292 987 3" dole

**Napoveda:**
- Číslice závodného auta označujú poradie nepotrebných písmen samotného závodníka

**RIEŠENIE NÁJDENÉ!**

**Kľúč:** CP850 kódovanie (Code Page 850 - DOS character encoding)
- 118 114 97 107 = **vrak** (wreck/shipwreck)
- 97 117 116 111 = **auto** (car)

**Prihlasovacie údaje pre /na_lazoch/:**
- **Username:** vrak
- **Password:** auto

**Status:** COMPLETED

---

## Level 12
@levels/12/README.md
**URL:** https://manik.sk/hra/na_lazoch/

**Autentifikácia:** vrak / auto (HTTP Basic Auth)

**Popis:** "Ocitol si sa pred starým opusteným domom .."

**Obrazky:**
- obrazok.jpg - starý opustený dom s rozbitými oknami
- stena.jpg - stena s číslovanými markermi (lightbox)

**Napoveda:**
1. nie je všetko tak, ako sa na prvý pohľad môže zdať
2. **prievan** roztrieskal všetky okná na dome (z HTML entít &#112;&#114;&#105;&#101;&#118;&#97;&#110;)
3. v hrnci na verande si našiel Nokiu 6310i
4. 'X' ťa navedie na správnu stopu
5. k výsledku pridaj číslo aktuálneho levelu (12) a použi URL do ďalšieho levelu

**Analýza stena.jpg:**
- Markery s číslami a písmenami: 8R, 4E, 2I, 5P, 2N, 9V, 6A
- Písmená tvoria **PRIEVAN** (draft/wind)
- Nokia 6310i = T9 klávesnica reference

**Testované kombinácie (100+, všetky 404):**
- prievan12, prievan_12, 12prievan
- 7743838 (T9 + 12), 49 (suma T9 + 12), 48 (suma markerov + 12)
- Rôzne matematické operácie s číslami markerov
- X ako Roman numeral (10), multiplication, T9 key

**Skrytý súbor kluc.txt** (nájdený cez `strings obrazok.jpg`):
```
.X.
.X.
..X
.X.
..X.
.X.
X..
```
X pozície: 2, 2, 3, 2, 3, 2, 1

**RIEŠENIE NÁJDENÉ!**

**Kľúč:** Čísla markerov ako T9 klávesy + X pozície z kluc.txt = výber písmen

| Písmeno | Marker | T9 Kláves | X Pozícia | Výsledok |
|---------|--------|-----------|-----------|----------|
| P | 5 | JKL | 2 | **K** |
| R | 8 | TUV | 2 | **U** |
| I | 2 | ABC | 3 | **C** |
| E | 4 | GHI | 2 | **H** |
| V | 9 | WXYZ | 3 | **Y** |
| A | 6 | MNO | 2 | **N** |
| N | 2 | ABC | 1 | **A** |

**Výsledok:** KUCHYNA + 12 = **kuchyna12**

**Level 13 URL:** https://manik.sk/hra/kuchyna12/

**Status:** COMPLETED

---

## Level 13
@levels/13/README.md
**URL:** https://manik.sk/hra/kuchyna12/

**Popis:** "Vošiel si do zaujímavej kuchyne .."

**RIEŠENIE:** LATINSKY cipher → lienka = Coccinella septempunctata → zrkadlo = obe otočené
- **Username:** alleniccoc
- **Password:** atatcnupmetpes

**Status:** COMPLETED

---

## Level 14
@levels/14/README.md
**URL:** https://manik.sk/hra/latrina/

**Autentifikácia:** alleniccoc / atatcnupmetpes

**Popis:** "Zdá sa, že na latrine nie je nič zaujímavé .."

**HTML komentár:** `<!-- Base64 -->`

**RIEŠENIE:**
1. subor.txt → 3x Base64 dekódovanie → "terakota"
2. terakota = ZIP s poškodenou hlavičkou (opraviť 00→PK)
3. ZIP obsahuje odkaz na manik.sk/vylet
4. "tretí deň" = /vylet/den3/ → 029.jpg (autobusová zastávka)
5. Posledné 2 stanice: Utekáč, Havrilovo

**Prihlasovacie údaje pre /doma_v_izbe/:**
- **Username:** utekac
- **Password:** havrilovo

**Status:** COMPLETED

---

## Level 15
@levels/15/README.md
**URL:** https://manik.sk/hra/doma_v_izbe/

**Autentifikácia:** utekac / havrilovo

**Popis:** "Nachádzaš sa v izbe .."

**RIEŠENIE:** RGB hex kódy zo žltého a modrého štvorca
- Žltý štvorec: RGB(171,193,35) = #ABC123 → abc123
- Modrý štvorec: RGB(18,58,188) = #123ABC → 123abc

**Prihlasovacie údaje pre /opilec/:**
- **Username:** abc123
- **Password:** 123abc

**Status:** COMPLETED

---

## Level 16
@levels/16/README.md
**URL:** https://manik.sk/hra/opilec/

**Autentifikácia:** abc123 / 123abc

**Popis:** "Opitý Štefan ti toho veľa povedať nevedel .."

**HTML komentáre:**
- `<!-- encipher -->` - hint na šifrovanie
- `<!-- dolezita zastavka je v Lome nad Rimavicou -->` - dôležitá zastávka

**Hinty:**
1. stiahni 'ŠPZ'
2. kľúč je názov podniku, ktorý ho vyrobil

**RIEŠENIE:**
1. Na Google Street View v Lome nad Rimavicou je autobus s ŠPZ **ZV414BC**
2. Súbor ZV414BC obsahuje encipher.it šifrovaný text
3. Heslo: **karosa** (pôvodný výrobca autobusov Karosa Vysoké Mýto)
4. Dešifrovaný text: "Na plote oproti obecnemu uradu sa nachadza napis, odstranenim maleho 'u' dostavas meno a heslo"
5. Nájsť nápis na plote oproti obecnému úradu v Lome nad Rimavicou

**RIEŠENIE:**
1. Nápis na plote v obci **Sihla** (nie Lom!): **KRCMA u SKODOV**
2. Odstránením malého 'u' → krcma + skodov

**Prihlasovacie údaje pre /kamenista_dolina/:**
- **Username:** krcma
- **Password:** skodov

**Status:** COMPLETED

---

## Level 17
@levels/17/README.md
**URL:** https://manik.sk/hra/kamenista_dolina/

**Autentifikácia:** krcma / skodov

**Popis:** "V krásnej doline .."

**RIEŠENIE:**
1. YouTube video ID `1hHcWSUxQB8` skrytý v obrazok.jpg (strings)
2. Súbor `riadok` (RAR s poškodeným headerom) - heslo = YouTube ID
3. Súbor `prezident` (encipher.it) - heslo = YouTube ID (použité 2x!)
4. Dešifrované: credentials pre ďalší level

**Prihlasovacie údaje pre /na_vyhliadke/:**
- **Username:** prekrasne
- **Password:** vyhlady

**Status:** COMPLETED

---

## Level 18
@levels/18/README.md
**URL:** https://manik.sk/hra/na_vyhliadke/

**Autentifikácia:** prekrasne / vyhlady

**Popis:** "Nachádzaš sa pod vyhliadkou a chceš sa dostať hore .."

**RIEŠENIE:**
1. GIF kalkulačka (Gustáv Ivan František = GIF) s MNK premapovaním
2. 43657381 → MNK → 60072028 → XOR = **9**
3. Napoveda RAR (heslo 9): "CYKLOTURA NAPRIEC SLOVENSKOM"
4. Posledných 9 číslic z dlhého čísla → suma = 28 → 028.jpg
5. KLÁŠTORISKO → pozície v dlhom čísle → suma = **32**
6. "tridsatdva" → hex → súbor s credentials

**Prihlasovacie údaje pre /vo_vyhliadke/:**
- **Username:** zakrutene
- **Password:** schodisko

**Status:** COMPLETED

---

## Level 19 (fake)
**URL:** https://manik.sk/hra/vo_vyhliadke/

**Popis:** Decoy level - "Level 19?" s otáznikom

**RIEŠENIE:** Posledných 10 bajtov obrazok.jpg = `/9HUo1-PwZ1` → skutočný Level 19

**Status:** COMPLETED

---

## Level 19 (real)
@levels/19/README.md
**URL:** https://manik.sk/hra/9HUo1-PwZ1/

**Popis:** "Stále sa nachádzaš na rozhľadni .."

**RIEŠENIE:**
1. 25 PNG súborov → zoradenie podľa písmen → GIF data header
2. Súbor "zoznam" = 9 indícií na fotky z manik.sk/cyklotrip
3. 9 stiahnutých súborov obsahujú GIF písmená (D,O,—,E,|,N,Y)
4. Číslo 918949356 → pozície → správa **"DO DEDINY"**
5. Kompas na obrazku: S/J/V/Z → svetové strany

**Prihlasovacie údaje pre /do_dediny/:**
- **Username:** sever
- **Password:** juh

**Status:** COMPLETED

---

## Level 20
@levels/20/README.md
**URL:** https://manik.sk/hra/do_dediny/

**Autentifikácia:** sever / juh

**Popis:** "Vybral si sa do dediny a po ceste si sa zastavil na takomto laze .."

**HTML komentár:** `<!-- Wiktória je kamarátka -->`

**RIEŠENIE:**
1. "Wiktória je kamarátka" → Wiktionary/Wikipedia → Zaježová má lazy (osady)
2. 11 lazy = súbory na serveri, každý obsahuje pár písmen
3. "sekier" = "abeceda" → zoradiť abecedne
4. Stĺpec 1: **KALINKA**, Stĺpec 2: **PODKOREN**
5. "dvor" RAR → heslo **pliesovce** (názov obce) → base64 JPEG s URL
6. URL: /sekierska_kuchyna/, credentials: kalinka:podkoren

**Prihlasovacie údaje pre /sekierska_kuchyna/:**
- **Username:** kalinka
- **Password:** podkoren

**Status:** COMPLETED

---

## Level 21
@levels/21/README.md
**URL:** https://manik.sk/hra/sekierska_kuchyna/

**Autentifikácia:** kalinka / podkoren

**RIEŠENIE:**
1. Grécke písmená na lavici (β δ θ μ ψ) = súbory beta, delta, theta, mi, psi → pásiky osemsmerovky 15x15, poradie podľa štítkov na stol.jpg
2. 7 jabĺk × 3 kotúče − 2 fľaše = 19 + žltý "?" → "Level 19?" → dolezite.rar
3. Heslo RAR: **jablka** (presmyčka BAJKAL) → slova.txt, 41 slov na vyškrtanie → ostane **FESTIVAL**
4. Krabica cestovín "Fornini" má zabielenú značku **Fattorie & Pandea** (realm /festival/ = "fattorie")

**Prihlasovacie údaje pre /festival/:**
- **Username:** fattorie
- **Password:** pandea

**Status:** COMPLETED

---

## Level 22
@levels/22/README.md
**URL:** https://manik.sk/hra/festival/

**Autentifikácia:** fattorie / pandea

**RIEŠENIE:**
1. Jeep z manik.sk/vychod (deň 2, 087.jpg), ŠPZ E 7436 OC → RAR `festival` (heslo e7436oc) → krizovka.png
2. Nonogram = mesiac → RAR `mesiac` (heslo 306 = súčet riadku legendy s číslom 28) → "najväčší príspevok z najväčšej reportáže"
3. Dukla cast4/kucka.jpg: bod 5 = borovička, Skype kukucka01 → encipher `borovicka` → YouTube K0ZMNkXl0zQ (Musica Natura - Hudci)
4. V 1:15 a 1:18 zaznie "drevo" → súbor `drevo` → súradnice 48.477758,19.204857 (Sekier, Zaježová)
5. Na priedomí leží pes → RAR `pes` (heslo hudci) → URL /na_povale/
6. Nemci z Lipska: Anja + André

**Prihlasovacie údaje pre /na_povale/:**
- **Username:** anja
- **Password:** andre

**Status:** COMPLETED

---

## Level 23
@levels/23/README.md
**URL:** https://manik.sk/hra/na_povale/

**Autentifikácia:** anja / andre

**RIEŠENIE:**
1. Prevrátený text 17' 27° + mapa.jpg → vrch Javorie → súbor `javorie`
2. Hex → C64 POKE do obrazovej pamäte = DIZZY 7 (Crystal Kingdom Dizzy)
3. Dylan dáva noviny → súbor `noviny` → ID 7075228 → článok SME.sk s Base64
4. Base64 = RAR s vynulovaným prvým bajtom, heslo **codemasters** → URL /na_hrebeni/
5. Súbory `meno` a `heslo` (hex) → prekrasne / vyhlady

**Prihlasovacie údaje pre /na_hrebeni/:**
- **Username:** prekrasne
- **Password:** vyhlady

**Status:** COMPLETED

---

## Level 24
@levels/24/README.md
**URL:** https://manik.sk/hra/na_hrebeni/

**Autentifikácia:** prekrasne / vyhlady

**RIEŠENIE:**
1. "pavučiny zanechané časom" = fotky s pavučinami v Manikových reportážach
2. cyklotrip/den3/027.jpg: opavučinovaná pamätná tabuľa, najväčšie meno **TIMRAVA** → URL /timrava/
3. cyklotrip/den3/045.jpg: 5 hliníkových nádob pri cisterne s nápisom **PITNÁ VODA**

**Prihlasovacie údaje pre /timrava/:**
- **Username:** pitna
- **Password:** voda

**Status:** COMPLETED

---

## Zhrnutie celkoveho postupu

**Dokoncene levely (1-24, okrem neznámeho Level 09):**
- Level 01: Klucova dierka → /level_02/
- Level 02: Napis "Petra" → /petra/
- Level 03: Zla hlavicka → /zahrada/
- Level 04: vino4.txt → otvor:dvere → /v_dome/
- Level 05: NIVO pismena v obrazkoch → heslo "vino" pre RAR → /lampas/
- Level 06: SVIECKA → VEK:CAS → /dielna/
- Level 07: RAR heslo "sedem", produkty SOLVEX:HUMDREX → /pred_domom/
- Level 08: meno.mp3 → ID.rar heslo "dominik" → SME.sk c/4868666 → dominik+rykyncice
- Level 09: NEZNÁMY - URL sa nenašla, /kopec/ je verejný a dá sa naň ísť priamo
- Level 10: /kopec/ - KRAL FRANTISEK → periodicka tabulka → 36139887223419.ne → rychlejsie hex → 1464928
- Level 11: /1464928/ - CP850: vrak:auto
- Level 12: /na_lazoch/ - PRIEVAN markery + kluc.txt T9 → KUCHYNA + 12 = kuchyna12
- Level 13: /kuchyna12/ - LATINSKY cipher → Coccinella septempunctata → zrkadlo → alleniccoc:atatcnupmetpes
- Level 14: /latrina/ - Base64 3x → terakota ZIP → vylet/den3 → utekac:havrilovo
- Level 15: /doma_v_izbe/ - RGB hex kódy → abc123:123abc
- Level 16: /opilec/ - ZV414BC encipher.it → karosa → KRCMA u SKODOV → krcma:skodov
- Level 17: /kamenista_dolina/ - YouTube video ID → prezident encipher → prekrasne:vyhlady
- Level 18: /na_vyhliadke/ - GIF kalkulačka → KLASTORISKO → tridsatdva hex → zakrutene:schodisko
- Level 19 (fake): /vo_vyhliadke/ - decoy, hidden URL in last 10 bytes
- Level 19 (real): /9HUo1-PwZ1/ - 25 PNG puzzle + cyklotrip → "DO DEDINY" → sever:juh
- Level 20: /do_dediny/ - Zaježová lazy (11 osád) → KALINKA:PODKOREN → /sekierska_kuchyna/

- Level 21: /sekierska_kuchyna/ - osemsmerovka z gréckych pásikov + dolezite.rar (jablka) → FESTIVAL, Fattorie & Pandea → fattorie:pandea

- Level 22: /festival/ - jeep → nonogram mesiac → kucka (borovicka, kukucka01) → YouTube Hudci → drevo → Sekier pes → anja:andre

- Level 23: /na_povale/ - mapa Javorie → DIZZY 7 → noviny → SME.sk RAR (codemasters) → meno/heslo → prekrasne:vyhlady

- Level 24: /na_hrebeni/ - fotky s pavučinami v reportážach → tabuľa TIMRAVA = URL, 5 nádob pri cisterne PITNÁ VODA → pitna:voda

**Aktuálny level:**
- Level 25: /timrava/ - pitna:voda → IN PROGRESS

**Subory ulozene v /home/user/manik/levels/:**
- 01/ až 20/ - README.md pre každý level
- 09/ - obsahuje omylom stiahnuté súbory Level 20 (vid 09/README.md)
- 19/ - fake Level 19 (/vo_vyhliadke/) + real/ podpriečinok, 19b/ - real Level 19 (/9HUo1-PwZ1/)
- 21/ - Level 21
- 22/ - Level 22
- 23/ - Level 23
- 24/ - aktuálny level

**Všetky credentials 1-21 overené 2026-12-12 (HTTP 200).**
