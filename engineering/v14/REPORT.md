# File Caddy V14 engineering review

V14 changes the tray only. The [V13 parent](../v13/README.md) is preserved. All dimensions below are millimeters. The controls are the five individual 3MF meshes plus one optional three-cheek arrangement.

## Pocket decision

| Feature | V13 | V14 |
|---|---:|---:|
| Rim to floor | 50.5 | 51.5 |
| Floor away from lettering | 4.9 | 3.9 |
| Grip crest depths | 7, 15 | 9, 17 |
| Width × thickness | 47.5 × 19.5 | 47.5 × 19.5 |
| Opposed rib gap | 18.1 | 18.1 |
| Top throat | 16.5 | 16.5 |
| Maximum center projection in curved case | 23.0 | 22.0 |

The extra millimeter buys a millimeter of loading reserve. Dropping both ribs by two millimeters gains one millimeter of upper rib engagement relative to a short seated sponge. The 39.5 mm rib length, 0.7 projection, 45° catch and 1.3 mm insertion ramp run remain unchanged.

### Test the assumption

The [separate shape audit](results/audit.txt) keeps a 48 mm straight span, 53 mm equal sides and nominal 20 mm thickness. The straight height is √(53² − 24²) = 47.255 mm. The circular sector has a 53 mm central radius. A sharp, fully seated sponge therefore ranges from 4.245 low at the edges to 1.5 proud at the crown. A 20.5 mm exposed file on that crown reaches 22.0 mm, leaving 1.0 mm before the 23 mm design limit. In the seeded 60-file example, maximum curved projection was 21.52. The smallest modeled depth reserve at the shaft tip was 4.15 for a straight triangle.

A 3 mm flat across the tip removes about 2.95 mm of height if it truncates the assumed triangle. With another 1 mm of compression, the straight top sits 8.20 mm low, leaving 0.80 mm of upper crest engagement at center. A 5 mm flat with the same compression misses that crest by 1.17 mm. The lower rib still crosses the foam. A deeply seated sponge can hinder a gloved swap. If 48 mm follows the arc, the chord becomes 46.38 mm, leaving 1.12 mm of lateral play before accounting for friction. The ribs provide friction but no positive lateral stop.

The [fit script](results/fit.txt) checks the exported geometry, screws and an illustrative fitted foam shape. It scales foam to fill the well and permits 85.926 mm³ of overlap per pocket with the grip ribs. The separate audit above uses unscaled profiles. Neither calculation measures extraction force, foam deformation, local buckling or glove access. Real sponge thickness, point shape and crown remain unmeasured. Check the highest loaded file from the rim, particularly the front pink row.

## Export checks

All individual files are watertight, single-body and within 0.0001 mm³ of the regenerated geometry on this system. Independent rays and vertex checks confirmed ten 51.5 mm depths and forty rib crests. The dock, all three individual cheeks and the combined plate match V13 byte for byte. [Subtraction against V13](results/compare.txt) found 0.0699 mm³ total difference outside the pocket changes, confined to the 0.8 mm recessed name. The nominal outside shape and mechanism are unchanged. The lowest 5.5 mm screw head has 1.15 mm counter clearance.

## Mechanism

The [supplemental sweep](results/stress.txt) covers 390 tilt and socket-relief poses and 36 assembly samples at 60° and 75°. All cleared. At hanging stops of −0.1605° and 130.0825°, the closed 23 mm envelope gap was 1.897 and open counter gap 5.010. Play changes the stop angles. Forced nominal endpoints can overlap. [Tilted endpoints](results/check_edges.txt) include cases with a single unloaded follower. Centered Standard is the starting cheek. Light can have nearly zero right preload when centered at the true closed stop. Keep closed during storage to limit sustained deflection.

The [main sweep](results/verify.txt) checked 18 bearing and axial positions at 258 angles each, from 0.5° through 129°. No rigid interpenetration was detected in these 4,644 poses. The smallest sampled gap to the 23 mm envelope was 1.59 mm. Allow about 160 mm operating depth plus hand room. This sampling excludes intentionally flexible follower volumes, checked separately by finding the axial deflection needed to clear the cam.

Standard deflections at 0°, closed crest, open crest and 130° were 0.423, 0.793, 1.487 and 1.079 mm respectively. The [layer approximation](results/layered.txt) differed from ideal by up to 0.034 mm in two phases. Actual seam placement, rounding, pin distortion and friction are unmodeled. Nominal beam strain at the crest is 0.31% and can reach 0.41% when forced against one cheek. Those averages exclude root notch effects and cannot establish PLA fatigue life.

## Print checks

The [tray path measurements](results/ribs_slice.txt) from both perimeter generators found a 3.8 mm floor at the sampled centers, 51.6 mm depth, 16.50 mm lip gap and 18.21 mm minimum gap at both rib pairs in all ten wells. These estimates subtract nominal extrusion width from opposing centerline distances. Actual bead width can vary. The nominal 20 mm sponge would have about 1.79 mm of squeeze at the ribs. At 18.5 mm only 0.29 remains.

[Ten individual slices](results/slices.txt) plus [two Classic slices](results/classic.txt) produced zero warnings in PrusaSlicer 2.9.2. Runs with supports enabled were comparisons only. Use no supports or brim. [Path inspection](results/paths.txt) found one significant first-layer region per individual part, a longest 10.58 mm layer-five bridge move and the tiny follower loops at the expected heights. Preview all three actual jobs in Bambu Studio, especially lettering, slots, contact surfaces and cooling. The slicer comparison cannot validate adhesion, thermal behavior or A1-specific paths.

| Plate | Proxy PLA | Time |
|---|---:|---:|
| Combined cheeks | 81.92 g | 4 h 27 min |
| Dock | 164.82 g | 8 h 33 min |
| Tray | 240.80 g | 12 h 48 min |
| All plates | 487.54 g | 25 h 48 min |

## Force estimates and remaining risks

The [force model](results/forces.txt) uses extrusion-weighted mass and center of gravity. The Standard build uses about 433 g of PLA. With 30 g of distributed contents, modulus 3 GPa, cam friction 0.30 and 2 N·mm of pivot drag, opening and closing are about 0.61 N and 0.92 N using angle-dependent arms. The fixed-arm approximation gives 0.60 N and 0.93 N. Pink withdrawal starts moving the tray at 1.24 N and releases it at 1.44 N. Rotary insertion releases it at 2.01 N.

The combined screen covers 1,152 sensitivity cases per cheek, 3,456 total. Standard's minimum ideal lift margin is 1.36. Axial pulling may slide the cabinet at only 0.90 N with a slick counter (friction 0.15), or 1.36 N at 0.25. Brace the thumb rest. The spare cheeks cannot correct foam fit or inadequate friction. Actual forces, balance with a particular load, gloved swaps, spring relaxation, pin binding and one-handed operation require testing.

Use the [print guide](PRINT.md) for the prototype. With a single tray attempt, the highest-value check is still the real loaded sponge. If the foam cannot sit under both lips or loaded projection exceeds 23 mm, pause before printing. Cleaning, disinfection and clinical use have not been validated.
