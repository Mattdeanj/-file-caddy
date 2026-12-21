# File Caddy V12

A 142.8 mm wide, three-piece rotating cabinet for ten triangular endodontic sponges. Two columns hold 21 mm and 25 mm instruments. The tray rotates 130° toward the operator and the handles lean 40° forward. The recessed name, printed pins, spring tongues and thumb rest are integral.

[Engineering report](REPORT.md) · [Claude review request](CLAUDE_HANDOFF.md) · [V11](../v11/README.md)

| Working position | Closed |
|---|---|
| ![V12 open](results/open.jpg) | ![V12 closed](results/closed.jpg) |

**V12 uses the 53 mm sloping side.** With equal sides and a straight 48 mm span, the perpendicular depth is 47.25 mm. Thickness is 20 mm. Before committing to the tray, check the real point-to-edge height at the middle and the edges. A curved crown can stand proud. Measure the loaded file from the plastic rim, counting proud foam toward the 23 mm projection limit.

![Sponge dimensions](results/dimensions.png)

## Print once

After review and dimensional confirmation, use these mesh-only 3MFs. Keep all pieces from V12. Assembly requires a tray, a dock, one removable right cheek and four M3 × 10 mm socket-head screws. No coupon, glue, ballast, magnets, rubber feet or additional pivot hardware.

| Print order | PLA proxy | Time proxy |
|---|---:|---:|
| [All-Three-Cheeks.3mf](plates/All-Three-Cheeks.3mf) | 78.50 g | 4 h 17 min |
| [11-Dock.3mf](print/11-Dock.3mf) | 156.50 g | 7 h 53 min |
| [10-Tray.3mf](print/10-Tray.3mf) | 222.30 g | 11 h 46 min |

Keep the combined layout. With +Y toward the rear, Standard is front left, Light rear left, Firm rotated on the right. Mark the positions before removing them. Install Standard first. Store the other two as alternatives. If importing individually, use [Standard](print/12-Cheek-Standard.3mf), [Light](print/12-Cheek-Light.3mf) or [Firm](print/12-Cheek-Firm.3mf) instead of the combined plate. Standard alone uses 26.18 g and about 86 min.

### A1 preview

- Smooth plate, one PLA, 0.4 mm nozzle, 0.20 mm initial and subsequent layers, three walls, six top and bottom layers, 15% gyroid. No brim, supports, adaptive layers or ironing. Use the spool's PLA profile. Keep supplied poses at 100%. Do not auto-orient. Slice on your machine.
- Print cheeks by layer with cooling slowdown enabled. For the combined plate check a 10 s slowdown target and 10 mm/s minimum speed. Inspect the open U slots, thrust lands at 3.4 mm and follower tips at 5.4/5.8/6.0 mm for Light/Standard/Firm. Keep seams off contact faces.
- Dock left side down, 139.79 mm print height. Check the left tongue, pin, hood, thumb rest, first layer and all four pilots.
- Tray lettering down, 50.4 mm print height. Inspect stencil ties, layer five lettering roof, both cam grooves and socket roofs, the finger pocket and all ten pairs of retention lips. The proxies used PrusaSlicer 2.9.2. Bambu Studio toolpaths remain unverified.

### Assemble and use

Lay the dock on its left outside face. Fit the tray to the left axle about 60–75° open with the followers in the free region. Fit the Standard right cheek and hand-start the screws without washers. Snug gradually in a cross pattern. Stop if a pilot strips or the tray binds. Confirm both hard stops before loading.

Load 21 mm on the left and 25 mm on the right. Front to rear use 06 pink, 08 gray, 10 purple, 15 white and rotary. Dip the point of each triangular sponge into its well and seat the broad edge under both lips. Brace the fixed ridge with your thumb and pull the recess forward. Lift the front lip to close. Store closed to reduce sustained spring strain.

This is an unprinted mechanical prototype. Bench-test with dummy instruments. Check foam retention, glove access, rocking, slide, seating, relaxation and closure before relying on it. Cleaning, disinfection and clinical suitability are unvalidated.

## Reproduce

Use Python 3.12, DejaVu Sans and PrusaSlicer 2.9.2. Set SLICER to its executable if needed. Blender 4.3 is only needed for studio illustrations. Start in a clean copy of this folder. Check hashes before rebuilding.

~~~sh
set -e
python -m pip install -r requirements.txt
(cd print && sha256sum -c ../results/SHA256SUMS)
sha256sum -c results/plate.sha256
python verify.py
python stress.py
python check_edges.py
python fit.py
python layered.py
bash slice.sh
python paths_check.py
python forces.py
# Regenerates the optional plate from the five-file release
bash classic.sh
python floor_check.py
python dimensions.py
python render.py
mkdir -p tmp/rebuild
(cd tmp/rebuild && python ../../build.py)
~~~

ZIP timestamps may differ on regeneration. Verify the geometry directly. The release uses default parameters without FC_UP or FC_AP overrides. Several checks and mounting features are dimension-specific.
