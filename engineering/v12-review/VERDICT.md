# Independent review of V12 (codex/file-caddy-v12, 6420ed2)

Reviewer: Claude. Review only; no geometry changed. Nothing has been printed or measured. All numbers are CAD, slicer or calculation.

## Verdict: do not print V12 yet

The mechanism is sound and I reproduced it. The hold is about one number: **the height of the sponge from its point to the middle of its broad edge.** V12 assumes that edge is straight (47.25 mm). The product photos in this project show a curved broad edge. If the curve is an arc struck from the point, which is what a 53 mm "side" on a fan-shaped sponge suggests, the middle is 53 mm high and stands 5.75 mm proud of the V12 rim, exactly where the files go.

One ruler measurement decides it:

| Point to middle of broad edge | Action |
|---|---|
| 45 to 49.5 mm | print V12 |
| 51 to 55 mm | V11's 53 mm depth is the right one; print the V11 set, not V12 |
| anything else, or thickness not 19 to 21 mm | resize before printing |

## Why a proud crown matters (numbers)

- Straight triangle, 48 chord, 53 sides: height 47.25 mm (ChatGPT's figure, correct).
- Sector of radius 53 with a 48 mm chord: crown 53.0 mm, edges 47.25 mm, rise 5.75 mm, arc length 49.8 mm.
- If the 48 mm was measured along the arc: chord 46.4 mm, rise 5.34 mm.
- ChatGPT's own loading model exposes 17.5 to 20.5 mm of each file above the foam. On a crown 5.75 mm proud that is 23.3 to 26.3 mm above the rim. The handle budget is 23 mm and the hood is 1.58 to 1.90 mm beyond it, so the tallest files would strike the hood on closing. The budget holds only if the rise is 2.5 mm or less.
- The errors are not symmetric. A pocket 5.75 mm too deep lets the sponge sit low and lift that far before the lips catch it. A pocket 5.75 mm too shallow leaves foam above the lips and files into the hood. With one print, too deep is the safer mistake.
- Blunt point: each 1 mm of flat at the tip lowers the sponge 0.98 mm. A 6 mm flat drops it 5.9 mm below the lips.

## Pocket findings on the exported tray (my own sections)

- Floor at 3.145 mm, rim at 50.4 mm, depth 47.255 mm, well 47.5 x 19.5 mm, throat 16.5 mm from 49.5 mm up. Matches ChatGPT.
- **The end walls of each well are cut away by the finger scoops for the top 16 mm, leaving 2.75 mm stubs.** Free width through the pocket centre is 70.25 mm from bed Z 45 upward. A triangular sponge touches the end walls only at its two top corners, which is where the walls are missing. Sideways location therefore relies on two foam corners on stubs plus the 0.25 mm per face squeeze. With the earlier full-width sponge this did not matter. Not a reason to hold, but new with the triangle and not mentioned in the report.
- The sponge is carried by its point on a flat floor. Seating depth under repeated file insertion depends on how the foam point crushes. Unknown.
- Usable broad edge: a 21 mm file buried 14.5 mm needs to be within 16.6 mm of centre, a 25 mm file buried 18.5 mm within 14.6 mm. Outside that the tip leaves the sloping side into the empty corner of the well. Harmless, but only the middle 29 to 33 mm of the 48 mm edge takes full-depth files. ChatGPT's six files at 5 mm pitch fit.

## Mechanism: reproduced

| Check | ChatGPT | Mine |
|---|---|---|
| Five part hashes and plate hash | listed | all OK |
| Meshes vs CAD rebuilt here | 0.0000 mm3 | dock, cheeks 0.0000; tray 0.0699 (lettering font) |
| Sweep 18 cases x 258 poses | no overlap | no overlap, 18 of 18 |
| Stops | -0.161 / 130.083 deg | same |
| Follower deflection Standard | 0.42 / 0.79 / 1.49 / 1.08 | same |
| stress, check_edges, fit | PASS | identical |
| Axial contact under tilt (my tilt.py) | | always on the thrust land, 0.47 to 0.50 mm travel |
| Slices, no brim, no supports | 0 warnings | 0 warnings (PrusaSlicer 2.7.2) |
| Forces | 0.61 open, 0.93 close, 1.22 pink start | same |

Not reproduced: Bambu Studio paths, renders, the Classic-walls runs, floor_check.py.

## What got worse from V10 (narrower, lighter cabinet)

- Printed mass 405 g (was 422). Slides at 0.64 N on a counter with friction 0.15, 1.07 N at 0.25.
- Nominal opening pull rose to 0.61 N (was 0.52) because gravity now holds the closed tray with 17.7 N.mm (was 12.7). On a slick counter the opening pull roughly equals the slide limit, so the thumb rest is now needed, not optional. Worst case thumb reaction 0.43 N (was 0.09).
- Closing margin (front lifts before the tray clicks shut) fell to 1.26 to 1.28 (was 1.36). Still the thinnest margin in the design.
- Lowest screw head clears the counter by 1.15 mm. No washers, no oversized heads.

## Ranked risks for a single print

1. Crown height wrong (above). Free to check.
2. Thickness not 20 mm. It was chosen, not measured. The lips need 16.5 < thickness; the squeeze is only 0.5 mm.
3. Files grip the foam harder than about 0.6 to 1.0 N: cabinet slides (lighter now).
4. Sponge shifts sideways or sinks on its point (pocket findings).
5. Bambu Studio paths at follower tips, slots, lettering. Unverified by anyone.
6. Closing margin 1.26; left tongue integral; spring root local strain about 0.5 to 0.75%.
7. Cheek swap tunes feel by about 10% only. It cannot fix items 1 to 4.

## Keep / change

Keep everything mechanical. Printing the three cheeks on one plate is a good addition.

Smallest correction, only if the measurement cannot be made: set the pocket depth to about 50.5 mm. Then a straight edge sits 3.25 mm low and a full arc stands 2.5 mm proud, and both stay inside the handle budget. That changes tray height and registration, so it is a new version, not an edit.
