# Level 22 (Festival)

**URL:** https://manik.sk/hra/festival/

## Prihlasovacie údaje
- **Username:** fattorie
- **Password:** pandea

**Odkiaľ:** Level 21 - krabica Fornini od výrobcu "Fattorie & Pandea" (stol.jpg)

## Popis
"Na festivale je veľa ľudí, bude ti trvať dlhšie, než sa odtiaľto dostaneš ďalej .."

## HTML komentár
`<!-- Budes potrebovat Reportaze, Encipher, YouTube, Google Mapy, 'maly domcek' a bystru hlavu ;)  -->`

## Hinty
1. ukrajinský jeep na východe u Manika
2. z čísel zisti názov súboru, ktorý odomkneš súčtom čísiel riadku obsahujúci číslo 28
3. nájdi piaty bod a odomkni ho loginom do Skype
4. nájdi súbor pomocou 1:15 a 1:18
5. nájdi toho, čo leží na priedomí a pomôž si názvom pesničky
6. číslo levelu je nápoveda
7. Nemci z Lipska, najprv ona, potom on

## Obrazok
- obrazok.jpg - tancujúci ľudia na festivale, v obrázku tabuľka:
```
ABCDEFGHIJKLMNOPQRSTUVWXYZ
79092100590899099934069909
```

## Postup (zatiaľ)

### Krok 1: Jeep (hint 1)
- reportáž manik.sk/vychod/ (Východné Slovensko a Ukrajina), 2. deň, fotka **087.jpg** "vojenský džípik"
- ŠPZ: **E 7436 OC**
- tabuľka v obrazok.jpg: číslice 1-8 patria písmenám F,E,S,T,I,V,A,L → súbor `/festival/festival` (RAR, šifrované hlavičky)
- heslo RAR: **e7436oc** → `krizovka.png`

### Krok 2: Maľovaná krížovka (hint 2)
- krizovka.png = nonogram 46x50, riešenie (jednoznačné) je **mesiac** s tvárou (krizovka_riesenie.png)
- súbor `/festival/mesiac` (RAR)
- heslo = súčet spodného riadku legendy stĺpcov (riadok obsahujúci 28) = **306**
- obsah: "Aby si mohol pokracovat, potrebujes najst 'najväčší príspevok' z najvacsej reportaze"

### Krok 3: Najväčší príspevok
- najväčšia reportáž = manik.sk/dukla/ (Cesta hrdinov SNP, 6 častí, 32 dní)
- príspevky = zápisy ľudí do Manikovho zápisníka (misinka, durkova, minna, palo, iva, anka, jason, anja, dominika, rado, ...)
- najväčší (dvojstrana 880x600) = **cast5/rado.jpg** (Rado, Peťo, Ema a Dáša, 24.07.09)
- zoznam v zápise: kopec km, stopovanie, kopec komárov, málo červených značiek, **pekné počasie** (5. bod), trošku bus, ...

### Hint 7 (pripravené)
- "Nemci z Lipska, najprv ona, potom on" = zápis cast5/anja.jpg: **ANJA + ANDRÉ** (from Germany, near Leipzig)

### Otvorené
- hint 3: "piaty bod" + login do Skype - zatiaľ nenájdené (súbory pekne_pocasie, domcek a pod. neexistujú)
- hint 4: 1:15 a 1:18 (YouTube?), hint 5: kto leží na priedomí + názov pesničky

## Súbory
- page.html, obrazok.jpg
- festival.rar (heslo e7436oc), krizovka.png, krizovka_riesenie.png
- mesiac.rar (heslo 306), mesiac.txt
- jeep_vychod_den2_087.jpg, dukla_cast5_rado.jpg, dukla_cast5_anja.jpg

## Status
**IN PROGRESS**
