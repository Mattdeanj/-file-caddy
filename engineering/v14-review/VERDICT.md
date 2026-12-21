# Independent review of V14 (codex/file-caddy-v14, f752a8a)

Reviewer: Claude. Review only; nothing changed. Nothing has been printed or measured; all numbers are CAD, slicer or calculation.

## Verdict: PRINT V14

V14 is my V13 with the pocket 1 mm deeper (51.5 mm) and both rib pairs 2 mm lower (9 and 17 mm below the rim). Both changes are small improvements and I found no error. I recommend no further CAD change. Another revision would not raise the odds of success; only a print or a ruler can now.

## What I reproduced

| Check | ChatGPT | Mine |
|---|---|---|
| Five part hashes and plate hash | listed | all OK |
| Dock, three cheeks, cheek plate vs V13 | byte for byte | byte for byte (cmp) |
| Tray vs CAD rebuilt here | 0.0000 mm3 | 0.0699 mm3, all in the lettering (font build) |
| Tray vs V13 tray | pockets and ribs only | 10,368 mm3 removed, 1,106 mm3 added, all inside the pockets |
| Ten pockets, my own sections | 51.5 deep, 18.1 at ribs, 16.5 throat | 51.500 deep; 18.10 at 9 and 17 mm; 19.50 at 7 and 13 mm (old rib sites clean); 16.50 throat; all ten identical |
| Sweep 18 cases x 258 poses | no overlap | no overlap, 18 of 18 |
| Stops; handle gap closed; counter gap open | -0.1605 / 130.0825; 1.897; 5.010 | same |
| stress.py, fit.py | PASS | identical |
| Forces, 3 x 1,152 cases | 0.61 open, 0.92 close, 1.24 pink start, margin 1.36 | same to the third decimal |
| Tray slice, no brim, no supports | 240.80 g, 0 warnings (2.9.2) | 240.82 g, 0 warnings (2.7.2); supports would add 0.5 g |
| Overhangs on the tray | | nothing steeper than 45 degrees added by the ribs |

Dock and cheeks were sliced and swept in my V13 work and are the same files.

## Sponge geometry and retention (my numbers)

| Case | Foam top relative to rim | Tallest file (20.5 mm exposed) | Upper rib inside foam |
|---|---|---|---|
| Curved edge, 53 mm crown | 1.5 above at the middle, 4.25 below at the ends | 22.0 mm (limit 23, hood at 24.9) | yes |
| Straight edge, 47.25 mm | 4.25 below | 16.25 mm | by 4.75 mm |
| Straight, 3 mm flat point, 1 mm crush | 8.2 below | 12.3 mm | by 0.8 mm |
| Straight, 5 mm flat point, 1 mm crush | 10.2 below | 10.3 mm | missed by 1.2; lower rib inside by 6.8 |

V14 against V13: 1.0 mm of handle margin where V13 had none, at the cost of the straight-edge sponge sitting 1 mm lower. That is the right trade, since proud foam is the damaging direction.

## Ranked risks that remain (none fixable in CAD under the current rules)

1. **Sponge is a different size class**, especially thickness. Below 18.1 mm the ribs do not touch, below 16.5 mm the lips do not either. V14 covers 47 to 53 mm of height; it cannot cover an unmeasured thickness.
2. **Short sponge sits deep.** In the worst row of the table the handles stand only about 10 mm above the rim. Usable, and the finger scoops reach 16 mm down, but less convenient.
3. **Files grip the foam harder than about 0.7 to 1.2 N**: the cabinet slides at 0.90 N on a slick counter. Brace the thumb rest or steady it with the other hand.
4. **Rib grip with real foam** is unknown both ways. Too strong can be pared with a blade. Too weak leaves the lips, as in V11.
5. **Bambu Studio toolpaths** are unchecked by anyone: follower tips, tongue slots, lettering.
6. Closing margin 1.36; left spring integral to the dock; store closed.

## Before pressing print (no CAD change)

- Look at the Bambu Studio preview of all three plates: follower tips present at 5.4 / 5.8 / 6.0 mm, tongue slots open, letter islands tied in.
- Print the three cheeks together as supplied so the tips have time to cool.
- If a sponge and a ruler are ever in the same room: thickness over 18.5 mm and point-to-middle between 47 and 53 mm means every assumption here holds.
