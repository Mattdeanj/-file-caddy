# File Caddy V14

A single-color, three-piece rotating organizer for ten uncut endodontic ring sponges. Closed dimensions are approximately 142.8 × 114.45 × 141.92 mm. The tray turns 130° and presents the handles 40° toward the operator. Integral PLA detents, recessed lettering and four M3 × 10 mm screws. No separate pins, ballast, glue, magnets or added feet.

[Print and assembly guide](PRINT.md) · [Engineering report](REPORT.md) · [Independent review prompt](CLAUDE_HANDOFF.md) · [Previous version](../v13/README.md)

## Print these three plates once

| Plate | Purpose |
|---|---|
| [All three cheeks](plates/All-Three-Cheeks.3mf) | Standard at front left, Light at rear left, Firm on the right. Install Standard first. |
| [Dock](print/11-Dock.3mf) | Stationary housing with left axle and spring. |
| [Tray](print/10-Tray.3mf) | Revised V14 pockets, 51.5 mm deep, grip ribs at 9 and 17 mm. |

The individual cheek files in [print](print/) are alternatives to the combined plate. The V13 dock, cheeks and cheek layout are identical to V14. Use the V14 tray. These are mesh-only files. Slice in Bambu Studio for the A1 at 100% in the supplied orientations.

**Before committing to the tray**, check a representative sponge and a loaded file if available. The working assumption is a 48 mm straight span with 53 mm sloping sides and 20 mm thickness. Measure projection from the plastic rim, including the highest foam, stopper and handle. Aim for 22 mm or less, with a hard design limit of 23 mm. No physical prototype has been tested.

## Reproduce the release

Use Python 3.12 with DejaVu Sans Bold, PrusaSlicer 2.9.2 and the sibling V13 directory from this branch. Set SLICER if the binary is outside PATH. Run from engineering/v14 in a clean checkout. Allow space for temporary G-code. Compare hashes before regenerating. Re-exported ZIP timestamps, triangulation or text outlines can differ between systems.

~~~sh
set -e
python -m pip install -r requirements.txt
(cd print && sha256sum -c ../results/SHA256SUMS)
sha256sum -c results/plate.sha256
mkdir -p tmp/rebuilt
(cd tmp/rebuilt && python ../../build.py)
python audit.py
python compare.py
python fit.py
python verify.py
python stress.py
python check_edges.py
python layered.py
bash slice.sh
bash classic.sh
python ribs_slice.py
python paths_check.py
python forces.py
~~~

The committed 3MF exports are the print reference. `build.py` regenerates five standalone meshes. To regenerate the optional combined plate in the temporary rebuild, run (cd tmp/rebuilt && python ../../trio.py). The release deliberately reuses the verified V13 combined layout and unchanged individual meshes. See [verification logs](results/).
