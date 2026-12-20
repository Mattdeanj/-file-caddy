# File Caddy V8

**Start with [00-Both-Tests.3mf](print/00-Both-Tests.3mf).** It combines the real pocket, a two-sided stopped cam fixture and a screw pilot gauge. The five bodies fit together on one 200 × 109.25 mm plate before brim. The cabinet takes three separate prints. One color, printed axles, four M3 × 10 screws, no magnets, adhesive, added weights or feet. Nothing physically tested yet.

![Closed, open and test rig sections](results/sections.png)

[Claude review request](CLAUDE_HANDOFF.md) · [V7 review](../v7-review/README.md) · [Source proposal](../v7/README.md)

## Print and assemble

Mesh-only 3MFs. Import as geometry in Bambu Studio, select A1 and 0.4 mm nozzle. Preserve supplied orientation and scale. Single PLA, 0.20 mm layers, 3 walls, 6 top and bottom layers, 15% gyroid, 3 mm outer brim where needed. Keep brim clear of both tongue slots. Start supports off for the tests. Inspect the two grooves and bore roofs in layer preview. Keep seams away from the cam and follower contact faces. Use the printer's own profile and slice locally. Generic PrusaSlicer 2.9.2 estimates below are for comparison. No machine G-code is included.

| Print once | Purpose | PLA with brim | Proxy time |
|---|---|---:|---:|
| [00-Both-Tests](print/00-Both-Tests.3mf) | Recommended first print | 73.96 g | 4 h 41 min |
| [01-Pocket](print/01-Pocket.3mf) | Alternative, just the sponge fit | 29.49 g | 1 h 43 min |
| [02-Click](print/02-Click.3mf) | Alternative, just the mechanism and pilots | 44.41 g | 2 h 55 min |
| [10-Tray](print/10-Tray.3mf) | Moving bank, branded face on bed | 230.63 g | 12 h |
| [11-Dock](print/11-Dock.3mf) | Fixed housing, left side down | 164.09 g | 8 h 9 min |
| [12-Cheek-Standard](print/12-Cheek-Standard.3mf) | Removable right side, outer face down | 26.69 g | 1 h 28 min |

Print 00 **or** 01 and 02. The cabinet alone totals 421.41 g and approximately 21 h 38 min. Only one cheek version is intended.

1. Remove brim and check both flexible tongues move outward and return. Inspect the tips and grooves before removing any burrs. Do not sand the cam peaks to fit.
2. On the separate test strip the holes run 2.5, 2.6, 2.7 and 2.8 mm in increasing bed X. Test the actual screw gently by hand. The cabinet and rig use a 2.6 mm pilot, 3.4 mm clearance and 3 mm removable plate. Check for splitting and stripping before assembly. Check the actual head fits the low front position, 3.49 mm to the plate edge and 3.9 mm to the counter.
3. Put the test piece with the fixed spacer and two stops outer face down. Fit the hub on its axle with the long arm between the stops, near mid-travel with the 50 mm hole pointing away from the spacer and toward the front. Engage the track over the tip without forcing the cone. Add the second cheek and two M3 × 10 screws through the plate into the spacer. The pilot strip is separate. Snug evenly by hand. Recheck after each screw. Reuse the screws later.
4. Swing the arm through the free middle and to both hard stops. Check for whitening, an immobile tip, axle rubbing or loss of contact. Pull perpendicular to the radius at the hole using a cord and low-range force gauge. Each 0.1 N gives 5 N mm. Measure first motion and peak separately. Fixture lever gravity adds about +0.54/+0.96 N mm in the illustrated orientation at 0/130°. The fixture has no loaded cabinet gravity. Repeat with the hub biased left and right, then after 100 and 1,000 cycles, 8 h and 24 h open and 24 h recovered closed. These are proposed screens, not lifetime certification.
5. Try an actual uncut sponge in the pocket. With dummy instruments, time insertion, withdrawal and loaded sponge exchange. Turn horizontal and cycle. Measure projection from the **plastic rim** to the tallest point, including proud foam, lean and stopper. Measure at least 10 representative pulls or pushes per group. Track the maximum, the location and whether foam moves. A 25 mm instrument does not imply 25 mm exposed above the sponge.
6. If these checks pass, assemble the cabinet on its left side, with the branding toward the operator when closed. Seat the tray halfway open on the fixed axle, align both followers with the recessed track, then fit the right cheek and four M3 × 10 screws. Check motion before and after tightening. Keep fingers off the spring tongues. Load 21 mm left and 25 mm right as viewed by the operator. Pink, gray, purple, white and rotary run front to back when open. Colors belong to the files. The bank has no printed row labels.
7. Verify one-handed operation on the intended surface empty, full and unevenly loaded. Pull from the top recess and lift the front lip to close. Rest a thumb on the fixed hood if necessary. Do not accept a false seat, movement during file removal, rocking, scraping, or ejected foam. Keep closed between sessions. This is a bench prototype with open flexure slots and seams. It has no validated cleaning or infection-control performance.

## Design decisions

The V7 cabinet concept survives. The goal of V8 is positive engagement with less force to open, preserving ten pockets and the original outside height. No change to the 53 × 48 × 20 mm **provisional** sponge assumption inherited from the V7 branch. The actual ring foam dimensions are unresolved. Earlier 30 × 27 × 13 mm foam would be far too small in this bank. Confirm that first. Pocket 52.5 × 48 × 19.5 mm with 1.5 mm lips and finger access. A rectangular 20 mm section locally compresses by 17.5% through the 16.5 mm throat. A fan may behave differently.

| Change | V7 | V8 | Why |
|---|---:|---:|---|
| Closed design deflection per spring | 0.30 mm | 0.50 mm | Maintain contact under combined gap and axle shifts |
| Closed peak and uphill angle leaving stop | 0.80 mm / 35° | 0.74 mm / 26° | Reduce opening effort and entry work despite higher seated load |
| Open design deflection | 1.00 mm | 1.05 mm | Slight increase in working hold at unchanged 1.5 mm design peak |
| Right axle flare radius parameter | 4.40 mm | 4.25 mm | Match left, remove hard-right interference |
| Upper and lower moving edges | 8 / 3.5 mm | 12.5 / 4.5 mm | Narrow the closed opening without enlarging the hood |
| Test lever | Unrestricted | Two hard stops and a 50 mm radius through-hole | Compare contact and release at the intended angles |

The top seam in a center section at the front of the hood was about 5.45 mm vertically. It is now about 0.95 mm. Bottom clearance near the end of the lip falls from ~2.1 to ~1.1 mm. The added wedges have continuous 45° backing. Closed envelope remains 152 × 109.9 × 136.35 mm. Maximum swing depth grows from 154.8 to 156.0 mm. The 23 mm file envelope is a clearance budget, not a loading instruction. It leaves 2.00 mm sampled clearance. A 25 mm projection leaves just 0.10 mm, and a 26 mm full strip intersects the hood.

## What passed digitally

- [Mesh sweep](results/geometry.txt) and [solid cross-check](results/validation.txt). Six released files, positive volumes, SHA-256 checked. Cabinet parts and the three moving fixture assembly components match rebuilt solids within 0.001 mm³ symmetric difference. The fixture lever and cabinet use the same cam tracks. The full cabinet and fixture were swept at 0.5° steps from 0 to 130°, translated −0.5, 0 and +0.5 mm laterally. No rigid overlap in those samples. Flexible tips were isolated and tested separately. The handle volume moves with the tray. Minimum counter gap 5.10 mm. Sampling cannot rule out every intermediate collision.
- Centered rigid contact angles are −0.161° and 130.116° cabinet, −0.155° and 130.113° fixture. Both block overtravel. This does not imply a printer can hold hundredths of a degree. Pin offsets change the two mechanisms differently. The narrow fixture cannot reproduce plate bow, gravity or case twist.
- [Independent solid contact](results/contact.txt) and [cam surface profile](results/cam.txt). At 0/130° both tips require 0.498/1.047 mm retraction. At actual concentric cabinet stops, 0.482/1.027 mm. Peaks about 0.734/1.487 mm. Nominal centered running clearance reaches 0.40 mm. Both tips clear between approximately 22 and 98.5°. Numerical surface interpolation agrees with solid retraction at five check angles per assembly. Use the profile inside the operating arc only.
- A total gap of 1.4 mm instead of 1.0 reduces each centered contact by 0.2 mm. With this penalty and a 0.29 mm radial shift in 24 directions at the respective rigid stops, worst sampled demand was **+0.129 mm closed and +0.635 mm open**. The V7 forward-shift case went from −0.046 to +0.199 mm closed. This is a centered lateral model with symmetric reach error. It excludes axle tilt, independent tip shrink, unequal screw loading, deformation and wear. With lateral displacement x, demands are clipped at zero after adding x to one and subtracting it from the other. One tip can still unload. Equal springs do not guarantee centering.
- [Slicing](results/slices.txt). Twelve proxy slices including the combined plate, with and without 40° supports, zero warnings. Tray gained 0.49 g with supports in the side track area. Dock and cheek gained none. [Toolpaths](results/toolpath.txt) contain both small tip loops. Physical surface quality remains uncertain. Verify in Bambu Studio and start with the fixture. [Screw margins and projection](results/sensitivity.txt) are geometric estimates.

## Force and stability report

[Calculations and sensitivity scenarios](results/forces.txt). Weighted extrusion excluding brim gives tray 230.27 g, dock 163.76 g, right side 26.38 g. Assume 30 g contents centered at (9.8,7.15) mm relative to pivot. Moving CG (4.97,8.41) mm, gravity torque −12.68/+24.61 N mm and reversal 30.55°. Total weight 4.418 N. At counter friction 0.25 the horizontal slide threshold is 1.10 N and forward tip 2.09 N. Vertical lift at the new lip raises the base at 1.72 N. Axial withdrawal slide is 0.25W/(sin40° + 0.25 cos40°) = 1.32 N. Insertion gives 2.45 N. Real counter friction is unknown.

| Estimated force in N including illustrative 2 N mm pivot drag | Low | Middle | High |
|---|---:|---:|---:|
| Open with horizontal pull | 0.40 | 0.47 | 0.53 |
| Close with vertical lift | 0.71 | 0.90 | 1.06 |
| Pink withdrawal starts tray motion | 0.93 | 1.14 | 1.31 |
| Pink withdrawal releases tray | 1.09 | 1.38 | 1.62 |
| Rotary insertion releases tray | 1.52 | 1.93 | 2.27 |

E in MPa and cam friction are paired as (2400,0.20), (3000,0.30), (3500,0.35). These are scenarios. The 6 × 2.2 × 40 mm ideal beam gives k = Ebt³/(4L³) = 0.599–0.873 N/mm per side. Nominal outer fiber strain 1.5td/L² is ~0.103% closed, 0.216% open, 0.307% peak and 0.410% forced to one side. Higher closed load trades long-term relaxation risk for better immediate contact. Root stress concentration, friction spikes, pin and cheek compliance and fatigue are unresolved.

Use 13 k (left + right) (s + μ)/(1 − μs) for cam torque in N mm with signed local rise/run s from an 11-sample fit. Add bearing drag, then subtract gravity along travel. Row arms derived from the new pivot are +50.15, +28.65, +7.15, −14.35, −35.85 mm front to back. Centerline estimates assume axial load. Outer pink at +58.65 mm starts motion around 0.97 N in the middle case. Apply a provisional 1.3× margin to actual pull loads against first motion and sliding. A high file load can shift the entire cabinet before full cam release. Check a real loaded cabinet before relying on these estimates.

The middle model has only 0.25 N mm surplus near closed. High friction and 0.6 mm total side clearance give deficits of 4.78 N mm closed and 2.75 open. A deliberate final push is part of the design. A friction stall before the stop is unacceptable. The shallower exit and higher initial deflection reduce the closed spring energy barrier. Check accidental opening in handling. This design is for a level counter, with no transport lock.

## Reproduction

Use Python with the versions in requirements.txt, DejaVu Sans and PrusaSlicer 2.9.2. Run from this directory with default dimensions. Some verification transforms and lever dimensions are specific to the released geometry. Re-derive them for any future redesign. Check the published hashes before rebuilding. ZIP timestamps may change on rebuild.

~~~sh
(cd print && sha256sum -c ../results/SHA256SUMS)
python build.py > results/build.txt
python plate.py >> results/build.txt
(cd print && sha256sum *.3mf > ../results/SHA256SUMS)
bash slice.sh > results/slices.txt
python geometry.py > results/geometry.txt
python validate.py > results/validation.txt
python cam.py > results/cam.txt
python contact.py > results/contact.txt
python sensitivity.py > results/sensitivity.txt
python toolpath.py > results/toolpath.txt
python forces.py > results/forces.txt
python figure.py
~~~
