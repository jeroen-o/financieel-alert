# Financieel Alert

Werkplaats voor de nieuwsbrief **Financieel Alert** voor particuliere relaties: artikelen
schrijven, edities samenstellen, publiceren en promoten. Alles draait in de browser, zonder
installatie, op <https://jeroen-o.github.io/financieel-alert/>. Zelfde opzet als
[Hypotheken Update](https://jeroen-o.github.io/hypotheek-update/).

## Pagina's

| Pagina | Waarvoor |
|---|---|
| `site/` | Publieke homepage en nieuwssite voor particulieren |
| `index.html` | Nieuwsbrief samenstellen, personaliseren en exporteren |
| `artikel.html` | Artikel schrijven met B1-check en AFM-signalering |
| `bibliotheek.html` | Archief doorzoeken, artikelen uit Word importeren of zelf toevoegen |
| `edities.html` | Overzicht van de edities |
| `huisstijl.html` | Logo, favicon, kleuren en contrastwaarden |
| `marketing.html` | Deelteksten, carrousel, story, flyer en handtekeningbanner |

## Edities bouwen

```bash
python3 build.py edities/424_gtr.json --mailchimp   # één editie
python3 build.py --all --mailchimp                  # alles
```

Resultaat: `dist/nwkr/<nr>_<code>/index.html` plus `mailchimp.html` en de foto's.
Alleen de Python-standaardbibliotheek.

## Nieuwe editie

1. Kopieer `edities/424_gtr.json` naar `edities/<nr>_<code>.json` en vul titel, intro en de vier artikelen in.
2. Zet de foto's in `edities/<nr>_<code>/foto's/` als `img1.jpg` tot en met `img4.jpg`.
   Geen eigen foto's? In `assets/fotobank/` staan 371 foto's van 424×282 (lijst in `index.json`).
3. `python3 build.py edities/<nr>_<code>.json --mailchimp`
4. Werk `edities/overzicht.json`, `artikelen/archief.json` en `site/nieuws-data.js` bij.
5. Committen en pushen naar `main`; GitHub Pages publiceert automatisch.

## Oud archief inlezen

financieel-alert.nl is vanuit de bouwomgeving niet bereikbaar (403). Exporteer de berichten
in WordPress (Extra > Exporteren > Berichten) en lees ze in:

```bash
python3 import_wxr.py export.xml
```

## Huisstijl

Blauw `#015fa7`, donkerblauw `#01457b` en lichtturquoise `#8fe3ec`, afgeleid van de banner
"Financieel alert!" (`assets/banner-financieel-alert.png`). Het turquoise van de banner zelf
(`#25b7c4`) haalt als tekstkleur op blauw geen 4,5:1 en is daarom opgelicht.

## Compliance

De browsertool en `build.py` signaleren garantie- en superlatiefwoorden en ontbrekende
links, afmeldlink of disclaimer. Dat is signalering, geen goedkeuring: de redactionele
AFM-toets blijft mensenwerk.
