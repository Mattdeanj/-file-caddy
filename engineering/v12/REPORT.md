# V12 engineering review

V11 treated the sloping 53 mm dimension as the distance from the point to the mouth. This placed the floor 5.745 mm too deep for a symmetric straight triangle. [model.py](model.py) now calculates the depth as √(53² − 24²) = 47.25463 mm from a 48 mm chord. The 20 mm thickness is unchanged.

![Dimension convention](results/dimensions.png)

## What changed

| Dimension in mm | V11 | V12 |
|---|---:|---:|
| Pocket depth | 53 | 47.255 |
| Tray face through rim | 55.4 | 50.4 |
| Floor section away from recesses | 2.4 | 3.145 |
| Pivot depth from outside face | 22 | 19 |
| Closed width | 142.8 | 142.8 |
| Closed depth | 114.45 | 109.89 |
| Closed height | 141.92 | 138.07 |

Use the V12 tray, dock and cheek together. Moving the pivot and changing the enclosure altered their registration. The upper screw center is at y = 61.1, z = 53 relative to the pivot. The lowest nominal 5.5 mm screw head clears the counter by 1.15 mm. Avoid washers and oversized heads.

## Foam and file fit

[Export checks](results/fit.txt) show five single watertight bodies with symmetric differences from rebuilt solids rounding to 0.0000 mm³. Rays into all ten pockets measured 47.254631 mm. Each well is 47.5 × 19.5 mm with a 16.5 mm throat. The lips reach in 1.5 mm each. The 0.5 mm nominal squeeze in each dimension and the locally compressed throat are design assumptions. The fit script prescribes the compressed shape. It cannot establish holding force or predict buckling. The illustrative 60-file arrangement showed no buried shaft breakout or plastic contact at up to 20.42 mm exposed.

**The largest uncertainty is the curved broad edge.** For example, if that edge rises 3 mm above the chord with the point seated, only 20 mm of file may project from that high spot within the 23 mm budget. If 48 mm follows the arc, the chord will be shorter, reducing width grip and increasing triangle height. A blunt point can also change seating. Check the actual foam against the diagram and verify both outer edges can tuck under the lips. A cheek swap cannot fix an incorrect sponge envelope.

## Motion and force

- [Sweep](results/verify.txt) sampled 18 bearing and axial positions at 258 interior angles each. No rigid overlap was reported between stops. Minimum sampled clearance to the 23 mm envelope was 1.58 mm and maximum sampled operating depth was 156.3 mm. Forced nominal endpoints can overlap when the axle shifts. The actual stops move with play.
- [Stop checks](results/stress.txt) gave −0.161° closed and 130.083° open hanging on the pins. Closed envelope gap was 1.903 mm and open counter gap 5.007 mm. Assembly checks at 60° and 75° cleared. See also [offset checks](results/check_edges.txt).
- [Cam samples](results/layered.txt) differed from ideal by up to 0.034 mm at two layer phases. This approximates vertical stepping only. Seams, bead rounding, surface friction, sag and pin distortion remain unknown.
- [Force estimates](results/forces.txt) cover 1,152 combinations per cheek. With Standard, 30 g evenly distributed, 3 GPa modulus and 0.30 cam friction, expect roughly 0.61 N to open and 0.93 N to close. Pink withdrawal begins moving the tray around 1.22 N and releases it around 1.42 N. At assumed counter friction 0.25 the cabinet can slide at 1.28 N axial pull. Brace the ridge. Spring relaxation, root stress and actual file withdrawal force remain unmeasured. Some cases require a final push to seat.

## Print review

[Ten individual proxy runs](results/slices.txt) and [two Classic runs](results/classic.txt) reported zero warnings. The combined cheek plate plus dock and tray total about 457 g and 23 h 56 min. Standard alone with tray and dock totals 405 g. [Path checks](results/paths.txt) found one significant first-layer region per individual part and a 10.58 mm layer-five bridge move. [Floor probes](results/floor.txt) found extrusion near all ten sample points through Z 3.2 and none at 3.4 in both tray slices. That implies about 47.2 mm sliced depth there.

The files are ready for independent review. Before a single print, confirm sponge seating dimensions and inspect actual Bambu Studio paths per the [README](README.md). No physical print, PLA fatigue, cleaning or clinical validation has occurred.
