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

## RIEŠENIE ✓

### Krok 1: Mapa a súradnice (hint 1)
- obrazok.jpg: vľavo hore je text prevrátený zvislo; po prevrátení **17' 27°**
- `/na_povale/mapa.jpg` (19 980 528 B, 5998x6040, nie je v repozitári kvôli veľkosti) = turistická mapa Javorie - Ostrôžky 1:50 000
- priesečník 19°17' / 48°27' leží na svahu vrchu **Javorie** (1044 m) → súbor `/na_povale/javorie`
- (názvy pri priesečníku ako korensky_vrch, 840, blyskavica, chrastiecky boli 404; správne je meno vrchu)

### Krok 2: Programovanie a hranie (hint 2)
- `javorie` = hex text → `POKE1024,4:POKE1025,9:POKE1026,26:POKE1027,26:POKE1028,25:POKE1030,55`
- Commodore 64 BASIC, 1024 = začiatok obrazovej pamäte; screen kódy 4,9,26,26,25 = DIZZY, 55 = 7 → **DIZZY 7**
- Dizzy 7 = Crystal Kingdom Dizzy

### Krok 3: Dylan (hint 3)
- v Crystal Kingdom Dizzy dá Dylan Dizzymu **noviny**
- `/na_povale/newspaper` → "Nasiel si spravne, ale hladaj po slovensky ;-)"
- `/na_povale/noviny` → `ID: /7075228/` → článok SME.sk https://www.sme.sk/c/7075228/ "Dylan ti podal pokrčené noviny" (autor MNK, 10.12.2012)
- sandbox sa na sme.sk nedostane, text článku poslal Samuel

### Krok 4: Binárny súbor (hint 4)
- článok obsahuje Base64 blok (3206 B po dekódovaní), začína `00 61 72 21` = RAR s vynulovaným prvým bajtom
- oprava: prvý bajt 0x00 → 0x52 ("Rar!")

### Krok 5: Heslo (hint 5)
- 11 miestne heslo od Oliver Twins = vydavateľ ich hier **codemasters**
- obsah: súbor `url` (PNG 400x180): "http://manik.sk/hra/na_hrebeni - Podarilo sa ti dekodovat URL do dalsieho levelu avsak ti stale chyba meno a heslo"

### Krok 6: Meno a heslo
- slová zo správy sú názvy súborov: `/na_povale/meno` = hex `7072656b7261736e65` = **prekrasne**, `/na_povale/heslo` = hex `7679686c616479` = **vyhlady**
- rovnaké údaje ako pre Level 18 (HTML komentár: "vyuzi predchadzajuce schopnosti")

**Prihlasovacie údaje pre /na_hrebeni/:**
- **Username:** prekrasne
- **Password:** vyhlady

(Overené 2026-12-12: HTTP 200, stránka "Level 24")

## Súbory
- page.html, obrazok.jpg
- javorie, newspaper, noviny, meno, heslo - súbory zo servera
- noviny_sme.bin (Base64 z článku dekódovaný), noviny_fixed.rar (opravená hlavička, heslo codemasters), url.png (obsah archívu)

## Ďalší level
- **URL:** https://manik.sk/hra/na_hrebeni/
- **Auth:** prekrasne:vyhlady
- **Level:** 24

## Status
**VYRIEŠENÉ ✓**
