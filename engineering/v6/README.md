# File Caddy V6 · Magnet-free bench prototype

**Print [01-Pocket.3mf](print/01-Pocket.3mf) and [02-Click.3mf](print/02-Click.3mf) first.** Together they use about 51 g in the proxy slices. Hold off on the 436 g assembly until sponge fit, file withdrawal, pivot movement and spring action pass the tests below.

[Engineering review](REVIEW.md) · [Claude handoff](CLAUDE_REVIEW.md) · [Motion checks](results/motion.txt) · [Slice and load estimates](results/balance.txt) · [Verification hashes](results/SHA256SUMS)

![Side sections and spring detail](results/section.png)

## What changed

The original files in the repository root remain the four-magnet design. Use only the parts in **engineering/v6/print** together. The new dock, cheek, screw locations and tray seats are a matched set. Retain the 130° roll-over cradle, ten intact sponges, horizontal storage, single color, four M3 × 10 screws and printed pivots. No magnets, print pauses, glue, ballast or rubber feet.

A flexing tongue in the replaceable right cheek carries a tapered follower. It rides on the tray side and drops into one of two shallow conical seats. The closed seat has a gentler ramp. The two seats aim slightly beyond the stops to reduce free play. The existing landing surfaces carry the end loads. Grip the stationary cheek while operating the tray to reduce the net force on the countertop.

## A1 setup and parts

Open each 3MF as geometry in Bambu Studio. Select the A1, actual plate and filament, 0.4 mm nozzle, single color and 100% scale in mm. Keep the supplied orientation. Check the first layer, horizontal socket roofs, handhold bridge and lettering in Preview. Use the same filament for the samples and final parts. PLA is the baseline for dry bench testing. If switching to PETG, repeat the tests before printing the housing. Material and wall settings change spring stiffness.

PrusaSlicer 2.9.2 was used for actual offline test slices. Approximate profile: 0.20 mm layers including first, three perimeters, six top and bottom layers, 15% gyroid, 3 mm brim, no supports, PLA density 1.24 g/cm³. All seven final slices completed without a warning. Generic estimates below include the brim. Time depends strongly on slicer and acceleration settings. **Re-slice locally on the A1 profile.** No A1 machine code or Bambu project presets are embedded.

| File | Approx. PLA | Proxy time | Purpose |
|---|---:|---:|---|
| [01-Pocket](print/01-Pocket.3mf) | 29.49 g | 1 h 43 | One full depth pocket with both lips and end access |
| [02-Click](print/02-Click.3mf) | 21.43 g | 1 h 22 | Five separate pieces on one plate, including Medium spring |
| [10-Tray](print/10-Tray.3mf) | 227.26 g | 11 h 51 | Recessed name on bed |
| [11-Dock](print/11-Dock.3mf) | 181.97 g | 9 h | Fixed left cheek down |
| [12-Cheek-Medium](print/12-Cheek-Medium.3mf) | 27.24 g | 1 h 29 | First choice after fit tests |
| [12-Cheek-Light](print/12-Cheek-Light.3mf) | 27.24 g | 1 h 29 | Alternative if Medium binds or lifts cabinet |
| [12-Cheek-Firm](print/12-Cheek-Firm.3mf) | 27.24 g | 1 h 29 | Alternative only if Medium releases during normal pulls |

Print only **one** full cheek initially. Keep clearances free of brim. Remove any strings and inspect the tongue slot before flexing. A thick brim inside the tongue slot or across the pivot makes the test invalid.

## Bench test sequence

1. Measure several uncompressed foam samples and record the shape, widest edge, thickness and insertion depth. Start with a sacrificial intact sponge. Seat it under both lips. Try a gloved swap with neighboring fingers restricted. The single pocket cannot reproduce the whole array. Check later with all adjacent pockets full.
2. Use bench-only dummy files or retired instruments handled appropriately. Test the usual quantity in both lengths. Measure exposed height to the tallest point, lateral overhang and pull force. Test the center and ends. Rotate the loaded pocket through horizontal and back repeatedly, checking for migration and foam tearing. Never use the hood to force an instrument into place.
3. On the click plate the tall narrow block is a crop of the tray. Its broad side carries the socket and both seats. The U-slot piece carries the axle and spring. Place it axle up. Fit the 1.0 mm washer over the axle and lower the block socket onto it. The two thin rings are temporary spacing gauges. Use only one at a time. Keep the faces parallel with light pressure. Align the larger seat over the follower, then rotate toward the smaller seat through the shorter arc. The test block has no hard stops. Seat centers are about 139° apart, slightly beyond the 130° working sweep. Repeat with the 0.6 mm washer to simulate tighter clearance. Never force the tongue. Reject cracking, whitening, permanent set, gouging or unreliable return. This coupon tests feel and fit, not cabinet balance.
4. The separate rectangular strip has four pilot holes, Ø2.5, 2.6, 2.7 and 2.8 mm in order from the smallest end. Check with a gauge if orientation is lost. Test the intended screw at 7 mm engagement using a 3 mm spacer or equivalent. Production holes are Ø2.6. Stop if the stock splits or the screw strips. Do not use a power driver.
5. On the full build, place the tray socket on the left axle with the branded face forward and opening pocket up. Align the right axle and spring on the opposite side. Hand-seat the cheek before tightening all four screws evenly. Stop if screws are needed to force the cheek into place. Check the stop fit, bearing motion and axial play empty. Test on the actual bare counter with one hand. Check the pocket at the end of the swing for finger pinch. Release the pocket before fingers approach the base.
6. Repeat with representative full, partially depleted and asymmetric loads. Pull pink files and load rotary files at the normal angle. Reject any unwanted movement, tip, scrape, file contact or lost sponge. Log peak forces and repeat after at least 100 full cycles as an initial wear screen. This is not a fatigue qualification. If the cabinet slides, stronger spring preload can make it worse.

## Reproduce

Run in this folder with Python 3.12. Verify the archived hashes before rebuilding because timestamps and mesh ordering can change. The original comparison script reads the unchanged root cad and print folders. The local version of model.py uses Matplotlib's bundled DejaVu Sans Bold.

```sh
sha256sum -c results/SHA256SUMS
python -m pip install -r requirements.txt
python original.py
python magnets.py
python build.py
python verify.py
python figure.py
SLICER=prusa-slicer bash slice.sh
python balance.py
```

The slice script writes temporary generic G-code and logs under tmp. Never send that G-code to the A1. The slicer profile is a partial override of PrusaSlicer defaults. The analysis script expects its absolute-E output. Logs and numerical results for this build are in results.

This is a mechanical prototype. Horizontal retention, glove access, disinfectant compatibility and clinical processing remain unvalidated. Enclosure alone does not maintain sterility.
