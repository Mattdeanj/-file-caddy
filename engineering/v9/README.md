# File Caddy V9: print-once proposal

Branch `claude/v9`, folder `engineering/v9`. Built on V8 (`codex/file-caddy-v8`) after my V8 review (`claude/v8-review`) and an outside review by Gemini. Nothing in this project has been printed or measured. V9 is written on the assumption that there is **no test print**: the first thing that comes off the printer is the cabinet. All earlier versions stay in the repository untouched.

Constraints kept: one filament colour, recessed lettering, no magnets, no glue, no rubber feet, no added ballast, ten uncut sponges (provisional 53 x 48 x 20 mm), 23 mm handle clearance, one-handed use, Bambu Lab A1.

![sections](results/sections.png)

## What to print

| File | Part | PLA | Time (PrusaSlicer proxy) |
|---|---|---|---|
| `print/10-Tray.3mf` | tray with ten pockets | 230 g | 11 h 53 m |
| `print/11-Dock.3mf` | base, hood, left cheek | 163 g | 8 h 4 m |
| `print/12-Cheek-Standard.3mf` | right cheek, print this one | 26 g | 1 h 25 m |
| `print/12-Cheek-Light.3mf`, `12-Cheek-Firm.3mf` | spare right cheeks, only if the feel is wrong | 26 g each | 1 h 25 m |

Plus four M3 x 10 socket-head screws, no washers (the low front screw has no room for one).

Settings: PLA, 0.4 mm nozzle, 0.20 mm layers, 3 walls, 15% infill, **supports off, brim off**, keep the orientation in the file. Assembly: drop the tray's left socket over the left pin, close the right cheek over the right pin, four screws.

## What changed from V8, and why

1. **No test plate.** V8's plan was a 74 g plate first, then the cabinet. With no test print allowed, the adjustability moves into the product: the right cheek is a 26 g, 85 minute part that carries one of the two springs and screws on. If the click is too stiff or too weak, reprint only that cheek (Light or Firm).
2. **Cam track turned 90 degrees (follower at 335 instead of 245 degrees).** Gemini's point, and it was right: in V8 the short steep exit ramps ran up the print Z axis, so the closed bump (0.24 mm tall) was built from two or three 0.2 mm layers. In V9 the follower sits behind the axle, so both exit ramps lie across the layers and the nozzle traces their profile in X-Y. `layered.py` rebuilds the tray side wall from flat 0.20 mm layers and re-measures the detent: worst deviation 0.034 mm, bump rise 0.35 mm against 0.37 ideal (0.049 mm at 0.28 layers, 0.020 at 0.12).
3. **Closed bump made taller.** Preload 0.45 mm, crest 0.80 mm, 30 degree exit (V8: 0.50, 0.74, 26). The rise is 0.37 mm instead of 0.24 mm, so ordinary print error is a smaller share of it.
4. **Axles raised 0.25 mm.** The 8.6 mm sockets hang on 8.0 mm pins, so the tray sits 0.3 mm low. With the follower in its new place that sag would have eaten a third of the closed preload. The pins are now drawn 0.25 mm above the design axis so the hanging tray is on-axis.
5. **Base pad relieved 0.6 mm** under the closed tray (my V8 finding: the sagged tray rested on the pad tip instead of the closed stop).
6. **Socket mouths chamfered 0.7 mm** (Gemini: the right axle's root flare grazed the socket mouth with the tray hard over; I had measured 0.17 mm3).
7. **Low front screw tab widened,** and the no-washer note added.
8. **Lettering has stencil ties.** The islands inside e, a, d, d were loose first-layer dots; the slicer flagged the tray for low bed adhesion with the brim off. Ties 1.0 mm wide join them to the face. Warning gone.

Unchanged from V7/V8: pivot 19 mm behind the front face and 48 mm from the tray top, 130 degree swing, housing, hood envelope, lips, one soft tongue (6 x 2.2 x 40 mm) in each cheek.

## Checks (all on the exported print files; outputs in `results/`)

- `SHA256SUMS`: five files. `verify.py`: every part watertight, one body, identical to rebuilt CAD (0.0000 mm3 difference).
- Size 152.0 W x 109.9 D x 136.3 H mm closed, 156 mm deep while swinging.
- Rigid sweep 0.5 to 129 degrees in 0.5 degree steps, for the tray hanging on its pins, centred, shifted 0.5 mm either way along the axle, and pushed to the limit of the bearing play in the listed directions: **0.0000 mm3 overlap in all 18 cases.** Handle envelope to hood 1.58 to 2.12 mm. Counter gap at least 5.5 mm.
- Hard stops at -0.16 and 130.08 degrees.
- Follower deflection per side, Standard: 0.42 closed, 0.79 crest at 3.75 degrees, clear from 24 to 99 degrees, 1.49 crest at 124.75 degrees, 1.08 open. Left and right identical. Light: 0.22 / 0.59 / 1.29 / 0.88. Firm: 0.57 / 0.94 / 1.64 / 1.23.
- Preload stays positive at both stops in every bearing-play case, and with both followers printed 0.3 mm short (0.10 closed, 0.77 open). One spring can unload if the tray sits against a cheek and the followers are short; the other then carries it.
- Spring strain 0.09% at closed rest, 0.22% at open rest, 0.31% at the open crest, 0.41% forced hard over.
- Slices: ten runs (five parts, supports off and on), zero warnings. Supports at 40 degrees would add 0.46 g to the tray only, so they are not needed.
- `forces.py`, 30 g of files, spring modulus 2400 / 3000 / 3500 MPa:

| | low | mid | high | whole envelope* |
|---|---|---|---|---|
| open: push on the finger pocket | 0.43 | 0.52 | 0.59 N | 0.38 to 0.68 |
| close: lift on the front lip | 0.71 | 0.90 | 1.06 N | 0.61 to 1.16 |
| pull along a pink file before the tray moves | 0.95 | 1.17 | 1.35 N | 0.80 to 1.51 |
| push on a rotary file before the tray moves | 1.51 | 1.91 | 2.25 N | 1.30 to 2.46 |

\* empty to 60 g, load at the back, +/-0.4 mm follower error, 25% creep, bearing drag 0 to 5 N.mm.

Cabinet limits (420 g printed, no feet): the front lifts at 1.55 to 1.71 N on the lip, so the worst-case margin on closing is 1.34x. It slides at 1.10 N on a counter with friction 0.25, or 0.66 N at 0.15. Gravity alone holds the tray closed (12.7 N.mm) and open (24.6 N.mm) and reverses at 30.6 degrees, so the cabinet still works if a spring is weak.

## What a calculation cannot tell you

These are the honest risks of printing once.

1. **Sponge size.** 53 x 48 x 20 mm is still an estimate. If the real sponge is more than about 1 mm different, the pockets are wrong and the 12 hour tray is scrap. A ruler on one sponge before printing costs nothing.
2. **File pull force from the foam is unknown.** The tray stays put up to about 1 N on a pink file and the cabinet slides at 0.7 to 1.3 N. I expect fine hand files to come out well below that, because an 06 to 15 file buckles at a few tenths of a newton, but that is reasoning, not a measurement. If files grip harder, the other hand has to steady the cabinet. No spring setting fixes that without feet or ballast.
3. **Close-lift margin is 1.34x at worst.** A stiff printed pivot could make the front lift before the tray clicks shut. Fit the Light cheek if so.
4. **The last few degrees may need a nudge.** Friction on the entry ramps can hold the tray up to 6 to 8 N.mm short of the stop (about 0.1 N at the hand). It will not always fall home by itself.
5. **The left spring is part of the 8 hour dock.** If it prints badly it cannot be swapped. The right cheek alone can still hold the tray.
6. **Creep.** PLA under 0.22% strain at open rest will relax. Store it closed (0.09%). PETG creeps less if this turns out to matter.
7. **Fit of printed surfaces** (1.0 mm follower tip, V-groove, 0.3 mm bearing clearance) is proven only in the slicer.
8. **Horizontal storage** of files when closed has not been confirmed as acceptable.

## Reproduce

```
pip install -r requirements.txt
python build.py      # writes print/ and results/SHA256SUMS
python verify.py     # results/verify.txt
python layered.py    # results/layered.txt
python forces.py     # results/forces.txt
./slice.sh           # needs prusa-slicer; results/slices.txt
python figure.py     # results/sections.png
```
