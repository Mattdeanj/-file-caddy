#!/bin/bash
# Generic PrusaSlicer proxy slices (not A1 machine code): no brim, with and without 40 degree supports.
set -eu
mkdir -p tmp
if [ "$#" = 0 ]; then set -- print/*.3mf; fi
for f in "$@"; do
 n=$(basename "$f" .3mf)
 for sup in 0 1; do
  "${SLICER:-prusa-slicer}" --load proxy.ini --cooling=1 --slowdown-below-layer-time 10 --min-print-speed 10 --brim-width 0 --center 128,128 --support-material=$sup --support-material-threshold 40 --export-gcode --output "tmp/$n-s$sup.gcode" "$f" > "tmp/$n-s$sup.log" 2>&1 || { cat "tmp/$n-s$sup.log"; exit 1; }
  echo "$n supports=$sup $(grep -E '^; filament used \[g\]' tmp/$n-s$sup.gcode) $(grep -E 'estimated printing time \(normal' tmp/$n-s$sup.gcode | cut -c1-58) warnings=$(grep -ci warning tmp/$n-s$sup.log || true)"
 done
done
