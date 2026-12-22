# V15 · Engineering review

**Use as a screwless bench prototype.** The main untested risk is whether three printed heads and a large flat plate slide together accurately enough to let the latch return. V14 remains the screw-fastened fallback. Only the tray is interchangeable.

## Design

A straight rail would move the pin across its socket. V15 instead turns the entire cheek around its own pin while the tray stays 60–75° open. At entry, rotate the top toward the front 16° from its final position. Press straight in, then turn clockwise as seen from the right with the front on the left. Three posts carry separation loads. The unloaded latch rests beside a rectangular keeper and resists unlocking. The foot and shell must align. See the [illustrated procedure](README.md).

The posts have 4.70 mm necks, 7.70 mm heads, 45° lower flares and 1.30 mm cylindrical caps. Each extends 2.8 mm beyond the face. Slots follow 18° arcs with nominal 0.25 mm radial clearance and 1.25 mm radial head overlap. Each head projects over about 17.5 mm² of cheek in plan. This is not the true contact patch. A 1.99 mm tray follower deflection at 3.5 GPa gives about 1.74 N spring reaction. Even assigning all of it to one neck gives 0.10 MPa average direct axial stress over 17.35 mm². This simple load scale omits prying, shock, local bending, splitting, layer adhesion and wear. It is not a pull-off rating.

## Assembly tests

- [Lock checks](results/lock.txt) used reimported meshes for each cheek. For each of three tray angles, the 12 mm approach was sampled at 49 positions and the twist at 81. No tray interference or rigid dock collision was found. During rotation only the intended keeper was excluded from rigid collision testing. The intact model overlaps at 0.6° of reverse twist and 0.30 mm straight pull, showing geometric capture. Take-up is about 0.25 mm. This design has more free play than clamped screws.
- The keeper and latch were checked separately in plane every 0.05°. A 39.2 × 2.2 × 3 mm ideal beam needs about 1.67 mm tip travel, 0.36% nominal surface strain and 0.53–0.78 N beam force. At 2.1 mm manual travel the model retains 0.42 mm keeper clearance and 0.45 mm overhead, with 0.45% nominal strain. This excludes friction, local stress concentration, large deformation and actual finger force. Do not press to the slot roof.
- [Registration](results/registration.txt) tested 11 compatible cheek poses including 0.2 mm offsets and small rotations, with tray sockets centered between pins. No rigid collision appeared in 715 samples. This does not bound all combinations of skew, manufacturing error and bearing sag.
- [Sliced features](results/lock_slice.txt) showed 4.66 mm necks, 7.70 mm heads, minimum sampled slot radius 2.55 mm and a 2.20–2.25 mm latch section. The roughly 0.22 mm radial fit inferred from these traces could be lost to first-layer spread or seams. Check all slots, the underside release and the three heads near the end of the tall dock print.

## Motion and loading

The [main sweep](results/verify.txt) cleared 4,644 sampled positions across 18 offsets with at least 1.59 mm remaining around the 23 mm envelope. [Tilt and relief tests](results/stress.txt) cleared 390 additional interior poses. Hanging stops were −0.1605° and 130.0825°, with 1.897 mm closed envelope clearance and 5.01 mm open counter clearance. Forced nominal endpoints may run into a shifted stop. The unchanged [cam](results/layered.txt) showed up to 0.034 mm difference under ideal layer stepping. Standard deflection ranges from 0.423 mm at 0° through a 1.487 mm peak. A shifted plate or a shortened follower can reduce preload.

[Force estimates](results/forces.txt) use sliced mass and center of gravity. With Standard, 30 g contents, 3 GPa modulus and 0.30 cam friction, the model predicts 0.61 N opening, 0.92 N closing and pink tray motion at 1.24 N. At 0.25 mm outward cheek shift with the tray held centered these become 0.56, 0.87 and 1.17 N. Axial file pulls could slide the cabinet at 0.90 N on a slick counter. Use the fixed thumb ridge. The 3,456 sensitivity cases cover tray detents and loading. They do not simulate latch fracture or prove one-handed operation.

The [sponge audit](results/audit.txt) preserves V14's ten 51.5 mm wells and 40 rib crests at 9 and 17 mm. Assume 48 mm chord, 53 mm equal sides and 20 mm thickness. A fully seated circular sector stands 1.5 mm proud, leaving 1 mm reserve with a 20.5 mm exposed file. A short or blunt sponge may miss the upper rib. Foam retention and gloved swapping remain untested. Measure from the plastic rim. The legacy fit illustration deforms the foam by construction.

## Release limits

All five individual exports are watertight and [matched the second build](results/recheck.txt). Ten individual and two Classic proxy slices finished without warnings. The complete three-plate set uses approximately 484 g and 25 h 33 min. Installed PLA mass is about 432 g. Actual A1 paths, adhesion, click force, cleaning, disinfection, PLA longevity and clinical suitability remain unverified. If any head is cracked, the tab stays displaced or the cheek lifts or twists free, do not load the unit.
