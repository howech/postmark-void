# Postmark Void emblem

*MISSVM · IN · INANE* — sent into the void
*OBLITERATVM · EX · NIHILO* — cancelled out of nothing

A round trip: the card goes into the void and comes back cancelled, which the ∞ in the centre echoes.

- `postmark-void-roundel.svg` — the chosen date-stamp emblem, fonts (EB Garamond 500, Oswald 500) embedded as subsets
- `postmark-void-roundel.png` — 1200 × 1200, transparent background
- `emblem-canvas/` — source of the design canvas with all three options (A cancelled stamp, B date stamp — chosen, C PV monogram)

Ink: `#1f2a44`. Rebuild with `build-roundel.py` in this folder.

## Not public domain

The name **Postmark Void**, this emblem (in every version on the canvas), and the mottos *Missum in inane* and *Obliteratum ex nihilo* used as a mark are the business's identity. They are **not** covered by the repository's CC0 dedication: © 2026 Chris Howe, all rights reserved. See [LICENSE.md](LICENSE.md).

## Rubber stamp

`stamp/postmark-void-stamp.svg` and `.pdf` are the file to send to a stamp maker: solid black, all lettering converted to outlines (no fonts needed), sized 1.5 in across the outer ring (108 pt).

Changes from the screen version, so nothing falls below what laser-engraved rubber holds:

- thin outer ring thickened from 0.38 pt to 0.6 pt
- POSTMARK enlarged from 4.9 pt to 6 pt

At 1.5 in the other sizes are: outer ring 1.13 pt; inner circle and VOID rules 0.56 pt; mottos 6.4 pt; VOID 11.3 pt. Not mirrored: stamp makers mirror the artwork themselves. Rebuild with `stamp/build-stamp.py`.
