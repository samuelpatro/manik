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
- **dom.jpg** - starý dom/stodola s červenou strechou

## RIEŠENIE

### Krok 1: Nájdenie lazy (osád Zaježovej)
Hint "Wiktória je kamarátka" → pozri Wiktionary/Wikipédiu pre "laz"
Zaježová (obec pri Pliešovciach) má lazy s vlastnými názvami.

### Krok 2: Získanie VŠETKÝCH lazy
Z Wikipédie: Zaježová má 11 lazov. Každý laz je súbor na serveri:

| Laz (abecedne) | Obsah | Letter 1 | Letter 2 |
|----------------|-------|----------|----------|
| blyskavica | k p | k | p |
| bukovina | a o | a | o |
| dolinky | l d | l | d |
| dubina | i k | i | k |
| korienky | n o | n | o |
| podlysec | k r | k | r |
| podriman | a e | a | e |
| podsekier | (space)(space)n | (space) | n |
| polomy | (empty) | - | - |
| riman | `<img src="data:image/jpeg;base64,?">` | ? | ? |
| sekier | abeceda | INSTRUCTION | - |

### Krok 3: Dekódovanie
- **sekier** = "abeceda" → zoradiť lazy ABECEDNE
- Stĺpec 1 (abecedne): k-a-l-i-n-k-a-(space) = **KALINKA**
- Stĺpec 2 (abecedne): p-o-d-k-o-r-e-n = **PODKOREN**
- **polomy** = prázdny (separator)
- **riman** = `<img ...?>` → otáznik (hint 4: "nahraď otáznik")

### Krok 4: Druhý dôležitý súbor (dvor)
- Súbor **dvor** = RAR archív (28,878 bytes)
- Hint 3: "pomôž si názvom obce" → obec = **Pliešovce** (Zaježová patrí pod Pliešovce)
- Heslo: **pliesovce**
- Obsah: textový súbor s base64-encoded JPEG obrázkom
- Obrázok zobrazuje:
  - **http://manik.sk/hra/sekierska_kuchyna** (URL ďalšieho levelu)
  - "meno a heslo zatial vsak nemas .." (credentials sú z lazy)

### Krok 5: Výsledok
- Dva "lazy" = dva stĺpce písmen = **KALINKA** a **PODKOREN**
- Credentials pre /sekierska_kuchyna/: **kalinka:podkoren**

## Súbory
- obrazok.jpg - hlavný obrázok
- dom.jpg - lightbox obrázok domu
- dvor (RAR) - šifrovaný archív (heslo: pliesovce)
- dvor_extracted.txt - obsah archívu (base64 JPEG)
- dvor_image.jpg - dekódovaný JPEG s URL a hintom
- 11 lazy súborov: blyskavica, bukovina, dolinky, dubina, korienky, podlysec, podriman, podsekier, polomy, riman, sekier

## Ďalší level
- **URL:** https://manik.sk/hra/sekierska_kuchyna/
- **Auth:** kalinka:podkoren
- **Level:** 21

## Status
**VYRIEŠENÉ ✓**
