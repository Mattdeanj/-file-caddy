# File Caddy V10 | Engineering report

**Decision • Hold the one-shot full print.** V10 clears the sampled V9 rubbing cases and gives the operator a fixed surface for opposing the opening pull. Those are useful improvements. None of the five parts has been printed. The unmeasured sponge is still the largest risk to a one-time build. Independent review and a check of the actual A1 toolpaths are still pending.

[Assembly and files](README.md) · [Independent review request](CLAUDE_HANDOFF.md)

## Design decisions

| Feature | V9 | V10 | Reason |
|---|---:|---:|---|
| Closed width | 152.0 mm | 152.8 mm | Clear the sidewalls under tilt |
| Closed height | 136.35 mm | 138.07 mm | Add a fixed thumb rest |
| Closed depth | 109.9 mm | 109.9 mm | Keep the existing footprint depth |
| Nominal side gap per broad face | 0.5 mm | 0.9 mm | Reduce the chance of high-radius rubbing |
| Nominal total play at pivot faces | 1.0 mm | 1.0 mm | Keep existing cam reach and bearing engagement |
| Right tip projection, Light / Standard / Firm | 2.0 / 2.4 / 2.7 mm | 2.4 / 2.8 / 3.0 mm | Compensate for moved faces and put every tip on a 0.2 mm layer boundary |
| Unsupported Standard build | 419.68 g | 422.00 g | About 2.3 g of added PLA |

The short bearing faces, called thrust lands here, project 0.40 mm inward from both cheeks, concentric with the pins. Their radius is 6.35 mm. Nearest slot distance from the pin axis is 6.93 mm, leaving 0.58 mm between raised land and slot over the underlying cheek. Full-depth load transfer goes through the continuous base of the land. Axles, sockets, flares and centered tip coordinates on Standard retain their V9 positions. At 0.20° tilt a 75 mm radius sweeps about 0.26 mm sideways. A 6.35 mm radius sweeps only 0.022 mm. The lands still allow contact, wear and friction near the pivot. The calculation does not guarantee free rotation if the walls bow or screws pull the axes out of alignment.

The fixed thumb rest blends into the hood over a 54 mm span with a 32 mm central section. The pad begins at y=37 mm and z reaches 80.3 mm relative to the design axis. Its forward wall lets the operator push toward the rear while pulling the existing recess forward. Placement leaves the first 5.4 mm of hood edge free. The normal component can oppose the horizontal opening pull directly. It offers no automatic protection during unbraced file extraction. The raised rest adds a surface to clean. Gloved reach, finger clearance, comfort and pinch risk need hands-on evaluation.

Retained the 335° cam, 6 × 2.2 × 40 mm tongues, 0.45/0.80 mm closed ramp at 30°, 1.05/1.50 mm open ramp at 40°, 0.25 mm raised pins, relieved pad, socket chamfers, pilot arrangement, uncut foam layout and 23 mm handle budget. Further stiffening a detent could increase opening force without fixing counter slip. The bearing roof still allows about 0.423 mm directional displacement. The stop and applied load determine which position is reached.

## Checks on the released files

- [Build](results/build.txt), [hashes](results/SHA256SUMS) and [mesh comparisons](results/verify.txt). All five watertight, one connected body each. Symmetric difference from the local CAD rebuild rounded to 0.0000 mm³. Font outlines may vary with the installed font. Hash the supplied files before any regeneration.
- Main sweep of exported solids with flexible tips isolated. 18 cases × 258 poses from 0.5° through 129° at 0.5° increments. No sampled rigid overlap. Nonzero interference at some forced 0° poses reflects shifted stop angles. Respect the actual stops. Minimum sampled file gap 1.58 mm, maximum sampled swing depth 156.3 mm. Allow extra hand space.
- [Additional checks](results/stress.txt). A further 390 interior poses include tilt about two axes with 0.42 mm lateral offsets and the directional roof limit at 0.42 mm with 0.45 mm lateral offsets. No sampled interference. Each case uses prescribed offsets. No calculation here establishes equilibrium between the pins, stops, followers and friction. Both 60° and 75° assembly paths cleared 18 sampled axial positions per angle with the Standard cheek.
- [Tilt and stops](results/edges.txt). V9 had about 4.63 mm³ closed interference at 0.20° and 0.42 mm shift. The same V10 checks at 0°, 5°, 45°, 90°, 125° and 130° in both directions gave zero. At tilted closed stops one follower can completely unload while the other deflects 1.119 mm. Self-centering remains unproven. The physical stop limits should prevent overtravel in rigid CAD. Elastic stop deformation is unknown.

| Parallel bearing condition | Closed stop | Open stop | Centered Standard deflection closed / open |
|---|---:|---:|---:|
| Hanging, 0.295 mm down from pin | −0.161° | 130.083° | 0.401 / 1.062 mm |
| Directional roof displacement | −0.499° | 129.872° | 0.398 / 1.035 mm |
| Top of play | −0.162° | 130.516° | 0.697 / 0.537 mm |

At the true hanging open stop, the counter gap is 5.007 mm. At the hanging closed stop the 23 mm strips clear by 1.903 mm. The volume model covers ±8.5 mm per row. A splayed handle outside the strip can still catch. The 23 mm dimension is measured from the rim, including any proud foam.

## Forces and operating limits

[Reproduction and combined scenarios](results/forces.txt). The top section keeps V9's fixed-arm calculation for comparison. Use the final combined section for the table below. It adjusts hand moment arms with angle and uses separate left and right spring loads. The exit profile uses actual rigid tip retraction at the hanging pin position, centered at 0° and 130° as reference angles. The displacement gradient already includes the flat tip. First-motion estimates approximate the local slope at the nominal endpoint. A slipping pin, moving contact patch or tilted tray changes the result.

| Centered, 30 g load, forces in N | Light | Standard | Firm |
|---|---:|---:|---:|
| Pull to open | 0.45 | 0.52 | 0.56 |
| Lift to close | 0.81 | 0.89 | 0.93 |
| Pink start, center of row | 1.05 | 1.17 | 1.23 |
| Pink start, outer edge | 0.90 | 1.00 | 1.05 |
| Pink release | 1.25 | 1.37 | 1.43 |
| Rotary push start | 1.47 | 1.64 | 1.72 |
| Rotary push release | 1.75 | 1.91 | 2.00 |

With E=3000 MPa, k=Ebt³/(4L³)=0.749 N/mm per spring. For each side sum 13 k d (s+μ)/(1−μs) N·mm with nonnegative deflection d and signed rise/run s along travel. Add drag and oppose the signed gravity torque. Nominal cam friction 0.30 and pivot drag 2 N·mm are assumptions. Gravity torque is −12.7/+24.6 N·mm. The last few degrees may need deliberate pressure. Nominal Standard strain at the open crest is about 0.31%, rising to 0.41% under full lateral bias. The ideal beam omits stress concentrations, follower tilt, printed anisotropy, permanent set and fatigue.

The screen combines four load cases, E of 2400 or 3500 MPa, cam friction 0.20 or 0.35, remaining spring stiffness 75% or 100%, drag 0 or 5 N·mm, independent effective reach errors ±0.2 mm and lateral positions −0.42/0/+0.42 mm. This gives 768 combinations per cheek. The ranges are sensitivity results, not failure probabilities or absolute worst cases. Bearing displacement and tilt are screened separately from forces. Direct rubbing drag, the changing bearing load path and shock are excluded.

- Standard opening 0.261–0.798 N, closing 0.452–1.232 N. Minimum modeled front-lift threshold divided by required closing force 1.36 in matched cases.
- At assumed counter friction 0.15 the maximum calculated shortfall in horizontal resistance was 0.088 N on Standard and 0.136 N on Firm. A rearward thumb force above that shortfall should prevent translation in the simple model. The rest gives a place to apply that force. Actual grip and friction are unknown.
- Standard outer pink first motion can fall to 0.512 N. At the nominal load, axial sliding starts near 0.88 N on the lower-friction counter. If using a provisional 1.3× margin against the low modeled movement threshold, screen for pulls below about 0.39 N. Even this does not guarantee success outside the model. Compare actual pull forces at the intended loading depth. Do not infer extraction force from file buckling.
- At a centered hanging closed stop, Light has only about 0.001 mm right contact. Avoid it as the default. Firm adds one printed layer on the right. It does not correct a defective left tongue, binding pivots, poor foam fit or counter slip.

## Print review

[Slice logs summarized](results/slices.txt) • [Path checks](results/paths.txt) • [Layer model](results/layered.txt)

PrusaSlicer 2.9.2 proxy with zero brim, five unsupported runs and five comparison runs with a 40° support threshold. No warning in those ten final runs. Support added 0.47 g on the tray only. An early letter-spacing trial produced a long bridge warning. The final design increases spacing before the final y by 1.05 mm and keeps the stencil ties. The longest detected layer-five bridge move is 10.58 mm. The modeled completed first-layer footprint has one region over 0.1 mm² per part. This does not prove adhesion during the first few moves.

The last follower layers have nine detected path segments spanning about 0.50 mm across the centerline. Inspect seams and avoid material blobs. Staircase reconstruction at 0.20 mm gives a 0.034 mm maximum deviation for the two tested phases. That excludes extrusion width errors, sag, thermal distortion, a printed follower and surface wear. No Bambu Studio run or physical validation has been performed.

## Remaining decisions in priority order

1. Confirm uncompressed foam shape, dimensions and representative loaded projection before committing the tray. The provisional 20 mm section squeezes by 17.5% at the throat. Exchange force and retention remain unknown.
2. Check extraction loads and actual countertop friction. If withdrawal moves the mechanism or foam, the product misses its primary use case regardless of how good the click feels.
3. Obtain independent scrutiny of the coupled pin/cam model and inspect A1 toolpaths. The 149.79 mm tall dock, unsupported groove, thrust faces, lettering and integral left tongue are high-consequence areas.
4. On the first build check screw engagement, free movement, gloved opening, secure closure, asymmetric loads and repeated use. Record creep and damage. Verify cleaning and clinical suitability separately before clinical use.
