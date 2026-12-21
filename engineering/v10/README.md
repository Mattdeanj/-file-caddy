# File Caddy V10

A three-piece rotating file cabinet for ten intact ring sponges. The fixed hood now has a thumb rest. Two integral thrust lands keep the broad side faces farther apart while preserving the original pivot engagement. The hand-file colors come from the instruments. All printed parts use one color.

**Status • Engineering prototype awaiting independent review and sponge measurements.** No coupon is required by this release. A single print cannot resolve an unknown sponge size in advance. Hold the full print until the uncut sponge and exposed instruments are measured. No clinical, cleaning or disinfection validation has been performed.

[Engineering report](REPORT.md) · [Review brief](CLAUDE_HANDOFF.md) · [Hashes](results/SHA256SUMS) · [V9](../v9/README.md)

| Working position | Closed position |
|---|---|
| ![CAD of loaded tray](results/open.jpg) | ![CAD of closed cabinet](results/closed.jpg) |

The illustrations use the CAD bodies with representative sponges, instruments and screw heads. They show nominal poses with undeformed springs. They do not establish glove access, real foam fit or retention.

## Parts for one cabinet

| File | PLA | Proxy time |
|---|---:|---:|
| [10-Tray.3mf](print/10-Tray.3mf) | 230.14 g | 11 h 57 min |
| [11-Dock.3mf](print/11-Dock.3mf) | 165.68 g | 8 h 19 min |
| [12-Cheek-Standard.3mf](print/12-Cheek-Standard.3mf) | 26.18 g | 1 h 26 min |
| **Total** | **422.00 g** | **21 h 42 min** |

Choose exactly one right cheek. Standard is the default. [Light](print/12-Cheek-Light.3mf) and [Firm](print/12-Cheek-Firm.3mf) are alternatives. Light may lose contact on one side at closure. Firm increases the risk of sliding or incomplete seating. Use all V10 parts together.

## Before spending the print

1. Measure the actual foam width, height, thickness, taper and where its widest part sits. Cavities are 52.5 wide, 48 deep and 19.5 thick with a 16.5 throat. A 30 × 27 × 13 mm sponge will not work. Do not cut foam to compensate.
2. Verify the tallest loaded projection including any proud foam, stopper, shaft and handle is at most 23 mm from the plastic rim. Confirm that the actual pattern of handles stays inside the modeled 17 mm strip per row. Try representative extractions with the actual foam and dummy instruments if possible.
3. Import the mesh-only 3MFs as geometry in Bambu Studio. Keep the supplied print poses, scale and part separation. Use the A1, smooth plate, single PLA, 0.4 nozzle, 0.20 mm first and subsequent layers, 3 walls, 6 top and bottom layers, 15% gyroid. Start with brim and supports off. Inspect the actual layer preview for isolated lettering, cam seams, groove roofs, flexure slots, rail and follower tips. Keep the seams off contact faces. Check the base stays flat. No printer G-code is supplied.

## Assembly and use

1. Use four M3 × 10 mm socket-head screws without washers. The 3 mm cheek has 3.4 mm holes, the dock 2.6 mm pilots about 8 mm deep. Verify head clearance at the low front screw. Remove loose strings and confirm both tongues return freely.
2. Set the dock left outside face down. Place the tray about 60–75° open. Slide the left socket onto its pin with the follower aligned in the track. Fit the right cheek with the pin entering the socket and both tips in the free part of their tracks. Do not pry against the springs.
3. Start all four screws by hand and tighten gradually in a cross pattern. Stop if the pilot splits, strips or the motion tightens. Verify both hard stops and free mid-travel before loading.
4. With the operator facing the cabinet, load 21 mm files on the left and 25 mm on the right. Front to rear when open, use 06 pink, 08 gray, 10 purple, 15 white, then rotary. Press the fixed ridge rearward with the thumb while pulling the tray recess forward with a finger. Lift the front lip to close. Keep fingers out of the moving seam. Check full seating manually.
5. Bench-test empty, full and uneven loads. Stop if it slides during extraction, tips, binds, ejects foam, scrapes the counter or fails to seat. Check whitening, cracks, relaxation and screw loosening. Store closed. Horizontal storage is intended. No transport latch is fitted.

## Reproduce from this directory

Use a clean working copy. Python 3.12, DejaVu Sans and PrusaSlicer 2.9.2 were used. Set SLICER to its executable if necessary. The optional render uses Blender 4.3.2.

~~~sh
set -e
python -m pip install -r requirements.txt
(cd print && sha256sum -c ../results/SHA256SUMS)
python verify.py
python stress.py
python check_edges.py
python layered.py
bash slice.sh
python paths_check.py
python forces.py
# Optional CAD views
python render.py
# Rebuild separately so the release archives are preserved
mkdir -p tmp/rebuild
(cd tmp/rebuild && python ../../build.py)
~~~

The verification imports solids.py and rebuilds CAD directly. The archive hash may change on regeneration. Compare solids, not ZIP timestamps. The analyses use release-specific dimensions. Recompute the pocket spacing, mass, arm lengths, throat and envelope if changing foam size.
