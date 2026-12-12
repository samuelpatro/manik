# Level 19

## Level 19 (Fake) - Vo vyhliadke

**URL:** https://manik.sk/hra/vo_vyhliadke/

### Prihlasovacie údaje
- **Username:** zakrutene
- **Password:** schodisko

**Odkiaľ:** Level 18 - hex súbor 74726964736174647661

### Popis
"Výhľad z rozhľadne by bol krajší po východe slnka .."

### Riešenie
- Title: "Level 19?" (otáznik naznačuje, že to nie je skutočný level)
- HTML komentár: `<!-- http://manik.sk/hra/vychod_slnka/ -->` - ďalšia decoy URL
- HTML komentár: `<!-- v tomto leveli zbytocna napoveda: dolezite.rar -->` - nepotrebné
- **SKRYTÝ HINT:** Posledných 10 bajtov obrazok.jpg obsahuje URL skutočného Level 19!
- Posledných 10 bajtov: `/9HUo1-PwZ1` → https://manik.sk/hra/9HUo1-PwZ1/

---

## Level 19 (Real) - 9HUo1-PwZ1

**URL:** https://manik.sk/hra/9HUo1-PwZ1/

### Popis
"Stále sa nachádzaš na rozhľadni .."

### Hinty
1. nájdi 'zoznam' (find the list)
2. nájdi na manik.sk/cyklotrip reportáži fotky podľa zoznamu
3. každá nájdená fotka je jednoslovný výraz podľa zadania → je to aj názov súboru
4. stiahnuté súbory poskladaj do správneho poradia na zobrazenie
5. zobrazené svetové strany ťa dostanú preč z rozhľadne

### Obrazok
- **obrazok.jpg** - pohľad z rozhľadne cez drevenú konštrukciu
- Na obrazku: kompasová ružica (S/J/V/Z) na drevenom tráme
- Číslo: **918949356** (na pravej strane)
- **25 klikateľných štvorcov** usporiadaných v mriežke (5x5)

### 25 PNG súborov (01.png - 25.png)
Každý PNG obsahuje:
- Horný znak (písmeno/symbol)
- Spodné písmeno (A-Z okrem X)
- Vzor bodiek/čiarok na spodku

**Zoradenie podľa spodných písmen (A-Z) dáva:** `<img src="data:image/gif;`

### Súbor "zoznam"
Obsahuje 9 indicií odkazujúcich na fotky z manik.sk/cyklotrip:
```
1 - sedlo v nadmorskej vyske 586m
2 - skrachovana firma v Klenovci
3 - nazov akcie v Budikovanoch
4 - budova s jednoslovnym nazvom v Tisovci
5 - vyroba alkoholu vo Vysnej Pokoradzi
6 - drevene dvere v Zelezniku
7 - zelezna konstrukcia v Lipovci
8 - penzion na lazoch Budina
9 - osada pred Zajezovou
```

### 9 nájdených fotiek z cyklotrip reportáže
| # | Indícia | Odpoveď | Fotka |
|---|---------|---------|-------|
| 1 | sedlo 586m | **hlaviny** | Sedlo Hlaviny |
| 2 | skrachovaná firma v Klenovci | **aquitas** | Firma Aquitas |
| 3 | akcia v Budíkovanoch | **annabal** | Annabal event |
| 4 | budova v Tisovci | **pomocnica** | Budova Pomocnica |
| 5 | výroba alkoholu, Vyšná Pokoradz | **pkpdrink** | PKP Drink |
| 6 | drevené dvere v Železníku | **kino** | Staré kino |
| 7 | železná konštrukcia v Lipovci | **vlek** | Lyžiarsky vlek |
| 8 | penzión na lazoch Budina | **kanadar** | Penzión Kanadár |
| 9 | osada pred Zajezovou | **blyskavica** | Osada Blyskavica |

### Stiahnuté súbory zo servera
- **7 súborov** obsahuje base64 GIF dáta (16x16 px obrázky s písmenom)
- **2 súbory** (kanadar, blyskavica) obsahujú inštrukcie

**GIF písmená:**
| Súbor | Písmeno |
|-------|---------|
| annabal | D |
| pkpdrink | O |
| pomocnica | — (dash) |
| aquitas | E |
| vlek | \| (pipe) |
| kino | N |
| hlaviny | Y |

**Inštrukcie z blyskavica:**
```
1=pkpdrink, 3=vlek, 4=aquitas, 5=kino, 6=hlaviny, 8=pomocnica, 9=annabal
```

**Inštrukcie z kanadar:**
"Ku kazdemu stiahnutemu suboru priradis cislo"

### Dekódovanie správy
Číslo z obrazka: **918949356**
Pozície 9,1,8,9,4,9,3,5,6 → písmená v poradí:

| Pozícia | Číslo | Súbor | Písmeno |
|---------|-------|-------|---------|
| 9 | annabal | D |
| 1 | pkpdrink | O |
| 8 | pomocnica | — |
| 9 | annabal | D |
| 4 | aquitas | E |
| 9 | annabal | D |
| 3 | vlek | \| |
| 5 | kino | N |
| 6 | hlaviny | Y |

**Správa: DO—DED|NY = DO DEDINY** (do dediny = to the village)

### Kompasové smery → Prihlasovacie údaje
Hint: "zobrazené svetové strany ťa dostanú preč z rozhľadne"
Kompas na obrazku: S (sever/north), J (juh/south), V (východ/east), Z (západ/west)

**Prihlasovacie údaje pre /do_dediny/:**
- **Username:** sever
- **Password:** juh

### Ďalší level
- **URL:** https://manik.sk/hra/do_dediny/
- **Auth:** sever:juh
- **Level:** 20

## Súbory
- `levels/19/` - fake level /vo_vyhliadke/: obrazok.jpg, page.html, dolezite.rar (zbytočná nápoveda), `cyklotrip/` (stiahnuté fotky z reportáže)
- `levels/19/real/` - súbory real levelu: 01-25.png, 9 stiahnutých súborov (annabal, aquitas, hlaviny, kino, pkpdrink, pomocnica, vlek + .gif verzie, kanadar, blyskavica), výrezy kompasu
- `levels/19b/` - real level /9HUo1-PwZ1/: obrazok.jpg, page.html, 01-25.png, zoznam, cyklotrip_den1-4.html

## Status
**VYRIEŠENÉ ✓**
