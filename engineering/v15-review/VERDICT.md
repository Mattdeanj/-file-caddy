# File Caddy V15 · Claude's independent review

Reviewed: branch `codex/file-caddy-v15`, commit `dbb91a0`, `engineering/v15`. Review only, nothing in V15 was changed.
Scripts: `bay.py` (capture, entry and latch angles), `root.py` (post roots). Run from `engineering/v15` with `PYTHONPATH=.`.

## Verdict

**NO-PRINT for V15 as the single, no-second-attempt print. Print V14 (four M3 x 10 screws).**

I found no geometric error in V15. Everything ChatGPT reported reproduces. The reason is risk, not a mistake:
the bayonet replaces a clamped joint that is almost certain to work with a sliding fit whose whole tolerance
budget is 0.25 mm, printed as the last 5.8 mm of an 8.5 hour part, and the V15 dock has no screw holes to fall
back on. My estimate is 70 to 85% that V15 assembles first time as printed, about 90 to 95% after hand-fitting,
against about 99% for the screwed joint. Screws buy that margin for four fasteners.

V15 becomes a reasonable one-shot print with three small changes (last section). Without them, hold.

## What I reproduced

| Item | ChatGPT | Mine |
|---|---|---|
| File hashes (5 parts + cheek plate) | OK | OK |
| Tray vs V14 | identical | byte-identical (`cmp`) |
| Rebuild from `model.py` vs supplied 3MFs | 0.0 mm3 | volumes and bounds equal for all five |
| Head capture at lock | 17.5 mm2 per head, 1.25 mm overlap | 17.6 mm2, 1.25 mm |
| Latch contact on reverse twist | 0.4 mm gap, about 0.45 deg | 0.40 mm, 0.41 deg |
| Slices, dock and Standard cheek | 0 warnings | 0 warnings, 165.06 g / 25.94 g |
| Forces at 0 / 0.25 / 0.4 mm cheek pull-out | 0.611 / 0.564 / 0.536 N open | same model as V14, which I reproduced to the third decimal |

## The 16 degree assembly turn (fine)

- Entry is forgiving. All three heads clear the plate edges from 14 deg upward (gaps at 16 deg: 5.0, 2.2, 2.1 mm), so the start angle can be anywhere from 14 to 20 deg.
- The necks enter their slot mouths one after another, at about 11 deg (rear low post), 9 deg (front low post) and 5.5 deg (top post). That is a good order for feeling the way in.
- Over-rotation is stopped by the slot ends at 0.18 deg. The closing stop on the cheek pushes in the locking direction, so normal use drives the cheek home, not out.
- Slot mouths are square, with no lead-in.

## Tolerances (the main risk)

Each neck is 4.70 mm in a 5.20 mm slot: 0.25 mm per side. The underhead is a 45 deg cone that starts exactly at
the outer face of a 3.00 mm plate on a 3.00 mm neck, so the same 0.25 mm is also the only axial allowance.
Four things spend it:

| Term | Typical |
|---|---|
| Neck prints oversize (small island at the top of a 145 mm print) | 0.05 to 0.15 |
| Slot prints narrow, plus first-layer spread on the face the cone seats on | 0.05 to 0.15 |
| Plate thickness / post height error | 0.05 |
| Post-to-slot position error after best-fit shift | 0.05 to 0.10 |

Worst case sum 0.30 to 0.45 mm against 0.25 available. Root-sum-square about 0.16 mm.

The three posts bear at -104, -42 and +40 deg from the pivot. The cheek can shift to absorb two radial errors,
not three. The leftover is e2 - 1.70 e1 - 1.52 e3, and the joint turns freely only while that is below 4.21 x
the real clearance. With 0.06 mm position scatter and 0.05% scale difference the leftover has a standard deviation of
about 0.165 mm. At 0.075 mm real clearance that is a 6% chance of binding; at 0.03 mm it is about 45%.
A bind shows up as the cheek stopping near 5 deg with the top post not captured.

A bind is fixable: the slots are open-ended and can be eased with a knife or needle file, and there are three cheeks.
A loose result cannot be tightened.

## Posts

- Roots: all three necks stand fully on solid dock material (front low post has 1.0 mm of body beyond the neck; the top post stands on the old screw boss with 2.25 mm margin). The keeper is fully supported.
- Section: 17.35 mm2, printed solid. Loaded across the layers. At 20 MPa interlayer strength: about 280 N in tension and about 200 N.mm in bending per post. Service loads are 1 to 2 N from the springs, about 4 N if the cabinet is lifted by the cheek, and roughly 10 to 13 N shear on one post if the tray is slammed shut. Static strength is not the problem.
- The roots are sharp (no fillet), and the last 15 layers of the dock are four islands only: 166 mm of path per layer, 3 to 4 s per layer before the slicer slows down. This is where a soft or leaning neck would come from. If a post fails, the dock is scrap.

## Latch

- Beam 39.2 x 2.2 x 3.0 mm, 1.67 mm lift, 0.36% strain, 0.5 to 0.8 N. Unloaded when latched (0.4 mm gap), so creep and fatigue are not a concern.
- Engagement 1.75 mm. Reverse torque puts the beam in compression with the tooth pulled deeper, so it is self-engaging. Largest unlocking torque in use is about 17 N.mm when the tray leaves the closed detent: 0.3 N on the tooth against at least 13 N to buckle the beam.
- The tooth is 4 mm above the counter inside the base window, so it cannot be pressed by accident while the cabinet stands.
- If the latch has not sprung back, capture is lost quickly: top head free at 6 deg reverse, front at 10 deg, rear at 13 deg. Seat friction then holds by only a factor of about 2. The "tab has returned" check in PRINT.md is essential.

## Spring preload and play

Nothing clamps the cheek, and both springs push it outward, so it will always sit at the 0.25 mm take-up (more if the slots print wide).
That is the normal state, not a worst case. Effect: opening 0.61 to 0.56 N, closing 0.92 to 0.87 N, pink start 1.24 to 1.17 N.
At 0.4 mm it equals the Light cheek. The Firm cheek (+0.2 mm) about cancels it, so this is tolerable.
The right pivot also gains up to 0.25 mm of float on top of the 0.3 mm bearing clearance. ChatGPT's 0.2 mm offset sweeps were clean and the 23 mm envelope keeps at least 1.59 mm.

## Changes that would make V15 a sound one-shot print (not made)

1. Keep two of V14's screw pilot holes in the V15 dock and cheek as a fallback, for example the (41, -53.3) hole and the top boss. Costs nothing if the bayonet works.
2. Widen the slots to 0.35 mm per side, add a 0.4 mm chamfer to the slot edges on the outer face and a flared mouth, and put a 0.5 mm fillet at each neck root.
3. In PRINT.md, require a minimum layer time of 8 to 10 s for the last 6 mm of the dock.

## Still unmeasured (unchanged from V14)

Real sponge size, file pull force, counter friction, Bambu Studio toolpaths.
