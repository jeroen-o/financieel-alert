# Financieel Alert — projectcontext

Werkplaats voor de nieuwsbrief **Financieel Alert** van Bureau DFO voor particuliere
relaties van financieel adviseurs. Live op <https://jeroen-o.github.io/financieel-alert/>.
Afgeleid van de repo `hypotheek-update`; houd de opzet gelijk.

Eigenaar: Jeroen Oversteegen. Werktaal Nederlands — code, commits, comments en interface.

## Uitgangspunten

- Standalone HTML in één bestand per pagina, geen build-step. Externe scripts alleen van cdnjs.
- Geen localStorage in iets dat in een Google Site ingesloten kan worden
  (de bibliotheekpagina gebruikt het wel, met try/catch).
- Nederlandse getalsnotatie (€ 1.234,56).
- AFM- of compliancegevoelige claims expliciet markeren en het risico benoemen.
- Geen donkere modus: nieuwsbrief, werkpagina's en site blijven licht, ook als het systeem op donker staat.

## Structuur

```
index.html          nieuwsbriefgenerator
artikel.html        artikel schrijven met B1-check
bibliotheek.html    archief, Word-import
edities.html        overzicht, gevoed door edities/overzicht.json
huisstijl.html      logo, favicon, kleuren, contrast
marketing.html      deelteksten, carrousel, story, flyer
nieuw-design.html   ontwerpvoorstel nieuwe huisstijl; bestanden in nieuw-design/ (nog niet doorgevoerd)
site/               publieke homepage en nieuwssite (nieuws-data.js)
build.py            bouwt edities; import_wxr.py leest een WordPress-export in
edities/            <nr>_<code>.json en <nr>_<code>/foto's/img1..4.jpg
artikelen/          artikelen per editie, archief.json, alle.json
assets/             logo, favicon, banner, deeliconen, fotobank (371 foto's, 424×282)
dist/nwkr/          bouwresultaat, wordt meegecommit zodat Pages het serveert
```

## Twee implementaties, één uitkomst

`index.html` (JavaScript) en `build.py` (Python) bouwen dezelfde nieuwsbrief-HTML.
Wijzig je de opbouw in de een, pas de ander dan in dezelfde commit aan.

## Kleuren

Blauw `#015fa7`, donkerblauw `#01457b`, lichtturquoise `#8fe3ec` (in de code heet die
variabele nog `--goud` / `MERK_GOUD`). Op wit is het accent `#0b7480`.

## Bouwen en controleren

```bash
python3 build.py --all --mailchimp
```

Na een wijziging: `node --check` op het uitgepakte script en `ast.parse` op `build.py`.

## Open punten

- Alleen editie 424 (december 2026) staat erin. Het oude archief op financieel-alert.nl
  is vanuit deze omgeving niet op te halen (403); gebruik `import_wxr.py` met een export.
- De datum van editie 424 (8 december 2026) is een aanname: de nieuwsbrief verschijnt rond
  de tweede week van de maand.
- Alleen het erfbelastingartikel heeft zijn echte link (`?p=16649`); de andere drie
  verwijzen naar de eigen nieuwssite.
- De schade-editie van december 2026 (`edities/202612_sch.json`) heeft een eigen nummer
  (202612) en `editie_label`, omdat het echte editienummer onbekend is. De intro is door
  Claude geschreven, niet door de redactie; de foto's komen uit de fotobank.
- In de teksten van 424 zijn zes tikfouten hersteld (o.a. "werkgeen pensioen").
- `artikelen/oud-archief.json` (blok "Ouder archief" op `edities.html`) bevat alleen titels en links van oude
  artikelen, verzameld uit zoekresultaten. Niet volledig; datum, editienummer en tekst ontbreken.
