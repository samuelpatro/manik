# Level 18 (Na vyhliadke)

**URL:** https://manik.sk/hra/na_vyhliadke/

## Prihlasovacie údaje
- **Username:** prekrasne
- **Password:** vyhlady

**Odkiaľ:** Level 17 - súbor /prezident dešifrovaný s YouTube video ID

## Popis
"Nachádzaš sa pod vyhliadkou a chceš sa dostať hore, ale potrebuješ sa popasovať s číslami .."

## Hinty
1. traja páni ti pomôžu nájsť kalkulačku
2. nie je všetko také, ako sa na prvý pohľad zdá
3. kalkulačka má rada 8 miestne čísla
4. výsledok z kalkulačky určuje deň a počet posledných číslic z dlhého čísla, ktoré treba zrátať
5. vyhľadaj potrebnú nápovedu a odomkni ju výsledkom z kalkulačky
6. použi výsledok zrátaných číslic
7. súčet správnych číslic slovom preveď do hexadecimálneho tvaru
8. nájdi súbor, ktorý ťa pomaličky pustí ďalej

## RIEŠENIE ✓

### Krok 1: Nájsť kalkulačku (GIF)
- **Traja páni:** Gustáv Ivan František = **GIF**
- Súbor **kalkulacka.gif** nájdený na serveri
- GIF má 2 frame-y s 10-sekundovým oneskorením

### Krok 2: MNK kalkulačka (skrytý frame)
- Frame 0: Štandardná Windows Calculator
- Frame 1: "Kalkulačka by MNK" s prečíslovanými tlačidlami
- Mapovanie: 7→2, 8→2, 9→4, 4→6, 5→7, 6→0, 1→8, 2→2, 3→0, 0→0
- 43657381 → MNK → 60072028
- XOR všetkých číslic 60072028: 6⊕0⊕0⊕7⊕2⊕0⊕2⊕8 = **9**

### Krok 3: Nápoveda
- Výsledok z kalkulačky = **9**
- Súbor **napoveda** (RAR archív), heslo = **9**
- Obsah: "CYKLOTURA NAPRIEC SLOVENSKOM"
- Deň = 9, Počet = 9 (posledných 9 číslic)

### Krok 4: Suma posledných 9 číslic
- Dlhé číslo: 545746432486465452312314784565371453014 (39 číslic)
- Posledných 9: 3,7,1,4,5,3,0,1,4
- **Suma = 28**

### Krok 5: Použi výsledok (028.jpg)
- CYKLOTURA NAPRIEC SLOVENSKOM → /slovensko/den09/
- Obrázok **028.jpg** na deň 9 cykloturistiky
- Zobrazuje: **KLÁŠTORISKO ARCHEOLOGICKÝ PARK**

### Krok 6: Správne číslice
- KLASTORISKO (bez diakritiky) → unikátne písmená: K,L,A,S,T,O,R,I
- Pozície písmen v abecede: K=11, L=12, A=1, S=19, T=20, O=15, R=18, I=9
- Číslice na týchto pozíciách v dlhom čísle:
  - Pos 1=5, Pos 9=2, Pos 11=8, Pos 12=6, Pos 15=5, Pos 18=2, Pos 19=3, Pos 20=1
- **Suma správnych číslic = 5+2+8+6+5+2+3+1 = 32**

### Krok 7: Preveď slovom do hex
- 32 = "tridsatdva" (slovensky, bez diakritiky)
- Hex kódovanie: t=74, r=72, i=69, d=64, s=73, a=61, t=74, d=64, v=76, a=61
- **"tridsatdva" → hex = 74726964736174647661**

### Krok 8: Nájdi súbor
- Súbor **/hra/na_vyhliadke/74726964736174647661** existuje!
- Obsah: hex-kódované URL a prihlasovacie údaje pre Level 19

### Dekódovaný obsah súboru:
- URL: `687474703a2f2f...` = **http://manik.sk/hra/vo_vyhliadke**
- Meno: `7a616b727574656e65` = **zakrutene**
- Heslo: `7363686f6469736b6f` = **schodisko**

## Súbory
- **obrazok.jpg** - rozhľadňa s číslami a šifrou
- **kalkulacka.gif** - 2-frame GIF (štandardný + MNK kalkulátor)
- **napoveda** - RAR archív (heslo: 9), obsah: "CYKLOTURA NAPRIEC SLOVENSKOM"
- **74726964736174647661** - hex-kódované info o Level 19
- **den09_028.jpg** - obrázok Kláštoriska z cykloturistiky deň 9

## Analýza obrázka

### Horná časť:
- **8-miestne číslo:** 43657381
- **Traja páni:** Gustáv Ivan František = **GIF**
- **Dlhé číslo:** 545746432486465452312314784565371453014 (39 číslic)

### Dolná časť - šifra (nepoužitá v riešení):
```
SKLO  PRST  DÁŠA  MIRO  PUTO  RISK  DLHÁ  DOBA
1243  4321  2341  4321  3214  2143  1432  3412
```

## Ďalší level
- **URL:** https://manik.sk/hra/vo_vyhliadke/
- **Auth:** zakrutene / schodisko
- **Level:** 19

## Status
**VYRIEŠENÉ ✓**
