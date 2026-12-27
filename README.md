# Elbutításunk

John Taylor Gatto *Dumbing Us Down* című könyvének magyar fordítása.


# Hol?

Jelenleg a
[GitHub-on](https://github.com/attila-lendvai/dumbing-us-down) lehet
megtalálni a fordítás aktuális verzióját, és ott lehet javításokat
vagy hibákat jelenteni hozzá (_Pull Request_ vagy _Issue_ formájában).

## Letöltés

Az epub fájlok [a GitHub release
oldalon](https://github.com/attila-lendvai/dumbing-us-down/releases/)
érhetőek el.


# Miért?

Egyszerre több dolog inspirált meg erre a fordításra:

 - felszólalni a védtelen és kiszolgáltatott embertársaim védelmében,
   aminek én is nagyon örültem volna, amikor még én magam is védtelen
   és kiszolgáltatott gyerekként vergődtem ebben az embertelen
   rendszerben,

 - Gatto személye előtti tiszteletemből,

 - társadalmunk jólétéért érzett felelősségem,

 - és végül, de nem utolsó sorban egykori gimnáziumi tanárom, Bakondi
   Gábor tiszteletére, aki néha borzongva ugyan, de nagy bátorsággal
   és türelemmel hallgatja az oktatáskritikámat, ami sajnos ritkán
   tudja méltó módon visszaadni Gatto kifinomult gondolatait.


# Státusz

Az eredeti angol bedolgozva (17 fejezet, 513 bekezdés). A szójegyzék
nagyjából kész, és build-elhető egy piszkozat, aminek egyelőre egy
része még gépi fordítás.

A gép által fordított vagy problémás bekezdések jelölve vannak a
végeredmény EPUB-ban is, és a fájl neve is mutatja, hogy ez egyelőre
csak piszkozat.

A kézi ellenőrzés és szerkesztés itt tart:

```
$ make  status
./tools/book status
chapter                title                                    seg   rev  flag  state
01-fm01                Praise for John Taylor Gatto and Dum      49    49     0  reviewed
02-copyright           Copyright                                 16    16     0  reviewed
03-dedication          Dedication                                 4     4     0  reviewed
04-foreword            Foreword                                  28     4     0  reviewing
05-preface             Preface                                   16    16     2  reviewed
06-ch01                1 The Seven-Lesson Schoolteacher          57    42     3  reviewing
07-ch02                2 The Psychopathic School                 51    21     1  reviewing
08-ch03                3 The Green Monongahela                   52     0     0  —
09-ch04                4 We Need Less School, Not More           83     0     0  —
10-ch05                5 The Congregational Principle            49     0     0  —
11-extra_bonus_chapter EXTRA BONUS CHAPTER                       31     0     0  —
12-afterword           Afterword                                 27     0     0  —
13-postscript01        Postscript 2005                            8     0     0  —
14-postscript02        Postscript 2017                           12     0     0  —
15-bm01                Also Available                             8     0     0  —
16-bm02                ABOUT NEW SOCIETY PUBLISHERS              13     0     0  —
17-bm03                A Guide to Responsible Digital Readi       9     0     0  —

total 513 segments, 152 reviewed (29%), 6 flagged
context b22d133f: 7 draft dir(s), 77 chapter(s), 22 stale chapter(s)
```


# Hogyan?

Ez a repo tartalmazza a fordításhoz és az EPUB összeállításához
használt programokat, valamint magát a magyar fordítást is.

- A könyv szerkezete bekezdés szintig 1:1 követi az eredetit; a
  bekezdések azonosítói (`06:017`) a fagyott angol szövegből
  származnak.
- `src/en/` az eredeti, nem szerkesztjük; `src/hu/` a lektorált magyar
  szöveg.
- `drafts/` a modellek változatai, `refs/` a korábbi publikált
  fordítások referenciaként; utóbbiak automatikusan nem kerülnek be a
  könyvbe.
- `state/review.json` tárolja a lektorálás állapotát és a
  megjegyzéseket.
- `make review` a lektoráló felület (`?` a súgó), `make epub` az
  EPUB-okat építi, `make status` a haladást mutatja.

A build folyamat eredményeképpen készül egy magyar, és egy kétnyelvű
EPUB is, amelyben a tanulni vágyók, vagy a fordítást ellenőrző olvasók
egy helyen láthatják a két verziót. A kétnyelvű verzió tartalmazza a
megjegyzéseimet azoknál a bekezdéseknél, ahol lehetne még javítani a
fordításon.

A fordítás megpróbál hű tükre lenni az eredeti szövegnek. Azon a
néhány helyen, ahol ez nem lehetséges, ott hagytam fordítói
megjegyzést a lábjegyzetben, és éltem a fordítói szabadságommal is,
hogy az eredeti szófordulat vagy metafora hangulatát a magyar kultúra
kontextusában is értelmezhető képekkel helyettesítsem.

Könyvtárak:

- `src/en/`: az eredeti angol szöveg (fagyott, nem szerkesztjük).
- `src/hu/`: a lektorált magyar szöveg.
- `drafts/`: az LLM-ek által fordított változatok (modell és
  promptverzió szerint), valamint Mohári fordításának az eredeti
  struktúrájához igazított változata. A `make review` segítségével
  összehasonlíthatók.
- `refs/`: korábbi, emberek által készített fordítások és források
  referenciaként; automatikusan nem kerülnek be a könyvbe.
- `meta/`: stílus, szójegyzék, fejezet-összefoglalók és kiadási
  metaadatok.
- `state/`: a lektorálás állapota (`review.json`).
- `tools/`: a fordítást és a buildet segítő programok.
- `out/`: a generált EPUB-ok.

A paraméterek nélkül futtatott `make` kiírja a használati utasítást.

A `make epub` hozza létre a két EPUB-ot.


## Szójegyzék és kontextus

A `meta/glossary.md` kötelező minden gépi fordításra, a `meta/style.md` a
stílust, a `meta/summaries.md` pedig a fejezetek közötti folytonosságot
biztosítja. A `DRY_RUN=1 make draft ...` kiírja a modell pontos promptját
anélkül, hogy bármit készítene. A `./tools/book terms coverage` listázza
azokat a gyakori kifejezéseket, amelyek hiányoznak a szójegyzékből.


## Szükséges programok

`python3`, `pandoc`, `epubcheck` (Java), `make`, `git`. A gépi
fordításokhoz `opencode` és egy fiók.
