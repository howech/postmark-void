# Printing: Tales of Edgar Allan Poe

Added to the VistaPrint cart 2 January 2027: 25 of each of the ten cards (25 sets). The bonus card (Tekeli-li) is held back for now; its design exists but should not be ordered yet.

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
| 1 | The Maelström | A Descent into the Maelström | `01-Maelstrom-front.png` / `01-Maelstrom-back.png` | [design](https://www.vistaprint.com/studio/?workId=151c4994-c95c-498a-a5ce-e6be641f8d81) |
| 2 | The Raven's chamber | The Raven | `02-Raven-chamber-front.png` / `02-Raven-chamber-back.png` | [design](https://www.vistaprint.com/studio/?workId=5ebc4a79-063b-4b22-b45e-7c5a9c002808) |
| 3 | The House of Usher | The Fall of the House of Usher | `03-House-of-Usher-front.png` / `03-House-of-Usher-back.png` | [design](https://www.vistaprint.com/studio/?workId=f05fbd7a-9ba9-4c87-9f1b-7e788ecd7aee) |
| 4 | The seventh chamber | The Masque of the Red Death | `04-Seventh-chamber-front.png` / `04-Seventh-chamber-back.png` | [design](https://www.vistaprint.com/studio/?workId=ed18fcf2-b7d2-4544-98f8-22da094e5971) |
| 5 | The Montresor vaults | The Cask of Amontillado | `05-Montresor-vaults-front.png` / `05-Montresor-vaults-back.png` | [design](https://www.vistaprint.com/studio/?workId=396ac138-a144-4c6f-9c60-3a95636c66b7) |
| 6 | The prisons of Toledo | The Pit and the Pendulum | `06-Pit-and-pendulum-front.png` / `06-Pit-and-pendulum-back.png` | [design](https://www.vistaprint.com/studio/?workId=83e04afd-6863-40ef-919f-d16ef3820cd6) |
| 7 | The Rue Morgue | The Murders in the Rue Morgue | `07-Rue-Morgue-front.png` / `07-Rue-Morgue-back.png` | [design](https://www.vistaprint.com/studio/?workId=4d0237c2-aa1f-47f4-b423-e989d73e70be) |
| 8 | The bridal chamber | Ligeia | `08-Ligeia-bridal-chamber-front.png` / `08-Ligeia-bridal-chamber-back.png` | [design](https://www.vistaprint.com/studio/?workId=106c90fe-9ac8-4746-9dc4-b7580f72fb9e) |
| 9 | The Gold-Bug | The Gold-Bug | `09-Gold-Bug-front.png` / `09-Gold-Bug-back.png` | [design](https://www.vistaprint.com/studio/?workId=77673a1b-fec0-4f7a-b7a6-0e60d1170696) |
| 10 | The one wall standing | The Black Cat | `10-Black-Cat-front.png` / `10-Black-Cat-back.png` | [design](https://www.vistaprint.com/studio/?workId=03f3d617-3bdb-47c5-b8f4-88911652ccec) |
| bonus | Tekeli-li! | The Narrative of Arthur Gordon Pym | `bonus-Tekeli-li-front.png` / `bonus-Tekeli-li-back.png` | [design](https://www.vistaprint.com/studio/?workId=aa5f00fe-9822-4f92-aa7d-00cf32e2e431) |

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
