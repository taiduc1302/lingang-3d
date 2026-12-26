# A data center in the sea, in 3D

**Open the 3D page: https://taiduc1302.github.io/lingang-3d/**

How the Lingang offshore data center off Shanghai (UDC-SH-001) was built, delivered and run. A steel cylinder with 192 server racks stands on four piles inside a wind farm, 13 km out at sea. The sea cools it, and nobody works on board.

This is a civil estimator's reconstruction from public sources: the design report filed for the sea-use permit, the builders' accounts, state media footage and the operator's filings. Turn it, zoom it and step through 17 stages. A drawing and the numbers follow each stage.

The page speaks five languages: English, 中文, Tiếng Việt, Українська and Русский.

- The film, four and a half minutes: https://youtu.be/yH6Sb2yTNLs
- Article and newsletter: https://www.linkedin.com/newsletters/applied-ai-for-estimating-7492958600961675265
- Episode 1 of the series, Colossus 2 in Memphis: https://taiduc1302.github.io/colossus-2-3d/

## How to use

| Control | What it does |
|---|---|
| **Play the story** | Runs all 17 stages in about two minutes. |
| **Next** / **Back** | Steps one stage at a time. The arrow keys do the same; space plays and pauses. |
| Stage rail (17 buttons) or **Stages** | Jumps to any stage. |
| Drag | Turns the view. |
| Right-drag or Shift + drag | Moves the view. |
| Scroll, or pinch on a phone | Zooms. |
| **Reset view** | Returns to the stage's camera. |
| **Cost** | The owner's budget and an independent estimate. |
| **Drawings** | Three concept sheets as a PDF. |
| Language button | Switches the language. |

A link can open the page in one language: add `?lang=zh`, `?lang=vi`, `?lang=uk`, `?lang=ru` or `?lang=en` to the address.

The page loads about 13 MB. It works in a desktop browser and on a phone.

## The 17 stages

1. A data center in the sea
2. In a wind farm off Shanghai
3. Why the sea
4. Microsoft tried it first
5. Underwater?
6. Built on land, towed 220 km
7. Typhoon country
8. Four piles, 58 m into the mud
9. One lift, 18 cm to spare
10. Two cables into the wind farm
11. Inside the cylinder
12. Where the heat goes
13. Nobody on board
14. Online
15. The numbers
16. What it cost
17. What comes next

## What is real and what is a concept

Every stage carries a tag:

- `RECORD`: the design report, the builders' accounts and public reports.
- `CONCEPT`: the author's assumption.

The sizes come from the design report. The waterline, the colours, the vessels, the cable routes, the turbine layout and the layout inside the cylinder are a concept, not the operator's design. The drawings are redrawn from public sources and are not the designer's drawings.

Illustration from public sources. Not affiliated with HiCloud or Highlander.

## What it cost

The **Cost** panel shows two figures for phase 1 (2.3 MW), both without servers:

- the owner's budget from its 2024 filing: 125.7 million yuan;
- an independent estimate from public unit prices: 80 to 175 million yuan, 120 million in the middle.

The estimate is a range, not a quote. The workbook with every line, rate and source is `docs/Lingang_Phase1_Independent_Estimate_v3.xlsx`.

## Translations

The texts were machine-translated and checked in a second pass for each language. A native speaker has not read them yet. Found a wrong word? Open an issue. The table of all texts is `web/translations.json`.

## Files

- `docs/`: the site as served by GitHub Pages.
  - `index.html`: the page, the engine, three.js, the models and the texts in five languages, in one file.
  - `Lingang_UDC_concept_drawings_v1.pdf`: three concept sheets.
  - `Lingang_Phase1_Independent_Estimate_v3.xlsx`: the estimate.
  - `og.jpg`: the link preview.
- `tools/build_site.py`: builds `docs/` from the scene page. The scene and the 3D kit stay outside this repository.
- `tools/add_inside.py`: puts the fit-out of the cylinder into the page; `build_site.py` calls it.
- `tools/store_values.py`: stores the results of the formulas in the estimate workbook, so that previews show them.
- `web/models/` and `web/inside.js`: the fit-out as three glTF files (one rack, one deck, the parts that go through all decks) and the code that stands them in the scene.
- `web/overlay.html`: the welcome card, the stage rail, the player buttons, the language menu and the cost panel.
- `web/translations.json`: every text in five languages.
- `tests/`: checks of the page's text, run with `python -m unittest tests.test_site`.
- `CREDITS.md`: models, textures, libraries and data, with their licences.

Made by [Michael Vu](https://www.linkedin.com/in/vutaiduc/), civil estimator.
