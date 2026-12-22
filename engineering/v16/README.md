# File Caddy V16 · Twist lock with screw backup

Start with **Standard**. It turns 16° under three posts and clicks against a fixed block. If the lock binds, a post fails or the tab fails to return, use the **Rescue** cheek with two M3 × 10 mm socket-head screws. The third position on the same plate carries Firm for a stronger tray detent. No fourth assembly component is needed. The cabinet uses one cheek at a time.

[Print and assembly instructions](PRINT.md) · [Engineering report](REPORT.md) · [Independent review](CLAUDE_HANDOFF.md) · [V15](../v15/README.md)

![Both assembly methods](results/assembly.png)

## Print once on the A1

| Order | Plate | Proxy PLA | Proxy time |
|---|---|---:|---:|
| 1 | [Standard, Rescue and Firm](plates/All-Three-Cheeks.3mf) | 78.02 g | 4 h 13 min |
| 2 | [Hybrid dock](print/11-Dock.3mf) | 165.37 g | 8 h 39 min |
| 3 | [Tray](print/10-Tray.3mf) | 240.80 g | 12 h 48 min |

Total about 484 g and 25 h 40 min. Keep the supplied orientations. Single PLA, 0.4 mm nozzle, 0.20 mm layers, smooth plate, no supports or brim. The 3MFs hold meshes only. Set and preview the cooling slowdown in Bambu Studio. Use a 10 s target for the dock and cheeks. See [PRINT.md](PRINT.md) for details.

V14 and V15 trays are interchangeable with V16. Match the V16 dock to a V16 cheek. The [individual files](print/) include the optional Light variant. The assembly check is a simulation. Nothing has been physically printed or clinically validated.

## Reproduction

Use Python 3.12 with DejaVu Sans Bold and PrusaSlicer 2.9.2. Set SLICER if needed. Use a clean checkout with sibling engineering/v14. Check hashes first. Run from engineering/v16. Rebuilding in a temporary directory keeps the release files intact even when ZIP timestamps differ.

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
python ramps.py
python rescue.py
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
python cooling.py
python forces.py
python guide.py
~~~

The two cheek mechanisms are tested separately. The rescue sweep includes screw geometry and intact posts. See [results](results/).
