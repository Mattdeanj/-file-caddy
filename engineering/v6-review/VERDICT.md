# Independent review of V6 (magnet-free detent)

Reviewer: Claude. Reviewed commit `1fd32a2` on `codex/file-caddy-v6-detent`. Nothing here is a physical measurement. Scripts in this folder are run from `engineering/v6/` (for example `python ../v6-review/detent.py`).

## Verdict in one paragraph

V6 is a better cabinet than the original and a worse catch. Keep the housing changes. Do not print the full assembly with this spring. The detent as drawn gives no holding torque at either stop, is roughly two to three times too stiff once friction is counted, and its force depends on a 1 mm side gap that printing cannot hold. The two coupons are worth printing now because they are cheap and answer the sponge and screw questions regardless.

## What I reproduced

| Claim in V6 | My result | Status |
|---|---|---|
| Seven 3MF files match the hashes | All seven OK | Confirmed |
| Exported meshes match the CAD | Symmetric difference against a fresh rebuild: tray 0.07 mm^3, dock and all three cheeks 0.00 | Confirmed |
| Meshes are valid solids | All watertight, consistent winding, one body each (click plate five) | Confirmed |
| Rigid parts clear through the swing | 0 mm^3 at 1 degree steps with the tray centred and shifted 0.5 mm either way (0.03 mm^3 graze at the right axle flare when hard right) | Confirmed |
| Handle envelope gap 2.02 mm | 2.10 mm at 1 degree steps | Confirmed |
| Stops are hard | 40 mm^3 of overlap at 0.5 degrees past closed, 306 mm^3 at 0.3 degrees past open | Confirmed |
| Slice masses 227.3 / 182.0 / 27.2 g | 227.28 / 181.97 / 27.24 g in PrusaSlicer 2.7.2 with their profile | Confirmed |
| Dock prints without supports | With supports enabled at a 40 degree threshold the slicer adds none to the dock or cheek, 0.33 g to the tray under the handhold roof | Confirmed |
| Original hood collides with off-centre handles | Correct. The original swept envelope was only 3.2 mm either side of each row centre. A sponge is 19.5 mm thick. This was a real error in the original | Confirmed |
| Original right-hand stop is unsupported | Correct. Slicing the original dock body gives a stability warning and 5.7 g of support reaching Z 139.4 | Confirmed |
| Spring rate 3.99 N/mm at 2400 MPa | Same (E b t^3 / 4L^3 with b 6, t 3, L 29). 5.0 to 5.8 N/mm at 3000 to 3500 MPa, which is as likely for PLA printed along the beam | Confirmed, range widened |
| Magnet forces | Within 3 percent of my own figures | Confirmed |

## Where V6 does not work as described

### 1. The detent gives zero holding torque at the stops (high confidence)

`detent.py` finds, for each tray angle, how far the follower must retract to clear the exported tray. The spring pushes the tray sideways until it rests on the left cheek, and in that position:

| Cheek | Free play at closed | Free play at open | Deflection while sliding |
|---|---|---|---|
| Light | 2.75 deg | 1.75 deg | 0.60 mm |
| Medium | 1.75 deg | 1.0 deg | 0.80 mm |
| Firm | 0.5 deg | 0.5 deg | 1.00 mm |

The follower is not touching anything at either stop. The tray is free for the angle shown (1.75 degrees is about 2 mm at the top lip), then the force ramps up linearly and peaks at 6 degrees from closed and 3.5 degrees from open. So the README's statement that the seats "aim slightly beyond the stops to reduce free play" holds only when the tray happens to sit centred, and the spring itself pushes it off centre. V6's own `verify.py` shows this: it asserts zero overlap at both stops with the tray biased left.

Consequence: pulling a pink file with more than about 0.45 N (24.5 N.mm of gravity over 54 N.mm per newton) lifts the tray through the free play before the spring does anything. A magnet holds rigidly up to breakaway; this detent lets the tray rock first.

### 2. Friction roughly doubles the release force, and the closing force exceeds the cabinet's limit (medium-high confidence)

V6's force table is frictionless and says so. With friction the follower climbs a ramp of angle a against tan(a + atan mu), not tan a, and the side thrust drags the tray on the left cheek for the whole stroke. Using V6's own limits (slide 1.14 N, front lifts at 1.80 N on the lip, tip at 2.0 N on the pocket), tray resting on the left cheek:

| Cheek | E 2400, mu 0.20 | E 3000, mu 0.30 | E 3500, mu 0.35 |
|---|---|---|---|
| Light: pull to open / lift to close | 0.90 / 1.56 N | 1.46 / 2.30 N | 1.91 / 2.92 N |
| Medium | 1.20 / 1.96 N | 1.95 / 2.95 N | 2.55 / 3.77 N |
| Firm | 1.50 / 2.36 N | 2.44 / 3.59 N | 3.19 / 4.62 N |
| Drag through the swing (Light to Firm) | 17 to 29 N.mm | 32 to 54 N.mm | 44 to 73 N.mm |

Only the Light cheek in the most favourable case stays under both limits. Gravity peaks at about 30 N.mm, so in the middle and right-hand columns the tray will not fall open or closed by itself. Bracing a thumb on the hood removes the sliding problem when opening. Nothing braces a lift on the lip, so closing is the binding case.

### 3. Force depends on a gap that printing cannot hold (high confidence)

Working deflection is follower height minus side gap: 0.6 to 1.0 mm. The side gap is nominally 1.0 mm in total across a 145 mm tray and a screwed-on cheek. A plausible 0.3 to 0.4 mm error in that stack changes the force by 40 to 65 percent. Three cheeks bracket this, but each is a guess until measured, and the three overlap.

### 4. Things the click coupon does not represent

- The real cheek is a 3 mm plate held by four screws 35 to 60 mm from the spring. It will bow outward under 3 to 6 N. The coupon is a small stiff block. I have not quantified the bow; it is plausibly 0.1 to 0.3 mm, the same order as the working deflection.
- No left-cheek drag, no stops, so neither the free play in finding 1 nor the drag in finding 2 will show.
- Spacing is set by hand pressure on a washer, and that same hand is reacting the spring.

It remains a fair test of whether the tongue survives flexing and whether the click can be felt.

### 5. Smaller points

- The README says to grip the stationary cheek. The tongue sits just below the pivot on that cheek and moves outward up to 1.3 mm. A thumb on it locks the detent.
- The U-slot is a 2.2 mm opening through the cabinet wall about 75 mm long. The cabinet is no longer enclosed there.
- Peak strain if the tray is pushed hard right is about 1.0 percent (Medium). That is acceptable short-term for PLA, and the spring is unloaded at rest, which is good for creep.
- The follower tip is a 1.3 mm flat printed as the last few layers of a cone and it slides across the tray's layer lines. Expect a rough feel and wear that reduces the deflection further.
- The outside screw boss stands about 6.6 mm proud of the back of the hood on one side. It prints, but it is a visible lump.

## Keep, reject, modify

**Keep**

1. Widened handle envelope (plus or minus 8.5 mm at 23 mm projection, 2.1 mm running gap).
2. Right-hand stop moved to the removable cheek, stops narrowed to the 7 mm side zones.
3. Chamfers in place of the lower roundovers, bevelled handhold roof, teardrop socket roofs, flared axle roots.
4. The two coupons and the pilot-hole strip.
5. Removable cheek as the tuning part.
6. The corrected force audit of the original, including resolving the lip lift into components.

**Reject**

1. This spring as dimensioned (3 mm thick, 29 mm long, 0.6 to 1.0 mm working deflection).
2. Printing 10-Tray, 11-Dock and any 12-Cheek before the catch is redesigned, because the seats are cut into the tray.
3. The Firm cheek outright.

**Modify**

1. Make the spring soft with long travel so that tolerance stops mattering: about 2 mm thick and 40 mm long gives roughly 0.55 N/mm, run at 3 mm of deflection for about 1.7 N. A 0.4 mm error is then 13 percent instead of 50 percent. Strain about 0.6 percent.
2. Put a matching tongue in the left cheek, which prints flat on the bed anyway. Two opposed followers centre the tray, cancel the side thrust and remove the wall drag. Their combined deflection depends only on total width, not on where the tray sits.
3. Seat the follower on the ramp at the stop in the worst axial case, so there is preload and no free play.
4. Drop the open-seat ramp from 45 to about 25 to 30 degrees. With friction, 45 degrees behaves like 62.
5. Target, including friction: about 25 N.mm to leave closed and 60 N.mm to leave open, the same as the magnet version.
6. Add a 1 mm raised thrust ring around each socket so any rubbing happens at 7 mm radius.
7. Worth a CAD check before any of this: moving the pivot about 5 mm forward makes gravity hold the tray closed with roughly 14 N.mm and open with roughly 29 N.mm. That is a weak hold, but it needs no spring at all and could let the detent be much lighter.

## Is the detent worth its complexity?

With magnets ruled out, something must hold the tray closed, because gravity gives only 2.5 N.mm there. A printed detent is the right kind of answer. This one needs another iteration before it earns its place.
