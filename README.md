# Wall of Libraries

[![Wall of Libraries: a world map of the libraries in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-libraries/)

**The world's libraries on one wall and one map, with the festivals, exhibitions, reading rooms and volunteer projects where anyone can meet them.**

It is a sister of **[Wall of Archives](https://servantsofknowledge.github.io/wall-of-archives/)**, **[Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/)** and **[Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/)**, and is built the same way: one static site, no account, no ads, works offline after the first visit.

## What you can do with it

| You want to… | Where to go |
|---|---|
| Browse libraries by region, as a wall of cards | **Wall** |
| Filter by kind: national, public, university, research and manuscripts, monastic, community and mobile, digital | The chips under the tabs |
| See every library on a world map, zoom into a city, see what's in view | **Map** |
| Find what's on this month and next: book festivals, exhibitions, library days | **Events** |
| Find ways to take part any time: proofread, transcribe, translate a children's book, start a little library | **Events → Any time** |
| Open a library: what it holds, how to meet it, its site | Tap a card or a dot |

Links are shareable: `#map`, `#events`, and `#a-bl` opens one library.

## Two layers

- **The world map** (`data/world-libraries.json`, built by `tools/world_libraries.py`): every item on Wikidata that is a library (Q7075 or any subclass) and has coordinates, refreshed weekly by `.github/workflows/world-libraries.yml`. Its total leads the stats on the wall. It ships empty: run the workflow once to fill it.
- **The wall** (`data/libraries.json`, built by `tools/libraries.py`): a hand-picked list of 94 libraries in 45 countries, from the National Library of India, Khuda Bakhsh, Rampur Raza and Jaffna Public Library to the British Library, Strahov, Oodi, the Library of Congress, Biblioteca Vasconcelos, Bibliotheca Alexandrina, Kenya's camel library and Tūranga, with the digital libraries (Servants of Knowledge, NDLI, Rekhta, Noolaham, Internet Archive, Project Gutenberg, Europeana and others) in their own band. Event months are the usual month; a date is shown only where it was checked against the organiser's page.

## Run it

Any static server: `python3 -m http.server` in this folder, then open http://localhost:8000. To publish, turn on GitHub Pages from the root of the main branch.

## Add a library or an event

Add a row to `A` (or an event to `DAYS`) in `tools/libraries.py`, run `python3 tools/libraries.py`, and open a pull request. Libraries added on Wikidata reach the map at the next weekly refresh. Logos are fetched from each library's own site by `.github/workflows/logos.yml`.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).
