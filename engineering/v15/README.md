# File Caddy V15 · Screwless prototype

Three printed parts. The right cheek seats axially on the tray axle socket and turns 16° under three headed posts. A thumb-operated latch blocks reverse rotation. The assembled cabinet is about 145.6 mm wide including the heads, 114.45 deep and 141.92 high. The tray is the exact [V14](../v14/README.md) export. Use the V15 dock and cheek as a pair.

[Print and assembly instructions](PRINT.md) · [Engineering review](REPORT.md) · [Claude handoff](CLAUDE_HANDOFF.md)

![Side view of twist and latch](results/assembly.png)

## A1 print set

| Order | Mesh-only 3MF | PLA estimate | Proxy time |
|---|---|---:|---:|
| 1 | [Three cheeks](plates/All-Three-Cheeks.3mf) | 77.79 g | 4 h 13 min |
| 2 | [Screwless dock](print/11-Dock.3mf) | 165.06 g | 8 h 33 min |
| 3 | [Tray](print/10-Tray.3mf) | 240.80 g | 12 h 48 min |

The optional individual cheek meshes in print/ replace the combined plate if using only one. Install Standard first. The two spares change file-tray detent force. All three share the same locking geometry. File, foam and latch behavior remain unmeasured. Preview in Bambu Studio and bench-test empty before loading.

## Reproduction

Use the full branch with sibling engineering/v14. Python 3.12, DejaVu Sans Bold and PrusaSlicer 2.9.2 were used. Set SLICER to your executable if needed. In a clean checkout from engineering/v15 run the following. Check hashes before regenerating because 3MF timestamps can change.

~~~sh
set -e
python -m pip install -r requirements.txt
(cd print && sha256sum -c ../results/SHA256SUMS)
sha256sum -c results/plate.sha256
mkdir -p tmp/rebuild
(cd tmp/rebuild && python ../../build.py && python ../../trio.py)
python recheck.py
python audit.py
python fit.py
python lock_check.py
python registration.py
python verify.py
python stress.py
python check_edges.py
python layered.py
bash slice.sh
bash classic.sh
python paths_check.py
python ribs_slice.py
python lock_slice.py
python forces.py
python guide.py
~~~

Logs are in [results](results/). Tests on the supplied meshes run in the release folder. The temporary rebuild isolates fresh exports.
