# Level 21 (Sekierska kuchyna)

**URL:** https://manik.sk/hra/sekierska_kuchyna/

## Prihlasovacie údaje
- **Username:** kalinka
- **Password:** podkoren

**Odkiaľ:** Level 20 - lazy Zaježovej → KALINKA:PODKOREN

## Popis
"Vošiel si do kuchyne na Sekieri a rozmýšľaš čo ďalej .."

## HTML komentár
`<!-- B....L -->` = BAJKAL

## Hinty
1. nájdi súbory a správne ich poskladaj
2. počet guľatých vecí vynásob príveskom pri okne a odrátaj počet plastových fliaš
3. za výsledok pridaj žltý znak z kuchyne a spoj si súvislosti
4. presmyčka z najhlbšieho a najstaršieho jazera na svete je kľúčom
5. talianske cestoviny asi nie sú v poriadku

## Clickable areas
- **stol.jpg** - stôl s jablkami, chlebom a krabicou "Fornini"; vľavo hore štítky `1FEY 2DEV 3END 4ORI 5RPJ`
- **kuchyna.jpg** - druhá strana kuchyne; na lavici sú grécke písmená **β δ θ μ ψ**

## RIEŠENIE ✓

### Krok 1: Súbory (hint 1)
Grécke písmená na lavici sú názvy súborov bez prípony (PNG pásiky 15x3 písmen):
`beta`, `delta`, `theta`, `mi`, `psi` (v repozitári uložené s príponou .png).

Poradie určujú štítky na stol.jpg - tri písmená = prvý stĺpec pásika:

| Štítok | Súbor | Riadky |
|--------|-------|--------|
| 1FEY | delta | FAYODPUDZOVANIE / EEHSSEVERNYPOLI / YPCATOMWATTBEUL |
| 2DEV | psi | DORIRPOCETJKIDO / EKVITDUHAETTNOD / VYEITSGKMRVEAVO |
| 3END | beta | ENKAYAAAIJOULEP / NYSKRUHCBNELESE / DRVODIKOOCPADKK |
| 4ORI | mi | OLOVOYSPVRIAZOS / RLKZNAHAKAKKVLZ / IOUATLUKAFNIOYA |
| 5RPJ | theta | ROBUDOVANIEIMVV / POVAZSKYINOVECO / JODALEKOHLADZSP |

Spolu osemsmerovka 15x15.

### Krok 2: Výpočet (hinty 2 a 3)
- guľaté veci = **7** jabĺk (stol.jpg)
- prívesok pri okne = **3** kotúče (kuchyna.jpg)
- plastové fľaše = **2** (obrazok.jpg)
- 7 × 3 − 2 = **19**, žltý znak z kuchyne = **?** → "19?" = nadpis falošného levelu "Level 19?" (/vo_vyhliadke/),
  kde bola "zbytočná nápoveda" `dolezite.rar` → tu existuje `/sekierska_kuchyna/dolezite.rar`

### Krok 3: Heslo k RAR (hint 4)
- najhlbšie a najstaršie jazero = BAJKAL (aj HTML komentár B....L)
- presmyčka BAJKAL = **jablka** (jablká na stole) → heslo RAR
- obsah: `slova.txt` - 41 slov na vyškrtanie, "spravne vyriesena hadanka zanecha 8 pismen"

### Krok 4: Osemsmerovka
Po vyškrtaní 41 slov ostane 8 písmen: **FESTIVAL** → URL ďalšieho levelu `/hra/festival/`

### Krok 5: Meno a heslo (hint 5)
- "talianske cestoviny asi nie sú v poriadku" → krabica na stol.jpg: je na nej len názov "Fornini",
  značka výrobcu je zabielená
- skutočný výrobok: **Fattorie & Pandea** Fornini (with cracked black pepper and sea salt)
- potvrdenie: /festival/ má Basic auth realm `fattorie` (rovnako ako /sekierska_kuchyna/ má realm `kalinka` = meno)

**Prihlasovacie údaje pre /festival/:**
- **Username:** fattorie
- **Password:** pandea

(Overené 2026-12-12: HTTP 200, stránka "Level 22")

## Súbory
- page.html, obrazok.jpg, stol.jpg, kuchyna.jpg
- beta.png, delta.png, theta.png, mi.png, psi.png - pásiky osemsmerovky (na serveri bez prípony)
- dolezite.rar (heslo: jablka), slova.txt - jeho obsah

## Ďalší level
- **URL:** https://manik.sk/hra/festival/
- **Auth:** fattorie:pandea
- **Level:** 22

## Status
**VYRIEŠENÉ ✓**
