# Postmark Void

Postcards from places you can't actually visit: fictional places, and places that no longer exist.

Each set is eight real, mailable 4 × 6 in postcards. The fronts show the place; the backs are left open for a message and an address, over a faint background drawn from the source (a map, a log page, an almanac, a catalogue) and a QR code linking to the book on Project Gutenberg.

**The postcard sets, their art and the scripts in this repository are dedicated to the public domain under [CC0 1.0](LICENSE).** Print them, change them, sell them: no permission or credit needed.

**The exception is the brand.** The name Postmark Void, its emblem and its mottos, everything in [`brand/`](brand), and the website in [`site/`](site), are not covered by CC0 and stay all rights reserved; see [`brand/LICENSE.md`](brand/LICENSE.md). Please don't sell cards under the Postmark Void name or emblem.

## Sets

| Set | Source | Folder |
| --- | --- | --- |
| Greetings from the Mythos | H. P. Lovecraft: Arkham, Innsmouth, Dunwich, Kingsport, R'lyeh, the Mountains of Madness, Ulthar, Yuggoth | [`sets/lovecraft`](sets/lovecraft) |
| The Voyage of the *Dulcibella* | Erskine Childers, *The Riddle of the Sands* (1903) | [`sets/dulcibella`](sets/dulcibella) |
| Twenty Thousand Leagues | Jules Verne, *Vingt mille lieues sous les mers* (1869–70): three cards aboard the U.S.S. *Abraham Lincoln*, five aboard the *Nautilus* | [`sets/verne`](sets/verne) |

Each folder holds a front and a back PNG per card. The Verne folder also has the image prompts used for the fronts ([`PROMPTS.md`](sets/verne/PROMPTS.md)).

## Printing

The files are built for VistaPrint's 4 × 6 in postcards and have printed well there:

- **Size:** 1836 × 1236 px, i.e. 6.12 × 4.12 in at 300 dpi, including about 1/16 in bleed on every side. Keep important detail away from the edges.
- **Settings that worked:** horizontal, Premium thickness, Matte finish, double-sided colour, standard corners.
- **Order:** upload each design separately, one front and one back.

To mail them in the US, the backs follow USPS automation spacing:

- Nothing dark in the bottom 5/8 in, from 1.25 in from the left edge to the right edge (the barcode clear zone).
- Address lines at least 1/2 in from the sides, the lowest at least 3/4 in from the bottom.
- Backgrounds faded and blurred behind the address.

## How the cards are made

- **Fronts:** AI-generated art (ChatGPT) for the Dulcibella and Verne sets, hand-built vector designs for Lovecraft. The art is trimmed, scaled to print size and lettered with HTML rendered in headless Chrome (Playwright).
- **Backs:** HTML pages rendered the same way. The Verne backs use figures worked out for the story:
  - the sun's real positions for July and November 1867 (astropy), in the style of the *American Ephemeris* and the *Connaissance des Temps*;
  - Nemo's first noon sight of 8 November 1867, worked from the Paris meridian;
  - a table of haversines (*demi-sinus verses*) with a worked altitude;
  - saturated-steam properties up to Farragut's "ten atmospheres" (IAPWS);
  - a ballistic range table for Verne's 16 km bow gun.
- **QR codes:** version 3, error correction M, with a 4-module quiet zone. Every code was checked to decode at full and half resolution.

The scripts are in [`src/`](src). They were written for one machine and contain absolute paths, so treat them as a reference rather than a ready-to-run tool.

## Assets and sources

- [`assets/verne/`](assets/verne): the *Nautilus* emblem ("Mobilis in mobili"): the italic roundel used on the cards as `nautilus-roundel-italic.svg` (fonts embedded, so it renders correctly anywhere) and a 1200 px transparent `nautilus-roundel-italic.png`, plus the other draft versions (`logo-*.svg`); the two route maps from the 1871 illustrated Hetzel edition (Gutenberg #54873) and the cropped, tinted versions used on the backs; and a monkey-wrench engraving from a 19th-century machinist's manual, used for Ned Land's *clef anglaise*.
- Source texts consulted: Project Gutenberg #5097 (French), #54873 (French, illustrated), #164 and #2488 (English translations; the Lincoln cards' QR codes link to #2488), and #2360 (*The Riddle of the Sands*, with its maps).

Apart from [`brand/`](brand) and [`site/`](site), everything included in this repository is either our own work, dedicated under CC0, or already in the public domain.

---

Made with help from Claude.
