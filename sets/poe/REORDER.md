# Printing: Tales of Edgar Allan Poe

Not yet ordered. Ten cards plus a bonus card (Tekeli-li).

## VistaPrint settings

Same as the other sets:

| Setting | Value |
|---|---|
| Product | Postcards, product key `PRD-LRS5LQULV` (version 17) |
| Size | 4" × 6" |
| Orientation | Horizontal |
| Paper thickness | Premium |
| Paper stock | Matte |
| Paper finish | None |
| Back side | Color (double-sided) |
| Corners | Standard |
| Mailing services | Not Mailable (we mail them ourselves) |
| Postage / Processing / Address service | Not Applicable |

Artwork: one full-bleed image per side, **1836 × 1236 px** (6.12 × 4.12 in at 300 dpi, including about 1/16 in bleed). The files in this folder are print-ready as they are.

## Ordering

1. Make one 4×6 postcard design per card with the settings above. Upload the `-front.png` and `-back.png` files from this folder and place each full-bleed.
2. Order the same quantity of every card so the sets come out even. Add designs to the cart **one at a time**: adding several at once has silently dropped designs before.
3. After the first order, add each design's VistaPrint link to the table below, as in `sets/verne/REORDER.md`.

## Postage

This set is bigger than the 8-card sets. Eight cards in an envelope weigh about 1.7 oz; ten cards come to about 2.1 oz, which goes over the 2-oz letter rate. Weigh a packed envelope before setting the Stripe shipping rate for this set. The envelope is still an ordinary letter as long as it stays under 1/4 in thick and flexible.

## The cards

| # | Card | Story | Files | VistaPrint design |
|---|---|---|---|---|
| 1 | The Maelström | A Descent into the Maelström | `01-Maelstrom-front.png` / `01-Maelstrom-back.png` | not yet made |
| 2 | The Raven's chamber | The Raven | `02-Raven-chamber-front.png` / `02-Raven-chamber-back.png` | not yet made |
| 3 | The House of Usher | The Fall of the House of Usher | `03-House-of-Usher-front.png` / `03-House-of-Usher-back.png` | not yet made |
| 4 | The seventh chamber | The Masque of the Red Death | `04-Seventh-chamber-front.png` / `04-Seventh-chamber-back.png` | not yet made |
| 5 | The Montresor vaults | The Cask of Amontillado | `05-Montresor-vaults-front.png` / `05-Montresor-vaults-back.png` | not yet made |
| 6 | The prisons of Toledo | The Pit and the Pendulum | `06-Pit-and-pendulum-front.png` / `06-Pit-and-pendulum-back.png` | not yet made |
| 7 | The Rue Morgue | The Murders in the Rue Morgue | `07-Rue-Morgue-front.png` / `07-Rue-Morgue-back.png` | not yet made |
| 8 | The bridal chamber | Ligeia | `08-Ligeia-bridal-chamber-front.png` / `08-Ligeia-bridal-chamber-back.png` | not yet made |
| 9 | The Gold-Bug | The Gold-Bug | `09-Gold-Bug-front.png` / `09-Gold-Bug-back.png` | not yet made |
| 10 | The one wall standing | The Black Cat | `10-Black-Cat-front.png` / `10-Black-Cat-back.png` | not yet made |
| bonus | Tekeli-li! | The Narrative of Arthur Gordon Pym | `bonus-Tekeli-li-front.png` / `bonus-Tekeli-li-back.png` | not yet made |

## QR codes

Every back links to the story on Project Gutenberg. All decode at full and half size.

| Cards | Link |
|---|---|
| 1, 3, 4, 5, 6, 10 | https://www.gutenberg.org/ebooks/2148 (Works of Poe, vol. 2) |
| 7, 9 | https://www.gutenberg.org/ebooks/2147 (vol. 1) |
| 8 | https://www.gutenberg.org/ebooks/2149 (vol. 3) |
| 2 | https://www.gutenberg.org/ebooks/17192 (The Raven, illustrated by Doré) |
| bonus | https://www.gutenberg.org/ebooks/51060 (Arthur Gordon Pym) |

## Build files

Lettering and backs are made by the scripts in `src/poe/` (`front-*.py` and `back-*.py`, rendered with Playwright and Chrome). They use absolute paths from the working session and the fonts in `/home/claude/fonts`, so treat them as a record of the layout rather than a one-click rebuild. `src/poe/assets/` holds the QR codes and the chasm figures cleaned up from the 1838 first edition of Pym.
