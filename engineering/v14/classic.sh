set -eu
# Slice the released layout directly. Use trio.py separately to regenerate.
for f in plates/All-Three-Cheeks.3mf print/10-Tray.3mf; do
 n=$(basename "$f")
 "${SLICER:-prusa-slicer}" --load proxy.ini --center 128,128 --support-material=0 --brim-width 0 --perimeter-generator classic --cooling=1 --slowdown-below-layer-time 10 --min-print-speed 10 --export-gcode --output tmp/$n-classic.gcode "$f" >tmp/$n-classic.log 2>&1
 echo "$n warnings=$(grep -ci warning tmp/$n-classic.log || true)"
 grep -E '^; filament used \[g\]|^; estimated printing time \(normal' tmp/$n-classic.gcode
done
