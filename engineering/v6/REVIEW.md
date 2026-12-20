# Engineering review and V6 change record

Baseline [7d36e29](https://github.com/Mattdeanj/-file-caddy/tree/7d36e29bec2ea5ae7ad3e3d75a41f873486b7251). The original review used the complete brief, CAD, physics, build scripts, all three renders and the three exported assembly meshes. No physical measurements or Bambu Studio slices are claimed. This report supersedes the brief for the V6 experiment only.

## Decision

Keep the mid-height roll-over cradle. Its principal unresolved issue is how the user's hand, spring, bearings and counter interact during a rapid pull. Static balance alone cannot answer that question. The old magnets were plausible, but the replaceable spring cheek eliminates four embedded discs, three pauses, polarity errors and inaccessible joints. In exchange the build gains a wearing contact, a flexible part and a cleaning slot. The no-magnet constraint applies to the entire V6 assembly.

## A. Confirmed problems and limits of the original claims

| Finding | Confidence | Evidence and action |
|---|---|---|
| Nominal handle placement misses collisions | High | The random model keeps shafts within ±1 mm. At 20 mm projection the exported dock intersects an outward 4 mm rotary shift by 3.51 mm³ and a 6 mm pink shift by 1.56 mm³. Widen the swept volume. |
| Direct comparison of upward lift to horizontal friction is incorrect | High | Resolve lift into vertical and horizontal components. An upward force reduces normal load. A vertical lift alone has no horizontal component. |
| Closing lever and missing withdrawal case | High | 68.25 mm is the horizontal moment arm at the chosen grip. The 74 mm radius overstates vertical leverage. Pink withdrawal works against the open catch more strongly than back-row insertion. |
| Fixed catch gaps and precise neutral balance are assumptions | High | Loose 3.4 mm pockets allow 0.4 mm per disc. Real shells, infill and loading alter the centroid. |
| Size discrepancies | High | Original prints measure about 142.02 mm tall at rest, approximately 142.31 mm at peak. The printed split omits cosmetic caps. The original 146 mm figure is conservative. |
| Sponge capture and horizontal storage | Unresolved | Squeezing the opening is not the only escape mode. Foam can peel from an end. No evidence yet that horizontal storage fails. |
| Rebuild portability | High | Original scripts name machine-specific Inter fonts. The new build uses a bundled font. |

### Original force audit

[Original mesh checks](results/original.txt) use original 3MF centroids, density 1.27 g/cm³ and effective fractions of 0.55 and 0.50. They give 197.56 g tray, 195.40 g dock, 30 g assumed contents, 4.149 N total weight. The loaded tray CG is (0.440, 11.287) mm relative to the pivot, rearward and upward. With angle θ, y = 0.440 cos θ − 11.287 sin θ, and opening torque = −0.22756 × 9.81 × y N·mm. Closed torque is −0.98, peak +25.22 near 92°, open +19.93. Gravity switches direction at 2.23°. Whole-unit CG margins were about 43–51 mm.

Contact edges are −40 and +53.86 mm. Overall CG is +10.98 closed and +5.94 open. Forces below are quasistatic.

| Case | Calculation | Threshold |
|---|---|---:|
| Horizontal opening pull, forward tip | 4.149 × 50.98 / 122.76 | 1.72 N |
| Horizontal slide at assumed μ = 0.25 | 0.25 × 4.149 | 1.04 N |
| Vertical upward lip pull, front rises | 4.149 × (53.86 − 5.94) / (53.86 + 68.25) | 1.63 N |
| Downward front edge push | 4.149 × 45.94 / (73.89 − 40) | 5.63 N |
| Pull along file axis, slide | μW / (sin 40° + μ cos 40°) | 1.24 N |

For a pull F at β from vertical, sliding starts if F sin β exceeds μ(W − F cos β). A 1.2 N lift at 30° gives 0.60 N horizontal against 0.78 N available. At 45° the same lift gives 0.85 against 0.83. Measure the actual counter.

Insertion torques per newton from pink through rotary are +54.15, +32.65, +11.15, −10.35 and −31.85 N·mm. Withdrawal reverses them. At an ideal 4 mm open magnet gap, N42/N52 yield combined gravity and catch torque 80.5/95.7 N·mm. Divide by 68.25 for 1.18/1.40 N vertical lift, 54.15 for 1.49/1.77 N pink pull and 31.85 for 2.53/3.00 N rotary insertion. None includes pivot friction or impact.

### Independent magnet check

For coaxial equal axially magnetized 6 × 3 mm discs, use Br = 1.310 and 1.465 T from the midpoints of [K&J's grade ranges](https://www.kjmagnetics.com/neodymium-magnet-specifications.asp). With R = t = 3 mm and g in mm the ideal attraction in newtons is

    F = 22.5 Br² ∫₀∞ J₁(u)² exp(−g u/3) (1 − exp(−u))² du/u

Here 22.5 = π(0.003 m)²/μ₀. [magnets.py](magnets.py) independently integrates face-charge forces using the circular overlap area and checks the Bessel integral for N42. [Output](results/magnets.txt) columns are gap, N42, N52 and N42 cross-check.

| Face gap | N42 | N52 |
|---|---:|---:|
| 3 mm | 1.799 N | 2.250 N |
| 4 mm | 1.136 N | 1.421 N |
| 7 mm | 0.353 N | 0.441 N |

The old estimates are reasonable. The pad slot uses the tray face as its datum. Counting the gap twice overstates the minimum. The geometric extremes before tolerance are approximately 3.9–4.7 and 7.0–7.8 mm. The 7 mm pair gives 23.7–29.7 N·mm at 67.3 mm. Actual force depends on seating, grade and alignment. For the old design N42 offers better lift margin. The original 1 mm skin and 0.4 mm headroom warrant a retention coupon. The bed heights 4.4, 47.4 and 11.2 mm were verified. On-edge slots are particularly vulnerable to shifting. V6 removes them entirely.

## B. Print risks and current disposition

1. **Upper right stop.** Original unsupported shelf measured about 122 mm² at Z 139.5 with projection up to 12 mm. V6 prints that stop on the removable cheek, moves the upper pilot into a tapered outside boss and narrows the stops to keep them clear of handles. Verify the boss perimeter and seating after printing.
2. **Bearing and spring.** Keep 8 mm × 5 mm stubs, 8.6 mm sockets, nominal 0.5 mm per side and 5.6 mm socket depth. A 10 N load on a 5 mm solid cantilever gives 32 × 50 / (π × 8³) = 0.995 MPa nominal root bending stress. Wear, creep, voids and layer adhesion remain unknown. Added flared roots and relieved socket crowns. No through-pin through the pockets.
3. **Bridges and adhesion.** Replaced lower roundovers with chamfers, beveled the handhold roof from 18 mm to about 6 mm, reduced recessed type from 11 to 8 mm and used a 3 mm brim. Early proxy slices warned on bridges and adhesion. Archived final slices finished warning-free. Check brim removal, first-layer spread, blind bore shape, flatness and the 6.2 mm measured overhang path. A toolpath classification alone is not a physical bridge test.
4. **Screws.** M3 × 10 through a 3 mm cheek leaves about 7 mm engagement in the 8 mm pilot. Use the 2.5–2.8 mm pilot strip before committing to 2.6 mm. Consider inserts only for repeated service. Check the new top pilot for cracks. Keep the original 2.6 mm shell, 2.4 mm floor, 2 mm dividers and 3 mm cheeks until stiffness is measured.
5. **Foam.** Pocket A remains 52.5 × 19.5 × 48 mm. The 1.5 mm lips give a 16.5 mm throat or 17.5% local compression of a nominal 20 mm sponge. Check the 6.5 mm outer scoops, 22 mm center access, loaded swap, creep and pullout. The existing root A/B/C test can compare fits if the V6 single pocket fails. No cutting foam.
6. **Cleaning.** The new through-slot and detent seats collect debris. Remove the cheek for inspection. Evaluate larger internal radii, barrier protection and approved material processing with the clinic. Test the exact filament and cleaner together before any clinical deployment. See [CDC dental surface guidance](https://www.cdc.gov/dental-infection-control/hcp/dental-ipc-faqs/cleaning-disinfecting-environmental-surface.html) and [instrument processing](https://www.cdc.gov/dental-infection-control/hcp/dental-ipc-faqs/dental-sterilization.html).

## C. Ranked actions by benefit per change

1. **Implemented.** Replace ±1 mm point placement with a continuous rectangular envelope per row, ±8.5 mm about center at 23 mm projection, 127 mm across both columns. This bounds the entire handle, including tilt and radius. It does not protect against an instrument outside those limits. Recut the hood and check side stops. 
2. **Implemented.** Move unsupported stop, improve bridge geometry and remove all embedded hardware except four external screws. Prototype the spring independently.
3. **Before the big print.** Measure foam, actual force and exposed height. Check the two rings, spring return, screw fit and longitudinal drift with sample files. Use the lightest cheek that holds through representative pulls. The current Medium is a starting point.
4. **Before use.** Measure real part masses, counter friction, operating forces and wear. Test a grip that braces a stationary cheek. Add a dedicated thumb rest only if needed. Avoid moving the pivot until real balance is known.
5. **Later.** Optimize cleaning and stiffness. Consider a new cam profile or different spring length if the usable force window is too narrow. Leave a through-shaft and bulk wall reductions for last.

## V6 validation and uncertainty

[Motion results](results/motion.txt) use the exported meshes, restored to their CAD positions. At 261 positions spaced 0.5° apart the rigid parts cleared. Minimum handle envelope gap was 2.02 mm and minimum counter gap was 5.10 mm. The enlarged envelope costs about 4.6 mm of closed depth. The known original rotary and pink examples now have at least 5.35 and 4.31 mm of clearance respectively in the closed tests. Stop gaps of 0.20 and 0.12 mm imply small additional rotation before landing. Printed play can consume these gaps. The tests are discrete, centered and nominal. They exclude hands and deformed foam.

**The follower deliberately interferes with the tray.** The sweep removes just the projecting follower in the rigid check. It also reports the overlap with the unloaded Medium follower at three angles and checks that each version can seat at both stops when the rotor rests toward the opposite cheek. This is not FEA. Deflection, friction, contact wear, fatigue, follower self-locking and lateral play require tests.

The follower center lies at (1, −18) mm on a 6 × 3 mm beam with about 29 mm effective length. Light/Medium/Firm project 1.6/1.8/2.0 mm. For a rough modulus of 2400 MPa, k = E b t³/(4L³) ≈ 3.99 N/mm. The 45° open ramp gives approximately 18 k δ N·mm before friction. The wider closed seat slope is roughly 0.56. Medium sliding deflection δ ≈ 0.8–1.3 mm at 1.0–0.5 mm face spacing. Approximate outer strain 1.5 t δ/L² = 0.43–0.70%. Tolerances can push it outside this range. Continuous rubbing can dominate the ideal force. Gravity may not complete travel. Guide the tray by hand.

[Deposited path estimates](results/balance.txt) use extrusion-weighted segment midpoints, remove brim, assume 30 g of contents and omit screws. Medium predicts 4.57 N loaded, −2.50 N·mm closed and +24.52 N·mm open. At μ = 0.25 the horizontal slide limit is 1.14 N and the axial file pull limit is 1.37 N. The front lifts at about 1.80 N vertical lip force. Medium ideal lift spans 1.20–1.73 N. Firm can exceed the tipping limit. Never assume stronger is better. No force is a measured breakaway value.
