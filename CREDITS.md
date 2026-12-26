# Credits

## 3D models

The data center unit (jacket, cylinder, topside) and the six vessels (crane vessel, barge, tug, service boat, piling barge, cable barge) were modelled for this page in Blender from the sizes in the design report and from published photographs. They are inline in `docs/index.html` as glTF.

The fit-out inside the cylinder (racks with coolers, decks, refrigerant pipes, cable ladders, service shafts, lift, escape ladders) is made by a Python script from exact solids with [build123d](https://github.com/gumyr/build123d) (Apache 2.0). The script checks that every body is closed, that no two bodies share the same space and that nothing floats. The models are in `web/models/`.

The vessels, the fit-out inside the cylinder and the service boat are a concept: no source shows them in detail.

## Textures and sky

From [Poly Haven](https://polyhaven.com), CC0. Reduced in size, colours not changed.

- In the page: concrete_wall_008, dry_mud_field_001, rust_coarse_01, kloofendal_48d_partly_cloudy_puresky.
- In the link preview (`docs/og.jpg`), a render: qwantani_dusk_2_puresky.

## Libraries

[three.js](https://threejs.org) r147 and its GLTFLoader, MIT licence (inline in `docs/index.html`).

## Data and sources

- Design data: the sea-use assessment report for the project (Lingang, Shanghai, 2025), which holds the design report: sizes, weights, piles, cables, levels.
- Construction and operation: reports by CCTV, Xinhua and China Transport News, the builders' accounts (CCCC, ECEPDI) and the operator's statements (HiCloud).
- Budget: a 2024 filing of Highlander, the listed group that the operator HiCloud is part of.
- Cost comparison: Turner & Townsend, data centre cost index 2026-27 (DCCI).
- Rates in the estimate: public sources of 2022 to 2026. Each one is listed with its link on the Sources sheet of the workbook.
- Earlier trial of the idea: Microsoft, Project Natick.
- Satellite image: contains modified Copernicus Sentinel data 2025-2026.

## Drawings

`docs/Lingang_UDC_concept_drawings_v1.pdf` was redrawn by the author from the public sources above. It is a concept, not the designer's drawing.
