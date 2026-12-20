# File Caddy | Independent V7 engineering review

Reviewed claude/v7 at ae5cc75b51679f480bbf361370fa977f4d4226c9. All requested documents, results, image and six 3MFs were accessible. Everything here is geometry, proxy slicing, calculation or proposed bench work. No physical measurements or A1 run. [Next engineer's handoff](CLAUDE_HANDOFF.md).

## 1. Response to the five V6 findings

1. **Accept, conditional on being pushed fully left. High confidence.** At radius R = √325 mm the V6 seat mouth at the actual side face is 4.27 mm closed and 2.75 open, interpolating 0.1 mm back from the cutter end. With the tray against the left cheek, the full 1 mm gap is on the follower side. Medium penetrates d = 1.8 − 1 = 0.8 mm. Distance available to the edge of the 0.65 mm radius tip is mouth − 0.65 − qd, with q = 1.8 closed and 1 open. Free rotation = 2 asin(distance / 2R) minus the 5.6° or 3.3° seat offset. Light, Medium, Firm give 2.48/1.47°, 1.33/0.83°, 0.19/0.20° closed/open to ideal first touch. Claude's later detectable motion includes sampling and overlap/deflection thresholds. The spring gives no holding torque at either stop in that position. Gravity alone resists 24.52/54.15 = 0.453 N at pink, ignoring pin friction. A centered or friction-pinned tray can behave differently.
2. **Accept in part. High confidence in the sign, medium in the magnitude.** Balancing a sliding wedge gives tan(a + atan μ) on ascent. Add opposite-wall drag μw Nw rw only where contact carries the lateral load. Medium k = E×6×3³/(4×29³) = 4.98 N/mm at 3000 MPa. At μ = 0.30 the 45° factor is 1.857. Closing lift ≈ [24.52 + 4.98×0.8×(18.03×1.857 + 0.3×35)]/68.25 = 2.93 N, already 2.31 N with no wall drag. Both exceed the assumed 1.80 N lift limit. The 35 mm friction radius, continuous wall loading and exact multiplier are assumptions.
3. **Accept sensitivity. High confidence.** ±0.4 mm changes the working force by ±67%, 50%, 40% for Light, Medium, Firm. No printer data establishes that much error as inevitable.
4. **Accept. High confidence.** The washer fixture misses wall drag, physical stops and full cheek compliance. Hand squeezing changes the input. The claimed 0.1–0.3 mm bow is unmeasured.
5. **Accept in part.** Thumb interference, an open U slot and a protruding boss follow from the design. Hard-right Medium beam strain ≈ 1.5×3×1.8/29² = 0.96%. Surface roughness, wear and life require testing. The boss's appearance is subjective.

## 2. V7 decision

**Continue with the paired cams. Hold the full 418 g print.** The worthwhile change is reducing spring rate and separating entry from exit. The immediate bottleneck is measuring the foam and proving release at the right angle. Gravity alone provides only 22.96/50.15 = 0.46 N pink resistance. V6 has lost motion and too much closing torque. Magnets are excluded. I would test V7 before introducing another mechanism.

### Mesh evidence and fit

[Geometry](geometry.txt) · [Contact](contact.txt) · [Profile](cam.txt) · [Projection and screws](sensitivity.txt)

All six hashes verified, all positive watertight volumes, four bodies on Click and one each elsewhere. Restored bed coordinates independently and swept at 0.5° including both ±0.5 mm lateral positions. I moved the file envelope with the tray, a step missing in V7 verify.py. This is sampled clearance, not a continuous collision proof.

- Closed housing 152 × 109.9 × 136.35 mm, depth during swing up to 154.78 mm. Counter clearance 5.10 mm. Rigid overlap zero except 0.0262 mm³ hard right at the axle flare. Match the right cone's 4.4 mm root parameter to the left 4.25 and resweep the printed socket. At −0.5° and 130.4° overlap is 50.8 and 431.7 mm³. The stops exist. Overlap does not establish strength or that both ends of the flange share load.
- Expanded handle strips ±8.5 mm at 23 mm projection clear by at least 2.00 mm. At **25 mm exposed** the centered gap drops to **0.10 mm**. At **26 mm** the assumed full strip intersects the closed hood. This is an envelope test. A 25 mm working length is not a 25 mm protrusion. Measure from the plastic rim to the furthest handle/stopper, including lean and proud foam. Repeat with the tallest rotary. Horizontal storage is geometrically plausible. Check migration with repeated cycles.
- The assumed 53 × 48 × 20 mm uncut foam gets 52.5 × 48 × 19.5 mm, 16.5 mm through the paired 1.5 mm lips where present. That is 17.5% local squeeze through the mouth for a rectangular 20 mm section. A fan can seat differently. Test one preloaded piece before buying the fit assumption ten times over.
- Toe section 3 mm, hood skin nominal 2.6 mm. The toe adds leverage only if it stays flat. Losing the first 16 mm of support would lower the horizontal tipping limit from 2.08 to about 1.45 N. Check rocking on the actual counter. At the four relocated screw positions the nominal 2.6 mm pilots have about 1.72, 1.73, 1.80 and 3.29 mm plan-view stock to the nearest outer edge. The low front center is 3.9 mm above the counter and 3.49 mm from the cheek edge. Check actual head radius, washer and driver clearance. A 10 mm under-head screw leaves about 7 mm engagement through 3 mm plate into 8 mm pilot. Use the strip before tightening the dock. Recheck free motion after each screw.

### Contact and centering

I projected the flat and sampled cone onto the exported triangles every 0.05°, then checked critical points by translating each actual tip solid independently to first contact. At nominal 0/130° I get **0.297/0.997 mm** on both Standard sides. The 0.277/0.975 results use a 0.0001 mm³ overlap cutoff, which misses initial edge contact. Peaks 0.793/1.490 mm. Centered clearance up to 0.400 mm in the free zone, roughly 24.15–98.25°. Profile samples outside the normal arc are exploratory because the cam ends can catch the cone flank.

Let G be total width clearance and x positive toward the right cheek. For matched geometry with demand d, use

    left  = max(0, d − (G−1)/2 − x)
    right = max(0, d − (G−1)/2 + x − light)
    light = 0 Standard or 0.4 Light, in mm

| Axis and condition | Closed per side, mm | Open per side, mm |
|---|---:|---:|
| Standard 0/130°, G = 0.6 | 0.497 | 1.197 |
| Standard 0/130°, G = 1.0 | 0.297 | 0.997 |
| Standard 0/130°, G = 1.4 | 0.097 | 0.797 |
| Actual concentric stops −0.163/130.116°, G = 1.4 | 0.074 | 0.777 |
| Axis 0.29 mm down, respective stops, G = 1.4 | 0.235 | 0.767 |
| Axis 0.29 mm toward operator, respective stops, G = 1.4 | −0.046 | 0.988 |

Negative denotes clearance before clipping. G changes here model a symmetric shift of follower reach relative to the tracks with the rigid stops retained. The 8.0/8.6 mm pin/socket permits 0.30 mm nominal radial play. The last closed pose at +0.251° has zero rigid overlap and both actual tips clear when reach is reduced 0.2 mm each. Raising the axis 0.29 mm also loses 0.018 mm at the wide limit. These are possible configurations, not an equilibrium prediction. Downward settling helps. **Width error alone passes on centered Standard. Combined tolerance has no guaranteed closed preload.** Light at G = 1.4, x = +0.2 loses both even at 0°.

While both engage, lateral restoring force is 2kx for equal springs, and summed deflection is independent of x. Outside that interval this cancellation fails. At x = −0.50 and nominal closed, left carries 0.797 mm and right zero. The ~0.60 N return at k = 0.749 can be resisted by a bearing friction scale of 0.30×2.52 = 0.76 N even before stop friction. Actual reactions depend on grip, cam and stop forces. Mid-travel there is no centering inside ±0.4 mm and at the wall one tip can rub by 0.10 mm. At nominal open even the far side retains about 0.50 mm at full offset. Do not rely on spontaneous centering or load a tongue with the thumb.

### Independent statics

[Extrusion moments](toolpath.txt) · [Calculations](forces.txt)

I summed positive moving extrusion excluding brims using 1.75 mm filament, 1.24 g/cm³ and segment midpoints. Tray 227.28 g at (4.052,8.011), dock 163.76 g at y = 37.74, cheek 26.38 g at y = 32.71. Rearward y and upward z in mm relative to pivot. Reusing the proposal's unmeasured 30 g at (9.8,7.15) gives moving mass M = 257.28 g and (4.722,7.911). If half that payload sits at y = 7.4 and half at 33.4, the moving CG shifts 1.24 mm rearward and closed gravity increases about 3.1 N mm. Weigh the loaded tray.

    gravity g(θ) = −0.00981 M (4.722 cos θ − 7.911 sin θ) N mm
    reversal = atan(4.722 / 7.911) = 30.83°
    g(0) = −11.92, g(130) = +22.96
    W = 4.389 N, base y = [−35,64.886], system CG y = 18.46 closed, 10.51 open
    slide at μcounter = 0.25 → 0.25 W = 1.097 N
    forward tip = W(18.46+35)/113.07 = 2.075 N
    front lifts = W(64.886−10.51)/(64.886+72.50) = 1.737 N
    downward lip tip = W(10.51+35)/(72.50−35) = 5.327 N

Axial file pull reduces counter normal force. At 40° from vertical slide begins at μW/(sin40° + μ cos40°) = **1.315 N**. Insertion reverses that sign and gives 2.431 N. At μcounter = 0.15 pull falls to 0.87 N. These are ideal straight pulls, before lateral twisting or a bracing thumb. Grip on the fixed hood if needed. The lid-free mechanism can work one-handed if real extraction loads allow it.

### Release and entry

The pivot moved from 44 to 48 mm up the stack. Centers are 12.15 + 21.5i mm. **balance.py retained V6 lever arms.** From pink to rotary the signed V7 axial arms are 50.15, 28.65, 7.15, −14.35, −35.85 mm. At the same 67.2 N mm release torque this changes pink from 1.24 to 1.34 N and rotary from 2.11 to 1.87 N. A pink file 8.5 mm further out would start movement at about 0.89 N in the middle case below. File offset and pull direction matter.

Beam k = Ebt³/(4L³), b = 6, t = 2.2, L = 40 mm. For E = 2400/3000/3500 MPa, k = 0.599/0.749/0.873 N/mm each. With μ = 0.20/0.30/0.35 paired respectively, using Claude's crest convention and old arms yields opening 0.419/0.539/0.638 N, closing 0.717/0.925/1.101, pink start 0.774/0.958/1.112, pink release 0.960/1.239/1.474 and rotary 1.633/2.106/2.506. Those reproduce the table to rounding.

For the revised estimates, slope s is signed rise per mm in the travel direction using an 11-sample local fit over 0.11 mm. The flat spans about 4.4°. The nominal 35/40° exit and 12/15° entry angles describe straight portions. The steepest slope and highest lift do not occur together. For sliding, balance normal and Coulomb components to obtain

    T required = 13 k (left + right) (s + μ)/(1 − μs) + bearing drag − direction × g(θ)

Direction +1 opens. On descent s is negative. On a crest s = 0 and friction remains. This approximation omits tip rotation, local deformation, static breakaway, seam ridges, skew and changes in normal load. A 1.49 mm deflection rotates a cantilever end roughly 3.2°, enough to shift edge height ~0.028 mm. A free pin is not a fixed axis.

| Standard nominal, N | low | middle | high |
|---|---:|---:|---:|
| Horizontal opening | 0.41 | 0.52 | 0.60 |
| Vertical closing | 0.68 | 0.88 | 1.04 |
| Pink start at 130° | 0.84 | 1.04 | 1.20 |
| Pink release | 1.00 | 1.28 | 1.52 |
| Rotary insertion release | 1.40 | 1.79 | 2.12 |

No added drag here. Peaks near 2.6 and 127.9°. Divisors for opening and closing are the instantaneous vertical and horizontal lever arms. With illustrative 2 N mm pin drag (0.2 × 4 mm × 2.52 N), middle forces become 0.55/0.90/1.08/1.32/1.85 N. Wall rubbing is additional if biased. These input combinations are scenarios, not bounds.

**Gravity can stall.** I integrated required torque over radians from 24° toward closed and 98° toward open. Maximum positive cumulative work is minimum initial kinetic energy in a simple sliding model. A local torque deficit can stop a slow hand release even if a moving tray crosses it.

| Case with 2 N mm bearing drag | peak closed/open deficit, N mm | initial energy needed from 24°/98°, mJ |
|---|---:|---:|
| Low | −0.73 / −9.89 | 0 / 0 |
| Middle | +1.32 / −3.54 | 0.072 / 0 |
| High | +3.75 / +1.55 | 0.429 / 0 |
| High, G = 0.6 | +6.54 / +4.69 | 1.231 / 0 |

The critical regions are near 8° and 122°. Even with zero added drag, high closed has a local 1.75 N mm deficit. Open generally coasts in from 98° but may stick when released near the crest. A deliberate final push of about 0.12 N at 55 mm covers 6.54 N mm. Accept that behavior only with tactile or visible confirmation of full seating. Do not count a friction stall as closed.

### Spring life and A1 print risks

- Nominal surface strain = 1.5 t d/L². Closed 0.061%, open 0.206%, open crest 0.307%, forced to one side 0.410%. At E = 3000 MPa nominal peak stress is about 9.2 MPa centered or 12.3 MPa forced. The root relief circles locally narrow the 6 mm width to about 5.2 mm, a nominal stress multiplier of 1.15 before notch effects. Flat printing with continuous paths along the beam looks credible for initial cycles. Life is unknown. The 2.2 mm tongue is 11 nominal layers. Inspect the root and slot after printing.
- Fixed displacement causes stress relaxation. A hypothetical 25% loss of effective stiffness drops the two-sided open preload from 1.49 to 1.12 N and middle pink start with 2 N mm drag from 1.08 to 0.93 N. Permanent set of only 0.10 mm per tip can erase the wide closed margin. A long open dwell could therefore hurt closed engagement too. Store closed. See [Bertocco et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9147248/) and [Ezeh & Susmel](https://doi.org/10.1016/j.ijfatigue.2019.05.014) for material behavior, not a life rating for this geometry.
- [PrusaSlicer 2.9.2 proxy](slices.txt) with V7 profile, 0.4 nozzle and 0.2 layers, all six both ways, no warnings. No A1-specific machine validation. With supports at 40°, +0.74 g tray and +0.63 g Click. All tray support extrusion lies at |X| ≥ 70.72 mm through Z 15.4 mm. That implicates the cam region. The README's handhold attribution conflicts with both path bounds and its own balance.txt. Inspect the handhold roof anyway. The nominal 45° flanks alone do not guarantee clean paths around a variable-depth track. Try the unsupported coupon first. Keep seams off the ramps and inspect for sag, steps and strings. Avoid support scars in the working groove.
- The cone points upward. The Standard top at Z 5.4 and Light at 5.0 survive slicing as a tiny single loop, centerline diameter about 0.54 mm plus bead width. Printed tip size and rounding remain uncertain. Check Bambu Studio layer preview, cooling and actual reach. Keep brims off both 1.6 mm slots. The exposed tongues can be blocked by gloved fingers and the slots are openings into the enclosure. This is a covered organizer, not a sealed barrier.
- Keep the integral left spring for a prototype only after testing. The alternative adds alignment, fasteners and width stack variation. If life or dimensional repeatability is poor, isolate the spring in a small replaceable insert before making the whole structural cheek removable.

### What the click test can establish

The 18 mm hub can pass −3° and 133° without rigid interference, unlike the cabinet. Around −2° tip interference is nearly gone and at 133° open demand falls to about 0.43 mm. The eventual resting angle depends on friction and the track ends. Its ~17 g lever contributes under 1 N mm gravity at the target poses versus 12/23 N mm in the cabinet. A click in the loose fixture cannot demonstrate stop preload, balance, wall stiffness or one-handed use. Use it for surface, screw, fit and flex screening. For force tests add hard angle references, measure both directions and subtract gravity and measured running friction.

## Reproduce

From engineering/v7 run `bash slice.sh` with PrusaSlicer 2.9.2. Then in engineering/v7-review use Python with numpy, scipy, matplotlib, trimesh, shapely and manifold3d. Keep repository bed placement and proxy settings. No machine code is supplied.

    python geometry.py > geometry.txt
    python cam.py > cam.txt
    python contact.py > contact.txt
    python sensitivity.py > sensitivity.txt
    python toolpath.py > toolpath.txt
    python forces.py > forces.txt

Only sensitivity.py imports V7 CAD for screw outlines. It also checks extended handle volumes against exports. cam.csv and mass.txt are intermediates. Zero volume within numerical tolerance does not exclude touching. The tolerance cases perturb one or two parameters, not every combination.

## Ranked decisions

### Keep

1. New pivot, independent physical stops and broad swept envelope.
2. Standard opposed soft springs, asymmetric ramps and free middle travel.
3. Single removable right cheek and integral left side for the first prototype.

### Reject

1. Full print authorization from an unrestricted coupon click.
2. Guaranteed centering, gravity closure and universal positive preload. Avoid Light as the baseline.
3. Returning to V6's one-sided seat or relying on gravity alone. Magnets remain excluded.

### Modify in benefit per change order

1. Fix row arms and moving envelope in analysis. Measure real loaded projection and file forces on Pocket first.
2. Add stops and a marked torque arm to Click. Test gap, bearing offset and dwell before spending 418 g.
3. Match axle flares, inspect screw seating and add a flush seating witness. Continue to allow a final finger push.
4. If closed contact actually fails, test about +0.15 mm local closed lift at fixed crest, reblending and checking exit angle and lost travel. Avoid raising both whole cams. If extraction fails, tune only the open end and recheck lift and slide.
5. Add a replaceable left spring only if tests show an actual service problem.
