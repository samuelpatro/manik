# Level 20 (Do dediny)

**URL:** https://manik.sk/hra/do_dediny/

## Prihlasovacie údaje
- **Username:** sever
- **Password:** juh

**Odkiaľ:** Level 19 (real) - kompasové smery z rozhľadne

## Popis
"Vybral si sa do dediny a po ceste si sa zastavil na takomto laze .."

## HTML komentár
`<!-- Wiktória je kamarátka -->` - hint: Wiktionary = slovník je priateľ

## Hinty
1. nájdi prvý dôležitý súbor a oprav prvých 8 hexadecimálnych bajtov
2. získaj všetky lazy
3. nájdi druhý dôležitý súbor a pomôž si názvom obce
4. nahraď otáznik
5. výsledok z dvoch lazov ťa pustí do ďalšieho levelu

## Obrazky
- **obrazok.jpg** - vidiecka scena s plotom, cestou a budovami
  - Číslo na budove: **383935303445343437**
  - Hex decode: 38 39 35 30 34 45 34 34 37 → ASCII "89504E447"
  - Takmer PNG header (89 50 4E 47) s extra "4"
- **dom.jpg** - starý dom/stodola s červenou strechou a kamenným oblúkom dvere
  - Lightbox cez image map (coords: 367, 327, 400, 367)

## Nájdené súbory
- **dvor** - RAR archív (28,878 bytes)
  - Šifrovaný, obsahuje súbor "dvor"
  - Heslo "rykyncice" → extrakcia 94% → checksum error
  - Extrahovaný súbor (corrupt): 49,565 bytes, začína 09 09 00 00...
  - Pravdepodobne DRUHÝ dôležitý súbor (hint 3: pomôž si názvom obce)

## Analýza

### Číslo 383935303445343437
- Hex pairs: 38 39 35 30 34 45 34 34 37 (9 bytes)
- ASCII: "89504E447" = corrupted PNG header (89504E47 + extra "4")
- Hint 1: "oprav prvých 8 hex bajtov" = fix PNG header?
- Správny PNG header: 89 50 4E 47 0D 0A 1A 0A (8 bytes)

### Wiktória je kamarátka
- Wiktória = Wiktionary (slovník)
- Slovník je kamarátka = dictionary is your friend
- Pravdepodobne: pozri "laz" vo Wiktionary pre správne skloňovanie

### Dve lazy → credentials
- Hint 5: "výsledok z dvoch lazov ťa pustí do ďalšieho levelu"
- Dva laz-y = username a password pre ďalší level
- Cieľ je pravdepodobne /na_lazoch/ alebo iná URL

## Čo ešte treba
1. **Nájsť prvý dôležitý súbor** - s corrupted PNG header
2. **Opraviť jeho header** na platný PNG → zobrazí "lazy" (lúky)
3. **Opraviť dvor RAR** - buď nájsť správne heslo alebo fixnúť corrupted bytes
4. **Nahradiť otáznik** - zatiaľ neznáme kde je otáznik
5. **Spojiť dva laz-y** do username:password

## Testované súbory (404)
- laz, lazy, lazov, laze, lazoch, lazom, lazmi, lazisko
- prvy, druhy, subor, subor1, subor2, prvylaz, druhylaz
- stodola, humno, plot, ohrada, luka, pole, kopanina, kopanica
- rykyncice, bzenica, hradok, krupina
- 383935303445343437, 89504E447, 89504E47
- Stovky ďalších kombinácií

## Status
**IN PROGRESS** - súbor `dvor` nájdený, hľadáme prvý dôležitý súbor
