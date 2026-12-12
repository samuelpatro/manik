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

## RIEŠENIE ✓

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

### Krok 3: Najväčší príspevok (hint 3)
- najväčšia reportáž = manik.sk/dukla/ (Cesta hrdinov SNP 2009, 6 častí, 32 dní)
- v 4. časti je panoráma **cast4/kucka.jpg** s popisom "Najväčší príspevok v zápisníku od milej Kučky"
  (pozor: cast5/rado.jpg je tiež dvojstrana, ale nie je to ono)
- v zápise je číslovaný zoznam: 1. teplá sprcha, 2. teplá polievka, 3. bylinkový čajík, 4. suché ponožky, **5. BOROVIČKA**
- a kontakt: **Skype: kukucka01**
- súbor `/festival/borovicka` = encipher.it text, heslo **kukucka01** → `K0ZMNkXl0zQ`

### Krok 4: YouTube (hint 4)
- K0ZMNkXl0zQ = YouTube video **"Musica Natura - Hudci"** (kanál Mnk, 8:52, nahrané 25.3.2013)
- v čase 1:15 a 1:18 zaznie slovo **drevo** (overil Samuel; zo sandboxu sa video nedá stiahnuť)
- súbor `/festival/drevo` (obyčajný text): **48.477758,19.204857**

### Krok 5: Google Mapy (hint 5)
- súradnice = laz Sekier v Zaježovej; na Google Mapách je tam fotosféra "Sekier Zaježová" (sekier_streetview.jpg)
- 'maly domcek' = domček na fotke; na priedomí leží **pes**
- súbor `/festival/pes` (RAR), heslo = názov pesničky **hudci**
- obsah: "URL do dalsieho levelu je nasledovne http://manik.sk/hra/na_povale/ - Opat budes potrebovat najvacsiu reportaz"

### Krok 6: Meno a heslo (hint 6, 7)
- najväčšia reportáž (Dukla), zápis cast5/anja.jpg: "originally we're from Germany, near Leipzig ... ANJA + ANDRÉ"
- "najprv ona, potom on" → **anja:andre** (realm /na_povale/ = "anja")
- "číslo levelu je nápoveda": Anja a André sú v texte reportáže pri dni 22

**Prihlasovacie údaje pre /na_povale/:**
- **Username:** anja
- **Password:** andre

(Overené 2026-12-12: HTTP 200, stránka "Level 23")

## Súbory
- page.html, obrazok.jpg
- festival.rar (heslo e7436oc), krizovka.png, krizovka_riesenie.png
- mesiac.rar (heslo 306), mesiac.txt
- jeep_vychod_den2_087.jpg, dukla_cast4_kucka.jpg, dukla_cast5_anja.jpg, dukla_cast5_rado.jpg (slepá ulička)
- drevo.txt (súradnice), pes.rar (heslo hudci), pes.txt, sekier_streetview.jpg
- borovicka.enc (heslo kukucka01), decrypt_encipher.py - funkčný dešifrovač encipher.it (`python3 decrypt_encipher.py subor heslo`)

## Ďalší level
- **URL:** https://manik.sk/hra/na_povale/
- **Auth:** anja:andre
- **Level:** 23

## Status
**VYRIEŠENÉ ✓**
