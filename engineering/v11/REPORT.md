# File Caddy V11 | Engineering report

**Decision • Ready for independent review. Hold the single full print pending measurement of the uncut foam and A1 preview.** The cabinet fits the design input digitally. Matt confirmed that the sponge is longer than wide and chose 20 mm thickness for this iteration. A product photograph cannot establish all three perpendicular dimensions.

[Print and assembly](README.md) · [Review brief](CLAUDE_HANDOFF.md) · [V10 baseline](../v10/REPORT.md)

## Geometry and tradeoffs

| Parameter in mm | V10 | V11 |
|---|---:|---:|
| Foam input, width × height × thickness | 53 × 48 × 20 | 48 × 53 × 20 |
| Pocket width × depth × thickness | 52.5 × 48 × 19.5 | 47.5 × 53 × 19.5 |
| Clear throat / retaining lip per edge | 16.5 / 1.5 | 16.5 / 1.5 |
| Tray width | 145 | 135 |
| Pivot behind front face | 19 | 22 |
| Closed width × depth × height | 152.8 × 109.89 × 138.07 | 142.8 × 114.45 × 141.92 |
| Maximum sampled operating depth | 156.3 | 159.1 |

The 10 mm width reduction saves about 2.7% of the closed bounding footprint because the housing also grows deeper. The Standard set gains about 7 g. Deeper pockets at the old pivot left only about 0.3 mm from one pilot center to the base boundary before subtracting the 1.3 mm hole radius. Moving the pivot 3 mm deeper splits the extra depth between front and rear and restores solid material. The swept shell and stops were regenerated. The upper boss and its ramp move 5 mm inward across the width, the thumb rest rises 1.55 mm and the upper lip extension grows 0.50 mm. Nominal front upper gap is about 1.10 mm.

The 335° opposed cams, integral pins, relieved sockets, thrust lands, raised pin axes, shutter-free tray, open 130° angle and 23 mm projection budget are carried forward. The moving face now has a slightly longer reach to the fixed rest. Glove access and actual fingertip clearance are untested.

## Foam and file fit

[Fit measurements and pilot tests](results/fit.txt) · [Size diagram](results/dimensions.png)

All ten mesh sections returned 47.5 mm clear width, 19.5 mm cavity thickness and a 16.5 mm throat. A raw triangle with equal sides, 48 mm base and 53 mm perpendicular height has 58.18 mm sides. If the side instead measures 53 mm the height would be 47.25 mm. A shorter sponge could settle below the lips and pull up before it engages. A curved or asymmetric top changes the calculation. Check the actual point-to-edge height, width along the chord and uncompressed thickness. Do not treat a generic ±1 mm tolerance as a validated retention window.

The pointed proxy models a seated shape with 0.05 mm numerical clearance on each side and a local compression zone at the lips. A 20 mm section must squeeze 17.5% at the throat. No foam mechanics have been simulated. The rectangular cavities preserve finger access. In the new 60-file illustration, handles are at 5 mm pitch across the center of each triangle to keep tips inside the taper. The model checks for exposed shaft below the foam surface and plastic interference. Both were zero at the illustrated positions. The maximum projection here was 20.42 mm. The separate sweep tests 23 mm across ±8.5 mm of each row. A wider or tilted loading pattern, exposed tip or proud stopper needs another fit check.

Each exported dock pilot has material surrounding the drilled hole out to 2.75 mm radius over the checked 7 mm engagement region. Each 3 mm shank clears the removable plate. The low front 5.5 mm screw head has 1.15 mm nominal clearance above the counter. No thread strength or stripping torque has been established.

## Motion

- [Main sweep](results/verify.txt). Five watertight single bodies, mesh vs rebuilt CAD symmetric differences rounding to 0.0000 mm³. All 4,644 sampled rigid poses clear between 0.5° and 129°. Tips treated separately. Minimum sampled 23 mm envelope gap 1.59 mm. A forced 0° pose can intersect the stops with displaced bearings. The actual stop angle changes.
- [Extra sweeps](results/stress.txt) and [tilted stops](results/check_edges.txt). All 390 additional interior samples cleared, including tilted axes with 0.42 mm lateral offset and socket roof excursions of 0.42 mm with 0.45 mm side offset. Both assembly angles passed 18 offsets apiece. These are prescribed poses. They cannot rule out coupled twist, side friction, warping or every intermediate contact.
- The hanging stops occur at −0.161° and 130.083°. The 23 mm strip clears by 1.897 mm at the closed stop. The lowest tray point at the open stop is 5.01 mm above the counter. The Standard followers retract 0.401 and 1.062 mm apiece at those two stops. Pushing the bearing up lowers the open value to 0.537 mm. A tilted closed case unloads one side and deflects the other 1.109 mm. The right Light tip has only 0.001 mm centered closed engagement. Use Standard first.

## Forces and stability

[Calculated scenarios](results/forces.txt). The final combined table uses varying hand lever arms and separately clipped spring loads. The earlier fixed-arm section is a cross-check. Sliced extrusion gives 237.0 g moving plastic with CG (3.95, 8.50) mm relative to the pivot. A 30 g distributed load is modeled halfway between a triangular foam centroid and a handle-biased center 10 mm above the rim. This gives gravity torque −17.9/+28.2 N·mm, reversing at 39.3°. This load assumption changed from V10. Force differences between versions include that change.

| Nominal centered, N | Light | Standard | Firm |
|---|---:|---:|---:|
| Pull open | 0.54 | 0.62 | 0.66 |
| Lift closed | 0.84 | 0.92 | 0.96 |
| Pink center first motion | 1.12 | 1.24 | 1.30 |
| Pink center release | 1.32 | 1.44 | 1.50 |
| Rotary insertion first motion | 1.57 | 1.74 | 1.82 |
| Rotary insertion release | 1.85 | 2.01 | 2.09 |

The beam estimate uses k=Ebt³/(4L³), giving 0.749 N/mm per side at E=3000 MPa. Cam torque sums 13 k d (s+μ)/(1−μs) for each nonnegative deflection d and signed rise/run s. Nominal cam friction 0.30 and pivot drag 2 N·mm are assumptions. Use the V10 local strain review as a caution. Reliefs narrow the root to 5.2 mm. Nominal 0.31% crest and 0.41% biased strain from the uniform beam omit the notch. Prior local estimates were roughly 0.52–0.54% and 0.70–0.72%. No new FEA or life testing here.

Six load placements × two moduli × two friction values × two stiffness retention values × two drag values × independent ±0.2 mm follower errors × three lateral positions gives 1,152 cases per cheek. Across Standard cases the opening force spans 0.25–1.14 N, closing 0.49–1.56 N and outer pink first motion can fall to 0.57 N. The lowest matched ideal lift margin was 1.35. At counter friction 0.15 the greatest modeled need for opposing horizontal thumb force was 0.42 N. In the nominal 30 g case axial sliding can start at 0.89 N, before a centered pink pull moves the tray. A stronger cheek cannot fix inadequate friction. These are sensitivity screens with prescribed bearing positions, not predictions of operating success.

## Print checks and remaining risks

[Proxy slices](results/slices.txt) · [Combined plate and Classic tray](results/classic.txt) · [Toolpaths](results/paths.txt) · [Layer approximation](results/layered.txt)

Ten proxy slices with brim off and supports off/on gave zero warnings. Supports added 0.51 g to the tray only. The additional Classic tray and combined-plate runs gave zero warnings. The three cheeks reimported at printed scale with matching vertices, face counts and volumes. Their plate spans 241.59 × 201.57 mm before slicer exclusions. Completed layer one had a single modeled region over 0.1 mm² on each individual print. Follower loops finish with about 0.50 mm centerline diameter. Nominal layer staircasing changed simulated deflection by up to 0.034 mm in two 0.20 mm phases. That excludes sag, swelling and seam defects.

Highest remaining risks in order are actual foam fit and extraction resistance, counter slip, cam finish and pivot alignment, dock adhesion and spring relaxation. Inspect Bambu Studio preview and confirm loaded dimensions before using the one-print allocation. No machine G-code or clinical validation is included.
