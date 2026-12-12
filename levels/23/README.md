# Level 23 (Na povale)

**URL:** https://manik.sk/hra/na_povale/

## Prihlasovacie údaje
- **Username:** anja
- **Password:** andre

**Odkiaľ:** Level 22 - Nemci z Lipska v zápisníku (Dukla, cast5/anja.jpg)

## Popis
"Na povale si našiel starý počítač .."

## HTML komentár
`<!-- Bud extra obozretny a vyuzi predchadzajuce schopnosti -->`

## Hinty
1. nájdi obrázok mapy a získaj súbor zo súradníc
2. programovanie a hranie ti vždy išlo celkom dobre
3. Dylan ti schováva dôležitú vec
4. z výsledku získaj binárny súbor a oprav ho podľa potreby
5. 11 miestne heslo ti poradia Oliver Twins

## Doterajšie zistenia (2026-12-12)

### obrazok.jpg
- starý dom s rebríkom na povalu; bez skrytých dát (strings, koniec súboru, EXIF nič)
- vľavo hore je text prevrátený zvislo (hore nohami); po prevrátení: **17' 27°**

### mapa.jpg (hint 1)
- `/na_povale/mapa.jpg` existuje (19 980 528 B, 5998x6040, nie je v repozitári kvôli veľkosti)
- turistická mapa Javorie - Ostrôžky 1:50 000, sieť po 1': dĺžka 19°03' až 19°33', šírka 48°15,5' až 48°36'
- kalibrácia: 19°17' = x 2850, 19°27' = x 4783, 48°27' = y 2685, 48°17' = y 5570 (cca 193 px/min vodorovne, 290 px/min zvislo)
- v súbore nie sú žiadne pripojené dáta ani komentáre

### Kandidáti na miesto zo súradníc
| dĺžka | šírka | čo je pri priesečníku |
|-------|-------|------------------------|
| 19°17' | 48°27' | svah pod Javorím: nápis "Korenský vrch", vrstevnica "840" hore nohami, blízko Blýskavica, Panský vŕšok |
| 19°27' | 48°17' | "Chrastiečky", Strieborná 296,0, Horná Strehová |
| 19°17' | 48°17' | Kaní vrch 483,9, Cífra |
| 19°27' | 48°27' | Dlhá úboč, Laz, Vrchovina 784,9 |

### Skúšané názvy súborov v /na_povale/ (všetky 404)
mapa, korensky_vrch, korensky-vrch, korenskyvrch, korensky, 840, 048, chrastiecky, blyskavica, sajov_laz, sajov-laz, suradnice, dylan

### Krok 1 VYRIEŠENÝ: súbor `javorie`
- priesečník 19°17' / 48°27' leží na svahu vrchu **Javorie** (1044 m), po ktorom je pomenovaná aj celá mapa
- `/na_povale/javorie` (138 B) = hex text → `POKE1024,4:POKE1025,9:POKE1026,26:POKE1027,26:POKE1028,25:POKE1030,55`
- Commodore 64 BASIC, 1024 = začiatok obrazovej pamäte, screen kódy 4,9,26,26,25 = D,I,Z,Z,Y a 55 = 7 → na obrazovke **DIZZY 7**
- Dizzy 7 = Crystal Kingdom Dizzy (hint 2: programovanie a hranie)

### Krok 2 (hint 3): Dylan → noviny
- v Crystal Kingdom Dizzy dá Dylan Dizzymu **noviny** (NEWSPAPER)
- `/na_povale/newspaper` → "Nasiel si spravne, ale hladaj po slovensky ;-)"
- `/na_povale/noviny` → **`ID: /7075228/`**
- rovnaký vzor ako Level 08: ID článku na SME.sk → https://www.sme.sk/c/7075228/ (sandbox sa na sme.sk nedostane, treba otvoriť v prehliadači)

### Otvorené otázky
- prečo je pri 27 znak stupňa (°) a nie minúty: možno nejde o dvojicu minút zo siete mapy
- názov súboru môže mať príponu alebo byť zložený priamo zo súradníc
- hinty 2-5 ukazujú na ZX Spectrum a hry Dizzy (Oliver Twins, postava Dylan; 11 znakov = možno "codemasters")

## Status
**IN PROGRESS**
