# File Caddy V11

A 142.8 mm wide, three-piece rotating cabinet for ten triangular endodontic sponges. Two columns hold 21 mm and 25 mm instruments. The tray rotates 130° toward the operator and the handles lean 40° forward. The recessed name, printed pins, spring tongues and thumb rest are integral.

[Engineering report](REPORT.md) · [Claude review request](CLAUDE_HANDOFF.md) · [V10](../v10/README.md)

| Working position | Closed |
|---|---|
| ![V11 open](results/open.jpg) | ![V11 closed](results/closed.jpg) |

**Measure before printing the tray.** V11 assumes 48 mm across the broad edge, 53 mm perpendicular from that edge to the point, and 20 mm uncompressed thickness. The photo establishes neither the perpendicular height nor the thickness. If 53 mm is the sloped side of a symmetric 48 mm triangle, the height would be only 47.25 mm. That leaves 5.75 mm of extra depth. Check real loaded projection from the plastic rim including any proud foam. The limit is 23 mm.

![Sponge dimensions](results/dimensions.png)

## Print once

After review and dimensional confirmation, use these mesh-only 3MFs. Keep all pieces from V11. Assembly requires a tray, a dock, one removable right cheek and four M3 × 10 mm socket-head screws. No coupon, glue, ballast, magnets, rubber feet or additional pivot hardware.

| Print order | PLA proxy | Time proxy |
|---|---:|---:|
| [All-Three-Cheeks.3mf](plates/All-Three-Cheeks.3mf) | 81.92 g | 4 h 27 min |
| [11-Dock.3mf](print/11-Dock.3mf) | 164.82 g | 8 h 33 min |
| [10-Tray.3mf](print/10-Tray.3mf) | 236.99 g | 12 h 28 min |

Keep the combined layout. With +Y toward the rear, Standard is front left, Light rear left, Firm rotated on the right. Mark the positions before removing them. Install Standard first. Store the other two as alternatives. If importing individually, use [Standard](print/12-Cheek-Standard.3mf), [Light](print/12-Cheek-Light.3mf) or [Firm](print/12-Cheek-Firm.3mf) instead of the combined plate. Standard alone uses 27.33 g and about 89 min.

### A1 preview

- Smooth plate, one PLA, 0.4 mm nozzle, 0.20 mm initial and subsequent layers, three walls, six top and bottom layers, 15% gyroid. No brim, supports, adaptive layers or ironing. Use the spool's PLA profile. Keep supplied poses at 100%. Do not auto-orient. Slice on your machine.
- Print cheeks by layer with cooling slowdown enabled. For the combined plate check a 10 s slowdown target and 10 mm/s minimum speed. Inspect the open U slots, thrust lands at 3.4 mm and follower tips at 5.4/5.8/6.0 mm for Light/Standard/Firm. Keep seams off contact faces.
- Dock left side down, 139.79 mm print height. Check the left tongue, pin, hood, thumb rest, first layer and all four pilots.
- Tray lettering down, 55.4 mm print height. Inspect stencil ties, layer five lettering roof, both cam grooves and socket roofs, the finger pocket and all ten pairs of retention lips. The proxies used PrusaSlicer 2.9.2. Bambu Studio toolpaths remain unverified.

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
python dimensions.py
python render.py
mkdir -p tmp/rebuild
(cd tmp/rebuild && python ../../build.py)
~~~

ZIP timestamps may differ on regeneration. Verify the geometry directly. The release uses default parameters without FC_UP or FC_AP overrides. Several checks and mounting features are dimension-specific.
