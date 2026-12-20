# Level 24 — `/hra/na_hrebeni/`

**URL:** https://manik.sk/hra/na_hrebeni/
**Auth:** `prekrasne:vyhlady` (z Level 23 – súbory `meno` a `heslo`)
**Popis:** "Na hrebeni si stretol krásne kone .."

**Indície:**
1. hľadaj štyri mená z celku
2. správne ťa navedú pavučiny zanechané časom
3. najväčšie meno je URL a 5 nádob ťa pustí ďalej

**Súbory:** `obrazok.jpg`, `page.html`, `cyklotrip_den3_027_timrava.jpg`, `vylet_den5_071_pavuciny.jpg`, `vylet_den5_072_tabule.jpg`

## Čo je v obrázku
- 4 kone na hrebeni: čierny, biely, hnedý, sivý
- vľavo dole: **9 Wingdings znakov** (overené pixelovo – 9 connected components)
  → **HIPOLOGIA** (náuka o koňoch)
- vpravo dole: 4 riadky po 3 znaky:
  ```
  LS0
  aW5
  cm1
  IG5
  ```
- JPEG hlavička: namiesto `JFIF` je v APP0 segmente **`LIPA`** (bajty 6–9)

## Čo je vyriešené
- **pôvod fotky:** `/ukrajina/den04/056.jpg` („.. prekrásne divoké kone ..“ na Polonine Svidovec)
- **pavučiny** = fotky v reportážach, kde sú pavučiny na objektoch s nápismi:
  - `/cyklotrip/den3/027.jpg` → pamätná tabuľa: *„Tu sa 2.X.1867 narodila a do roku 1909
    žila BOŽENA SLANČÍKOVÁ **TIMRAVA** slovenská spisovateľka“* → **TIMRAVA**
  - `/vylet/den5/072.jpg` → turistické tabule: PRAŽSKÝ MLYN, LENTVORSKÝ MLYN, LYSEC
  - (ďalšie: vylet/den5/071.jpg, vylet/den2/027.jpg, slovensko/den01/034.jpg – bez nápisov)
- **najväčšie meno = TIMRAVA = URL** → `https://manik.sk/hra/timrava/`
- **5 nádob** = `/cyklotrip/den3/045.jpg` („.. hen ho, aj tu majú pitnú vodu ..“) —
  5 hliníkových nádob (várnic) na schodoch vedľa vojenskej cisterny s nápisom
  **`PITNÁ VODA`** → **`pitna:voda`** (overené HTTP 200 na `/hra/timrava/`).

## Poznámka k ďalším elementom na `obrazok.jpg`
- `LIPA` (hlavička), `HIPOLOGIA` (wingdings), `LS0 / aW5 / cml / IG5` — zostávajú
  čiastkové technické poznámky (priamo na prechod do `/hra/timrava/` stačili
  `TIMRAVA` a `pitna:voda`).

## Slepé uličky (pre poriadok)
- web.archive.org / stará verzia hry (vitazi.html, popis.html, leonardo/) – nesúvisí
- skúšané a neexistujúce: súbory hipologia, lipa, LIPA, celok, LS0, aW5, cm1, IG5; adresy /hra/hipologia/, /hra/prazsky_mlyn/, /hra/lentvorsky_mlyn/, /hra/lysec/

**Status:** COMPLETED — `/hra/timrava/` (`pitna:voda`) = Level 25 (HTTP 200)
