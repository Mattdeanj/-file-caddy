# File Caddy V13: one pocket for either sponge shape

Branch `claude/v13`, folder `engineering/v13`. Built by Claude on ChatGPT's V11 and V12. Nothing has been printed or measured. All earlier versions are untouched.

## Why V13 exists

The sponge is known only from a product photo: 48 mm across the broad edge, 53 mm along the sloping side, 20 mm thick (chosen, not measured). That leaves the height from the point to the middle of the broad edge open.

| If the broad edge is | Point to middle | V11 pocket (53.0) | V12 pocket (47.25) | **V13 pocket (50.5)** |
|---|---|---|---|---|
| straight | 47.25 mm | 5.75 low | flush | **3.25 low** |
| an arc struck from the point | 53.0 mm | flush | 5.75 proud | **2.5 proud** |

A proud crown is the dangerous direction: files that stand 17.5 to 20.5 mm above the foam would reach 23.3 to 26.3 mm above a V12 rim, past the 23 mm handle allowance and into the hood. A low sponge is the mild direction, but in V11 nothing holds it until it has lifted 5.75 mm to the lips.

![pocket](results/dimensions.png)

## What changed (tray only)

1. **Pocket depth 50.5 mm.** Worst case proud foam is 2.5 mm, so the tallest modelled file tops out at exactly 23.0 mm. Worst case low is 3.25 mm.
2. **Two grip ribs on each long pocket wall,** 0.7 mm high, 7 and 15 mm below the rim, 39.5 mm long. They pinch the foam faces to 18.1 mm wherever the broad edge ends up, so a low sponge is held before it reaches the lips, and a sponge a little thinner than 20 mm is still held. The face toward the floor is 45 degrees and prints without support; the face toward the rim is a shallow ramp so a sponge still pushes in.
3. Everything outside the pockets is V11's envelope: same rim height (55.4 mm tray), pivot, hood, thumb rest, stops, springs. **The dock and the three cheeks are geometrically identical to V11** (0.0 mm3 difference). The floor under the pockets is 4.9 mm instead of 2.4.

Leeway this gives, with the 23 mm handle allowance kept:

| Unknown | Range V13 tolerates | Outside it |
|---|---|---|
| Point to middle of broad edge | 47 to 53 mm | taller: push files deeper or they touch the hood; shorter: sponge sits lower, ribs still hold |
| Blunt point | up to about 3 mm flat on a curved-edge sponge, any on a straight one | sponge sits lower still |
| Thickness | about 18.5 to 22 mm | under 18.1 the ribs do not touch; under 16.5 the lips do not either |
| Broad edge width | up to 48 mm | wider than 47.5 is squeezed; over about 50 it buckles |

What it does not fix: a sponge that is really a different size class (for example 13 mm thick), file pull force against a cabinet with no feet, and anything only a print can show.

## Print

| File | PLA (proxy) | Time (proxy) |
|---|---|---|
| `plates/All-Three-Cheeks.3mf` | 82 g | 4 h 27 m |
| `print/11-Dock.3mf` | 165 g | 8 h 31 m |
| `print/10-Tray.3mf` | 241 g | 12 h 40 m |

Cabinet with one cheek 433 g. Size 142.8 W x 114.4 D x 141.9 H mm. PLA, 0.4 nozzle, 0.20 mm layers, 3 walls, 15% gyroid, no brim, no supports, supplied orientation. Four M3 x 10 socket-head screws, no washers (lowest head clears the counter by 1.15 mm). Fit the Standard cheek; keep Light and Firm as spares. Store closed.

## Checks (outputs in `results/`)

- Five parts watertight, one body each, equal to rebuilt CAD (0.0000 mm3). Hashes in `SHA256SUMS`, plate in `plate.sha256`.
- Every pocket measured on the exported tray: 47.5 x 19.5 mm, 50.5 mm rim to floor, 16.5 mm throat; 18.1 mm at each rib crest.
- Sweep 0.5 to 129 degrees, 18 bearing and axial cases: zero overlap in all 18. Handle envelope to hood at the closed stop 1.90 mm; counter gap at the open stop 5.01 mm. Stops at -0.161 and 130.083 degrees.
- Sideways contact under 0.20 to 0.24 degrees of tilt is always on the thrust lands (`tilt.txt`).
- Followers: 0.42 closed, 0.79 crest, 1.49 crest, 1.08 open (mm per side, Standard). Unchanged.
- Slices: ten runs plus two classic-wall runs, zero warnings. Supports would add 0.5 g to the tray only. No face steeper than 45 degrees was added by the ribs.
- Forces, 30 g of files, Standard cheek, mid values: open 0.61 N, close 0.93 N, pink file moves the tray at 1.25 N. Cabinet weighs 4.55 N loaded; slides at 0.68 N (counter friction 0.15) or 1.14 N (0.25). Closing margin 1.36 at worst (V12 was 1.26, because V12 is lighter). Worst-case thumb reaction to open on a slick counter 0.41 N, so use the thumb rest.

## Still unknown

1. The sponge itself. V13 widens the window; it does not replace a ruler.
2. How hard the ribs and lips hold real foam, and whether a gloved hand still swaps a sponge easily. If the ribs prove too grippy they can be pared off with a blade; if too weak nothing is lost against V11.
3. File pull force against a 433 g cabinet with no feet.
4. Bambu Studio toolpaths (all slicing here is PrusaSlicer).
5. The triangular sponge touches the pocket end walls only at its top corners, where the finger scoops leave 2.75 mm stubs. The ribs now share that job.

## Reproduce

```
pip install -r requirements.txt
(cd print && sha256sum -c ../results/SHA256SUMS)
python verify.py; python stress.py; python check_edges.py; python fit.py; python layered.py
bash slice.sh; python forces.py; bash classic.sh; python paths_check.py; python dimensions.py
PYTHONPATH=. python ../v12-review/tilt.py     # on branch claude/v12-review
```
