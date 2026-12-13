# Level 24 (Na hrebeni)

**URL:** https://manik.sk/hra/na_hrebeni/

## Prihlasovacie údaje
- **Username:** prekrasne
- **Password:** vyhlady

**Odkiaľ:** Level 23 - súbory `meno` a `heslo` (hex) v /na_povale/

## Popis
"Na hrebeni si stretol krásne kone .."

## Hinty
1. hľadaj štyri mená z celku
2. správne ťa navedú pavučiny zanechané časom
3. najväčšie meno je URL a 5 nádob ťa pustí ďalej

## Doterajšie zistenia (2026-12-12)
- obrazok.jpg: štyri kone na hrebeni (čierny, biely, hnedý, sivý); bez skrytých dát na konci súboru
- vľavo dole rad symbolov písma **Wingdings**: ☟ ✋ 🏱 ⚐ ☹ ⚐ ☝ ✋ ✌ = H I P O L O G I A → **HIPOLOGIA** (náuka o koňoch)
- vpravo dole blok 4x3 znakov:
```
LS0
aW5
cm1
IG5
```
  každý riadok ako Base64 dáva čitateľný text: `--`, `in`, `rm`, ` n` (spolu zatiaľ nedáva zmysel; možno chýba štvrtý znak každej štvorice)
- "pavučiny zanechané časom" = pravdepodobne webový archív (Wayback Machine)
- skúšané názvy súborov v /na_hrebeni/ (404): hipologia, LS0, aW5, cm1, IG5
- tabuľka víťazov (vitazi.html) naznačuje, že do konca hry ostáva už len málo levelov

### Hlavička obrázka (nové)
- v obrazok.jpg je v APP0 segmente namiesto identifikátora `JFIF` text **`LIPA`** (bajty 6-9) = prvé zo štyroch "mien"; všetky písmená LIPA sú obsiahnuté v slove HIPOLOGIA
- žiadny iný obrázok z levelov 1-23 nemá zmenenú hlavičku
- skúšané (404): súbory lipa, LIPA, celok, celok.jpg; adresa /hra/hipologia/
- stará hra z archívu: /hra/leonardo/ bol starý "LEVEL 08 - Niečo tu nesedí" (tipy: "URoLóg medzi lekármi nie je, no v zozname figuruje", "správny súčet je teleport"), /hra/ 2005 = pravidlá a changelog (21 levelov)

### Wayback Machine (2026-12-12)
- web.archive.org bol 12.12.2026 "temporarily offline" (zo sandboxu 502), zoznam archivovaných adries poslal Samuel
- archív obsahuje starú prvú verziu hry (2005-2008): /hra/level01/, level02/, level3/, 3/, 64/, altanok/, cd/, chodba/, cskom/, eskam/, Eskom/, Hudba/, izba/ (13brk.html, 13krb.html), komin/, kramare (ciara.jpg, ciara.rar), kufor/ (level02.jpg), leonardo/ + leonardo/zoznam/ (level08.jpg), obraz/, odkazy/, sms/, vkaravane/, popis.html, vitazi.html, guestbook/, zvuk.mp3, plus /hra0/, /hra2/, /hradva
- snapshoty na pozretie: vitazi.html 20070206060736, leonardo/ 20070317232950, leonardo/zoznam/ 20070317193844, popis.html 20051220083208
- fotka koní nie je z reportáže Dukla (Strmá prť, cast3/036-038.jpg sú iné zábery)


### Slepé uličky (2026-12-12 popoludní)
- stará tabuľka víťazov (snapshot 20080914001500, 51 prezývok): žiadna prezývka nesúvisí s HIPOLOGIA/LIPA ani s koňmi
- leonardo/zoznam/zoznam.gif nie je v archíve, level08.jpg je archivovaný ako 404 → starý zoznam lekárov sa nedá získať
- blok LS0/aW5/cm1/IG5: žiadne poradie čítania (riadky, stĺpce, had, diagonály) nedáva súvislý Base64 text; reťazce sa nenachádzajú v žiadnom súbore z levelov 1-23
- pavučiny na obrázkoch starších levelov: nič použiteľné (viditeľné len na lampáši v Level 06)
- krajina na fotke vyzerá ako karpatská polonina (možno Ukrajina), "celok" môže byť aj geomorfologický celok (neoverené)

## PRIELOM (2026-12-13): URL ďalšieho levelu
- "pavučiny zanechané časom" NIE sú Wayback Machine, ale **pavučiny na fotkách v Manikových reportážach**
- manik.sk/cyklotrip/den3/027.jpg (popis ".. pavučinky jak na halloween ..") = opavučinovaná pamätná tabuľa:
  "Tu sa 2.X.1867 narodila a do roku 1909 žila BOŽENA SLANČÍKOVÁ **TIMRAVA** slovenská spisovateľka"
- najväčšie meno na tabuli = TIMRAVA → **https://manik.sk/hra/timrava/** existuje (401, realm "manik") = Level 25
- ďalšie fotky s pavučinami (zatiaľ nepoužité): vylet/den5/071.jpg (zaváraninový pohár v pavučinách na starej horárni pri Pražskom mlyne),
  vylet/den5/072.jpg (tabule PRAŽSKÝ MLYN 385 m, LENTVORSKÝ MLYN, LYSEC, LYSEC 716 m), vylet/den2/027.jpg (pavučina v lese)
- skúšané adresy (404): /hra/prazsky_mlyn/, /hra/lentvorsky_mlyn/, /hra/lysec/
- **chýba meno a heslo**: "5 nádob ťa pustí ďalej" + "štyri mená z celku" (LIPA, HIPOLOGIA a blok LS0/aW5/cm1/IG5 ešte nie sú vysvetlené)
- web.archive.org a staré stránky hry (popis.html, vitazi.html) boli slepá ulička

## Ďalšie kroky (stav pri prerušení 2026-12-12, čiastočne prekonané)
**Otvorené hinty**
- hint 1: tri zo štyroch "mien" chýbajú (zatiaľ len LIPA z hlavičky JPEG); nevieme, čo je "celok"
- hint 2: čo presne sú "pavučiny zanechané časom" (Wayback Machine? písmo Webdings, kde `"` = pavučina? pavučiny na fotke?)
- hint 3: "najväčšie meno" = URL ďalšieho levelu, "5 nádob" = meno a heslo (nevieme)

**Nevyskúšané výklady**
1. štyri mená = štyri kone: farby (vranik, belus, hnedak, sivko) alebo plemená (LIPA → lipican, v Karpatoch hucul); "najväčšie" = najväčší kôň alebo najdlhšie meno
2. "celok" = geomorfologický celok / pohorie na fotke; mená = vrchy na hrebeni, "najväčšie" = najvyšší vrch
3. mená zložené z písmen slova HIPOLOGIA (LIPA, OLGA, POLA, ...)
4. blok LS0/aW5/cm1/IG5 doplniť o štvrtý znak v každom riadku (text `--?in?rm? n?`)
5. sk.wikipedia "Hipológia" a jej história úprav (zo sandboxu Wikipedia vracala 404, treba skúsiť znova)

**Čo treba od Samuela / z archívu**
- zistiť, kde bola fotka koní odfotená (ktorá Manikova reportáž; vyzerá ako ukrajinská polonina)
- web.archive.org zo sandboxu nefunguje; stránky starej hry treba vkladať ručne (zaujímavé: /hra/kramare, /hra/izba/, /hra/obraz/, /hra/popis.html)
- pravidlo: žiadne hádanie mien súborov ani loginov, len kroky odvodené z indícií

## Súbory
- page.html, obrazok.jpg
- cyklotrip_den3_027_timrava.jpg, vylet_den5_071_pavuciny.jpg, vylet_den5_072_tabule.jpg - fotky s pavučinami z reportáží

## Status
**IN PROGRESS**
