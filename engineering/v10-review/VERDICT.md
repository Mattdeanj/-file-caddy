# Independent review of V10 (codex/file-caddy-v10, c7fb6ae) against V9

Reviewer: Claude. Read-only review; no V11 built. Nothing has been printed or measured by anyone, so every number here is CAD, slicer or calculation.

## Verdict

**V10 is better than V9. Print V10, not V9. GO, on one condition: measure one real sponge first and confirm it is within about 1 mm of 53 x 48 x 20 mm.** Before that measurement it is NO-GO, for the same reason V9 was: a wrong pocket scraps the 12 hour tray and no review can detect it.

I am not holding for file pull force or counter friction. They matter most to whether the product works, but under a no-test-print rule the only way to learn them is this print.

## What I reproduced

| Check | ChatGPT | Mine |
|---|---|---|
| Five SHA-256 hashes | listed | all OK |
| Meshes vs CAD rebuilt here | 0.0000 mm3 | dock and three cheeks 0.0000; tray 0.0699 mm3, all inside the lettering (different installed font build) |
| V10 tray vs V9 tray | lettering only | 57.97 mm3 difference, all within the lettering, first 0.8 mm |
| Sweep, 18 cases x 258 poses | no overlap | no overlap; file identical to theirs |
| Stops (hanging) | -0.161 / 130.083 deg | same |
| Follower deflection, Standard | 0.42 / 0.79 / 1.49 / 1.08 mm | same |
| stress.py, check_edges.py | PASS | identical output |
| forces.py incl. 3 x 768 cases | see report | identical to the last digit shown (mass 230.2 vs 230.1 g) |
| Slices, no brim, no supports | 0 warnings, PrusaSlicer 2.9.2 | 0 warnings, PrusaSlicer 2.7.2; supports at 40 deg add 0.00 g to the dock |

Not reproduced: Bambu Studio toolpaths (neither of us can run it), the Blender renders, `paths_check.py` figures.

## 1. Thrust lands: real fix, no new problem found

My own check (`tilt.py`, `tilt.txt`), separate from ChatGPT's scripts: tilt the tray inside its bearing play, slide it sideways until first contact, and record where the contact is.

- V9: contact is on the broad side wall at 23 to 74 mm from the axle, after 0.34 to 0.50 mm of travel. ChatGPT's claim is correct, and it was my miss. Even untilted, V9's axial stop was the whole flat wall.
- V10: contact is always on the land, inside 6.35 mm radius, after 0.48 to 0.50 mm. The broad walls keep at least 0.12 mm clear at the lip corners in the worst tilt.

What it is worth: a 0.3 N sideways push at friction 0.3 costs about 6 N.mm of drag in V9 (a fifth of the opening torque) and about 0.5 N.mm in V10. Useful, not dramatic. The bearing play itself limits tilt to about 0.20 to 0.23 degrees (sockets bind at 0.24), so the 0.20 degree test is close to the true limit.

Checked and fine: land 0.58 mm from the tongue slot; land bears on a ring at least 1.0 mm wide outside the socket chamfer at full radial play; land tops at 3.4 mm, a layer boundary; pin engagement unchanged; no overhang. Cost: 0.8 mm width and a visible 0.9 mm side seam.

## 2. Thumb rest: keep, modest value

- Printable: zero faces steeper than 45 degrees in the print pose; supports add nothing.
- Geometry: forward-facing wall 5 mm tall at 37 mm behind the axle, 5.4 mm behind the hood edge, about 44 mm from the finger pocket. Adds 1.7 mm height.
- It does something the bare hood cannot: the hood top there slopes about 38 degrees down to the rear, so a thumb pushing rearward would slide off.
- The gesture is a spread (thumb pushes away, finger pulls toward you), not a pinch. That is weaker than a pinch but the required reaction is only about 0.1 N. Untested with gloves.
- It helps opening only. It does nothing for file extraction or closing.

## 3. Followers and cheeks: correct, but the adjustment range is small

- 2.4 / 2.8 / 3.0 mm put the tips at 5.4 / 5.8 / 6.0 mm above the bed. V9's Firm (5.7 mm) was not on a layer; good catch.
- Follower cone 4.2 mm at the base, 1.0 mm at the tip. Strain 0.31% nominal crest, 0.41% hard over, about 0.45% for Firm hard over. Acceptable for PLA.
- **Self-centring.** My V9 table assumed the tray centres between the springs. Pin friction (about 0.7 N) exceeds the 0.3 N imbalance, so it may not. ChatGPT is right that Light can leave the right follower at zero at the closed stop. The total holding torque does not fall, because the springs are linear and the sum of deflections is fixed while both touch.
- **Limit of the tuning part (applies to V9 too):** swapping cheeks moves the opening pull only 0.45 / 0.52 / 0.56 N and the pink hold 1.05 / 1.17 / 1.23 N. That is plus or minus 10%. The uncertainty band from modulus and friction alone is plus or minus 50% (0.26 to 0.80 N). The cheeks cannot rescue a click that is badly off.

## 4 and 5. Combined effects and the 2,304 cases

The screen is sound and more conservative than mine (separate springs, outer-edge file, two-level factors). Its low end for an outer pink file, 0.51 N, is believable and below my 0.80 N. Gaps:

1. Pin drag is a fixed 0 or 5 N.mm. It should scale with pin load: 0.3 x 2.6 N x 4 mm is about 3 N.mm from weight, more with a hand on the tray. Inside the band, but not independent of load.
2. Modulus, friction and reach are two-level only. No distribution, so the "margin" numbers are ranges, as the report says.
3. First motion is taken at 130.00 degrees, not the 130.08 stop. Negligible.
4. No case for the right cheek shifted in its 3.4 mm screw holes (about 0.2 mm, which moves the closed stop about 0.16 degrees). I estimate under 0.04 mm of preload. Negligible.
5. Closing margin 1.36 at worst (front lifts before the tray clicks shut). Same as V9. The thinnest margin in the design.

No error found that changes a conclusion.

## 6 and 7. Printability and first-print failure modes, ranked

1. **Sponge does not fit** (unmeasured). Scraps the tray. Free to check.
2. **Files grip the foam harder than about 0.5 to 1 N.** Cabinet slides or tray rocks; needs the second hand. Cannot be fixed within the no-feet, no-ballast rules.
3. **Bambu Studio toolpaths differ from PrusaSlicer** at the 1.0 mm follower tips, 1.6 mm tongue slots and stencil ties. Check the preview before printing.
4. **Click too weak or too strong** beyond what a cheek swap corrects (see section 3). Gravity still holds both positions.
5. **Left tongue prints badly.** It is part of the 8 hour dock.
6. **Front lifts on closing** if the pivot is stiff (margin 1.36).
7. Tray needs a nudge to seat fully. PLA creep if stored open.

## V9 versus V10

| | V9 | V10 | Better |
|---|---|---|---|
| Axial stop | whole side wall, r up to 74 mm | land, r 6.35 mm | V10 |
| Side clearance | 0.5 mm | 0.9 mm | V10 |
| Bracing the cabinet to open | none | thumb rest | V10 |
| Firm follower on a layer | no (5.7) | yes (6.0) | V10 |
| Lettering d/y gap | tight | opened 1.05 mm | V10 |
| Tray, cam, springs, pivot, stops | | unchanged | same |
| Size | 152.0 x 109.9 x 136.3 | 152.8 x 109.9 x 138.1 | V9, trivially |
| PLA | 420 g | 422 g | same |

## Keep / reject / modify

**Keep:** thrust lands and 0.9 mm gap; thumb rest; layer-aligned follower heights; letter spacing; everything inherited from V9.

**Reject:** nothing. No V10 change should be reverted.

**Modify (optional, none blocks printing):**
1. Make the spare cheeks differ by tongue thickness (for example 1.8 and 2.6 mm against 2.2) instead of tip height. Stiffness goes with thickness cubed, so the range grows from plus or minus 10% to roughly minus 45% and plus 65% on that spring, with no loss of contact at the closed stop. Low complexity.
2. State in the README that the tray may sit off-centre and that Light can unload one side. Wording only.
3. A removable left cheek so both springs are replaceable. High complexity; not recommended before a first print.

## Evidence that would change the verdict

- Sponge more than about 1 mm from 53 x 48 x 20 mm, or tallest handle more than 23 mm above the rim: NO-GO until the pockets are resized.
- A Bambu Studio preview showing missing follower tips, fused tongue slots or loose letter islands: NO-GO until fixed.
