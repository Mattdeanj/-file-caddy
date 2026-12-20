# File Caddy V7: gravity-assisted, two-sided soft detent (magnet-free)

Author: Claude. Built on V6 (`engineering/v6`, ChatGPT) after the review in `engineering/v6-review/VERDICT.md`. The root of the repository is still the original four-magnet design and V6 is untouched. Nothing has been printed. Every force below is calculated.

![Sections and detent profile](results/section.png)

## What V7 keeps from V6

The widened handle envelope (plus or minus 8.5 mm at 23 mm projection, 2.1 mm running gap), the right-hand closed stop on the removable cheek, the chamfers, bevelled handhold roof, teardrop socket roofs and flared axle roots, the outside top screw boss, the single-pocket coupon and the pilot-hole strip. The tray pockets, lips and scoops are unchanged: 52.5 x 19.5 x 48 mm, 1.5 mm lips, ten uncut sponges.

## What V7 changes, and why

| Change | V6 | V7 | Reason |
|---|---|---|---|
| Pivot position in the tray | 24 mm behind the front face, 44 mm up the stack | 19 mm, 48 mm | Loaded tray centre of gravity now sits 4.7 mm behind the pivot when closed. Gravity holds the tray shut with 12 N.mm and open with 23 N.mm, and reverses at 31 degrees. In V6 gravity gave 2.5 N.mm closed |
| Detent type | Spring always pressed on the tray side, dropping into a conical seat at each end | Follower runs clear in a V-groove from 24 to 98 degrees and climbs a bump near each stop | No rubbing, wear or spring load through most of the swing. Gravity can finish the motion |
| Number of springs | One, right cheek | One in each cheek, mirror images | Side thrusts cancel. The tray is centred by the springs instead of being pushed onto the left cheek. Force depends on total width error, not on where the tray sits |
| Spring section | 6 x 3 mm, 29 mm long, 4.0 N/mm at 2400 MPa | 6 x 2.2 mm, 40 mm long, 0.60 N/mm at 2400 MPa | Soft and long-travel. Working deflection 0.8 mm (closed bump) and 1.5 mm (open bump) |
| Ramp angles | 45 degrees open, 29 degrees closed, same both ways | Leaving a stop: 40 open, 35 closed. Approaching a stop: 15 open, 12 closed | Steep to hold, shallow to enter, so the tray falls into each seat under gravity but needs a deliberate pull to leave |
| State at the stops | Follower touching nothing, 0.5 to 2.75 degrees of free play | Follower on the leaving ramp with preload: 0.28 mm closed, 0.98 mm open | No free play. The open stop is firm because that is where files are pulled |
| Cheek variants | Light, Medium, Firm | Standard, Light (right follower 0.4 mm shorter) | One spare tuning step |
| Screws | Two under the hood, one front, one top | Re-sited to (41, 6.8), (57, 9.0), (-14.5, 3.9) mm above the counter, plus the top boss | The lower pivot removed material under two of the V6 sites |
| Click coupon | One-sided hub and cheek crop with washers | The real side walls, sockets, tracks, axles and both tongues at the real 0.5 mm side gaps, 18 mm wide, with a 55 mm lever | Tests the two-sided behaviour that the full assembly depends on |

Overall size: 152 wide x 109.9 deep x 136.3 high closed (V6: 152 x 108.5 x 144.4). Deepest point of the swing 154.8 mm (V6 148.3). The tray's forward reach when open is unchanged at 80 mm from the pivot.

## Results (`results/`)

All from `verify.py` and `balance.py` run on the exported 3MF meshes.

- Meshes equal the rebuilt CAD (symmetric difference 0.000 mm^3 for tray, dock and both cheeks). All watertight, one body each.
- Rigid overlap through 0 to 130 degrees at 0.5 degree steps: 0.0000 mm^3 with the tray centred and shifted 0.5 mm left. Shifted 0.5 mm right there is the same 0.03 mm^3 graze at the axle flare that V6 has.
- Handle envelope gap 2.0 mm minimum. Counter gap 5.1 mm minimum.
- Stops are hard: 51 mm^3 of overlap 0.5 degrees past closed, 432 mm^3 0.4 degrees past open.
- Follower deflection found by retracting the mesh follower until it clears the mesh tray: 0.277 mm at closed, crest 0.79 mm at 4.5 degrees, zero from 24 to 98.5 degrees, crest 1.48 mm at 124 degrees, 0.975 mm at open. Left and right profiles identical. Within 0.04 mm of the designed profile.
- Proxy slices (PrusaSlicer 2.7.2, V6's profile): tray 227.7 g, dock 164.1 g, cheek 26.7 g, click coupon 41.6 g, pocket 29.5 g. No slicer warnings. With supports enabled at 40 degrees the dock and cheeks get none; the tray gets 0.75 g, at the handhold roof and along the cam tracks.

Forces, for three combinations of spring modulus and plastic-on-plastic friction:

| | E 2400, mu 0.20 | E 3000, mu 0.30 | E 3500, mu 0.35 | Limit |
|---|---|---|---|---|
| Pull at the top pocket to open | 0.42 N | 0.54 N | 0.64 N | slides at 1.10 N, tips at 2.08 N |
| Vertical lift on the lip to close | 0.72 N | 0.93 N | 1.10 N | cabinet front lifts at 1.74 N |
| Pink-row file pull before the tray starts to move | 0.77 N | 0.96 N | 1.11 N | |
| Pink-row file pull before the tray lets go | 0.96 N | 1.24 N | 1.48 N | |
| Rotary-row push before the tray lets go | 1.63 N | 2.11 N | 2.51 N | |
| Extra push needed to seat (closed / open) | 0 / 0 | 0 / 0 | 0.9 N.mm / 0 | |

Total side clearance wrong by plus or minus 0.4 mm moves the open detent torque by about 13 percent and the closed one by about 25 percent, and the preload at both stops stays positive. Strain in the tongue: 0.06 percent at rest closed, 0.20 percent at rest open, 0.31 percent at the open crest, 0.41 percent if the tray is forced hard against one cheek.

## What I am not sure about

1. **Nothing is measured.** Modulus, friction, sponge grip and counter friction are assumed ranges.
2. **Is 1 N of pink-row hold enough?** Nobody has measured the force to pull a file from the foam.
3. **Creep at the open stop.** The tongues sit at 0.20 percent strain whenever the caddy is open. I expect some relaxation in PLA over months. It would weaken the open hold, not jam anything.
4. **Self-seating margin.** Gravity exceeds the entry-ramp torque by only 0 to 12 N.mm at open, and at closed by 5 N.mm at best and falls 1 N.mm short at worst. If the tray stalls on a bump, a light press finishes it; pressing down to open is reacted by the counter.
5. **The left tongue is part of the dock.** If it breaks or proves wrong, the fix is an 8 hour reprint. The right cheek is the tuning part.
6. **Tongues move outward** up to 1.5 mm past the cheek face while crossing a bump. Brace a thumb on top of the hood, not on the cheeks.
7. **Two 1.6 mm U-slots** now pass through the cabinet sides, one per cheek.
8. **Cam tracks** are 2.3 mm deep V-grooves in the 9 mm tray side walls, printed in a vertical wall with 45 degree flanks. The slicer asks for a little support there at a 40 degree threshold. I expect them to print without, but that is untested.
9. **Follower tip** is a 1.0 mm flat on a 30 degree cone. It only touches near the stops, but it is small.
10. **Cheek bowing** under 1 to 2 N of spring reaction is not modelled.
11. **The lower pivot thins the base** under the hood. Dock mass fell from 182 g to 164 g, so the cabinet is about 4 percent lighter than V6.
12. **Opening depth grew** by 6.5 mm.

## Print order

1. `print/01-Pocket.3mf` and `print/02-Click.3mf` (71 g together). The click plate holds four pieces: the 18 mm hub with lever, the left cheek crop with spacer, the right cheek crop, and the pilot-hole strip. Seat the hub on the left axle, add the right cheek, and fix it with two M3 x 10 screws.
2. On the click coupon check: the tongues flex and return without whitening; the hub runs free through the middle of its swing; it clicks at both ends; it has no rattle at either end. Hang a known weight on the lever at a measured distance to read the release torque. Compare with 13 to 25 N.mm leaving closed and 29 to 57 N.mm leaving open.
3. Only then `10-Tray`, `11-Dock` and `12-Cheek-Standard`.

Bambu Studio: open each 3MF as geometry, A1, 0.4 mm nozzle, 0.2 mm layers, no supports, keep the orientation. Brim on outer edges only, so nothing bridges the tongue slots.

## Reproduce

```sh
cd engineering/v7
pip install -r requirements.txt
python build.py
python verify.py
bash slice.sh        # needs prusa-slicer on PATH
python balance.py
python figure.py
(cd print && sha256sum -c ../results/SHA256SUMS)
```

Parameters for the detent are grouped near the top of `model.py` under "V7 detent".
