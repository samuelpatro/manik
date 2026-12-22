# Level 25 (Timrava)

**URL:** https://manik.sk/hra/timrava/

## Prihlasovacie údaje
- **Username:** pitna
- **Password:** voda

**Odkiaľ:** Level 24 - tabuľa TIMRAVA (cyklotrip/den3/027.jpg) a 5 nádob pri cisterne PITNÁ VODA (cyklotrip/den3/045.jpg).
Overené 2026-12-22: HTTP 200, stránka "Level 25".

## Popis
"Nachádzaš sa v dome u Boženy Slančíkovej-Timravy .."

## HTML komentár
`<!-- Hladaj, cestuj, vzdelavaj sa, uvazuj, premyslaj a informuj sa .. -->`

## Hinty
1. nájdi hlavného hrdinu z poslednej novely iného autora
2. pomôž si mestom v ktorom sa aktuálne nachádzaš
3. za počet A4 pridaj číslo domu pred ktorým je zaparkovaná V3S na Štefánikovej ulici
4. hľadaj názov horárne a použi redigenta
5. sústreď sa na prvé slovo v druhom riadku
6. hľadaj priezvisko koordinátorky bez diakritiky v hexadecimálnom tvare
7. nájdený súbor oprav a dekryptuj ním samým, prvý znak je #
8. úsmev ;)

## Image map (obrazok.jpg)
- `kazatel.jpg` (lightbox, coords 694,476,768,592) - časopis na zemi
- `underwood.jpg` (lightbox, coords 577,477,676,593) - písací stroj na zemi

## Čo je v obrázkoch
### obrazok.jpg (900x600)
- izba s policou plnou džbánov a hrnčekov, stôl s obrusom, na zemi písací stroj a časopis
- na zelenom džbáne na 2. poličke iniciály **E.H.**
- vpravo hore text: `wI=mES` a pod ním `&*#$%\`
- veľký nápis **500m**
- vľavo dole Base64 `MzQ3NTA1MDUzNjI1` → **347505053625** (12 číslic)
- strings/koniec súboru: nič skryté

### underwood.jpg (753x600)
- nápis: "písací stroj Underwood nepoužívala iba Timrava"
- písací stroj Underwood Standard Typewriter
- **JPEG hlavička:** v APP0 namiesto `JFIF` je **`254`** (ako L24 mal `LIPA`)

### kazatel.jpg (600x900)
- časopis **EVANJELICKÝ KAZATEĽ**, homiletický časopis, Ročník XII., Vydané 1. októbra 1926, Číslo 6
- **Rediguje DUŠAN FAJNOR**, ev. a. v. farár čáčovský a senior nitrianskeho bratstva → "redigent" z hintu 4
- OBSAH (strana): Poďakovanie za úrody zemské. A. Barthó 242; 17. ned. po sv. Trojici Ján Drobný 246;
  18. Ján Ďurovič 251; **19. Julius Bodnár 254**; 20. Ján Lichner 260; 21. —há— 265; Pamiatka reformácie Ján Drobný 271;
  22. —d— 277; 24. Ján Lacko ml. 285; 25. Ján Bákoss 289; Reči príležitostné: Nad rakvou J. Cimráka (Dr. Jur Janoška) 41,
  Pohrebná reč nad rakvou utopeného dieťaťa (J. Lacko ml.) 47
- Liptovský Sv. Mikuláš, nákladom Tranoscius, 1926
- `254` z hlavičky underwood.jpg = strana kázne Juliusa Bodnára

## Pracovné úvahy (nepotvrdené)
- **iný autor s Underwoodom = Janko Jesenský**: v jeho Pamätnom dome v **Bánovciach nad Bebravou** (obnovený, otvorený 15.6.2026)
  je v pracovni písací stroj Underwood; Jesenský ho používal aj v Bratislave (teraz.sk, historik Trenčianskeho múzea M. Štepo)
- kandidát na mesto (hint 2/3): **Bánovce nad Bebravou** → hľadať V3S na Štefánikovej ulici (Street View)
- posledná próza Jesenského podľa sk.wikipedia: *Strach* (1946, posmrtne); hrdina zatiaľ nezistený (zlatyfond.sme.sk blokuje sandbox)
- *Demokrati* (román, 1934-38) - hrdina Dr. Landík (román, nie novela)
- hint 7 + `&*#$%\` / `wI=mES`: možno súvisí s formátom/šifrou výsledného súboru ("prvý znak je #")
- hint 8 "úsmev ;)" - smajlík
- V3S na Štefánikovej ulici = Google Street View (sandbox ho nevie otvoriť)
- v uložených Manikových reportážach (cyklotrip, dukla, slovensko, ...) sa nenachádza "Underwood", "V3S" ani "koordinátorka"

## Súbory
- page.html (cp1250), page_utf8.html, obrazok.jpg, kazatel.jpg, underwood.jpg

## Status
**IN PROGRESS**
