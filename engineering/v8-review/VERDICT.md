# Independent review of V8

Reviewer: Claude. Reviewed `codex/file-caddy-v8` at `8a4531d`. Scripts in this folder are run from `engineering/v8/` (for example `python ../v8-review/check.py`); `forces.py` expects proxy slices in `/tmp/v8chk/sl/`. Nothing here is a physical measurement.

## Decision

- **00-Both-Tests: go.** Measure one sponge with a ruler first (two minutes), then print it.
- **Complete cabinet: no-go yet.** Not because I found a defect that blocks it, but because three numbers that decide whether it works are still unmeasured: the sponge size, the force to pull a file out of the foam, and the release torque of the printed springs. The test plate measures all three for 74 g. Make one small correction (item 1 below) before the cabinet is printed.

I looked for mistakes in V8 and found one small inherited problem and no errors in ChatGPT's changes.

## What I reproduced independently

| V8 claim | My result |
|---|---|
| Six files match published hashes | All six OK |
| Meshes are valid; 00 has five bodies, 02 has four | Confirmed. All watertight |
| Exports match CAD | Tray 0.066 mm^3, dock 0.000, cheek 0.000 symmetric difference against my own rebuild |
| No rigid overlap, 0.5 degree steps, tray shifted 0.5 mm left and right | 0.0000 mm^3 in all three. Hard-right axle graze from V7 is gone |
| Handle envelope clearance 2.00 mm | 2.00 to 2.01 mm; 1.72 mm worst with the pin displaced 0.2 to 0.29 mm |
| Cabinet stops at -0.161 and 130.116 degrees | -0.161 and 130.116 |
| Fixture stops at -0.155 and 130.113 degrees | -0.155 and 130.113 |
| Follower deflection 0.498 closed, 1.047 open, crests 0.734 and 1.487 | 0.495, 1.043, 0.733 at 3.75 degrees, 1.487 at 124 degrees. Left and right identical. Clear from 22 to 98.5 degrees |
| Fixture reproduces cabinet contact | Fixture follower deflection 0.495 and 1.043 at 0 and 130 degrees, same as the cabinet |
| Cord hole at 50 mm | 50.00 mm |
| Extended lips clear the housing | Extension alone keeps 0.20 mm to the dock at closed and never less through the swing |
| Slice masses 230.63 / 164.09 / 26.69 / 73.96 g | 230.65 / 164.09 / 26.69 / 73.96 g (PrusaSlicer 2.7.2), no warnings. Supports at 40 degrees add 0.49 g to the tray, 0.52 g to the test plate, none to dock or cheek |
| Forces, low / middle / high | Open 0.40 / 0.47 / 0.53 N. Close 0.71 / 0.90 / 1.06 N. Pink start 0.94 / 1.15 / 1.33 N. Pink release 1.08 / 1.37 / 1.62 N. Rotary 1.52 / 1.92 / 2.26 N. Agreement within 0.02 N using my own slope and gravity calculation |
| Strain 0.103 / 0.216 / 0.307 percent | 0.102 / 0.215 / 0.307 |

ChatGPT's two corrections to my V7 analysis were right: my `balance.py` kept V6's row arms after the pivot moved, and I attributed the tray's support material to the handhold roof when it is at the cam tracks.

## Findings

### 1. The closed tray can rest on the tip of the base pad (medium confidence, low severity, inherited)

The landing pad is cut 0.12 mm clear of the tray's swept volume, and at exactly closed its rear tip sits 0.12 mm under the tray's lower front chamfer. The axle is 8.0 mm in an 8.6 mm socket, so the tray's weight drops it up to 0.3 mm. `sag.py`: no overlap at 0.10 or 0.15 mm of sag, 5.3 mm^3 at 0.20 mm, 23.6 mm^3 at 0.30 mm, and only in the last degree before closed. The gap is 0.79 mm by 2 degrees and 3.0 mm from 10 degrees on.

Effect: in the final degree of closing the tray's bottom edge may ride onto the pad tip instead of hanging on its pins, or stop a fraction of a degree short. That adds friction exactly where V8's closing surplus is smallest. This has been in every version since my V2. V8's lateral and 24-direction checks did not look for it because they test preload, not rigid contact with the tray displaced downward.

Fix: relieve the rear 3 mm of the pad by 0.5 mm. No other part changes.

### 2. The file-pull force is the real gate, not the detent (high confidence)

With the middle assumptions the tray starts to move at a 1.15 N pull on a centred pink file (0.97 N at the outer end of the row by V8's figure) and the whole cabinet slides at about 1.32 N along the file axis at a counter friction of 0.25, or 0.87 N at 0.15. If files come out of the foam at around 1 N or more, no tuning of this spring fixes it, because a stronger hold just moves the failure to the cabinet sliding. The pocket coupon and a kitchen scale or luggage scale answer this. I would measure it before anything else.

### 3. Load matters more than V8's table shows (medium confidence)

Same middle case, my calculation:

| Tray load | Gravity closed / open | Pink starts to move | Lip lift limit |
|---|---|---|---|
| Empty | -9.8 / +21.1 N.mm | 1.08 N | 1.56 N |
| 30 g, evenly spread | -12.7 / +24.6 | 1.15 N | 1.72 N |
| 60 g | -15.6 / +28.1 | 1.22 N | 1.88 N |
| 30 g, all in the back two rows | -12.7 / +17.2 | 1.00 N | 1.66 N |

With the load at the back, gravity reverses at 47 degrees instead of 31, and in the high-friction case the tray needs a 7.7 N.mm push to finish opening. A deliberate final push is already part of V8's instructions, so this is acceptable, but the "falls open" behaviour should not be promised.

### 4. Closed preload of 0.50 mm: I agree with the change

V7's 0.30 mm went to zero or negative under combined width and pin errors. V8 keeps 0.13 mm in its worst sampled case and I get 0.20 mm or more in each single-error case. The cost is 0.10 percent strain in storage instead of 0.06 percent, which is small. The lower exit ramp (26 degrees, 0.24 mm of rise) makes the closed detent weak on purpose; gravity does most of the holding there and returns the tray if it is knocked less than about 30 degrees.

One caution: with the tray sitting 0.3 mm toward one cheek, that side's follower carries 0.80 mm and the other 0.20 mm (zero at the wide tolerance). The total is unchanged, as V8 says. The unloaded side will tick against its ramp. Not a functional problem.

### 5. Printing notes for the A1

- V8 asks for a 3 mm outer brim. In Bambu Studio I would set brim to none for every part here. All have large flat bed contact, and any brim setting that includes inner edges would weld the tongues into their 1.6 mm slots.
- The longer top lip is a 45 degree overhang 14 mm tall and 145 mm wide. It sliced without warnings. Expect a rougher underside than V7's 8 mm lip. It is cosmetic unless it curls more than 0.2 mm toward the hood, which would make the tray close about 0.15 degrees early.
- Cam tracks and the 1.0 mm follower tip are unchanged from V7 and still unproven. Print the test plate without supports and inspect them. That is what the plate is for.

### 6. What the test plate cannot tell us

Gravity seating and the stall cases, pin sag under the real tray weight, bowing of the full-size cheeks, counter friction, cabinet sliding, and long-term creep beyond the proposed 24 hour dwell. It does establish sponge fit, file pull force, pilot hole size, whether the tracks and tips print, whether the tongues survive, and the release torque at both ends. Spring only, with no cabinet gravity, I expect about 9 to 17 N.mm leaving closed and 28 to 55 N.mm leaving open, which is 0.2 to 0.35 N and 0.55 to 1.1 N on a cord at the 50 mm hole.

## Before spending filament, in order of benefit against disruption

1. Measure a real sponge with a ruler: width, height, thickness, and the fan outline. Free. If it is far from 53 x 48 x 20 the pocket half of the plate is wasted.
2. Print 00-Both-Tests, no brim, no supports.
3. Measure file pull force on the pocket coupon, at least ten pulls, centre and end of the row.
4. Measure release torque on the click fixture with a weight on a cord at the 50 mm hole.
5. Relieve the pad tip by 0.5 mm (finding 1). One line of CAD, dock only.
6. Only then print the tray, dock and cheek.

## What would change my decisions

- Sponge size differs by more than about 1 mm: pockets must be resized before the cabinet. Tray geometry changes, mechanism does not.
- File pull force above about 0.9 N: the concept needs a hand on the hood during withdrawal, or more hold and a grippier base, which the constraints currently rule out. Discuss before printing.
- Fixture release torque outside 0.6 to 1.6 times the calculated range, tongues whitening, or tips printing as blobs: revise the spring before the cabinet.
- All within range: print the cabinet.
