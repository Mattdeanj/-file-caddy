#!/bin/bash
# Generic PrusaSlicer proxy slices (not A1 machine code). Second pass with supports on shows where support would be wanted.
set -eu
mkdir -p tmp
for f in print/*.3mf; do
 n=$(basename "$f" .3mf)
 for sup in 0 1; do
  "${SLICER:-prusa-slicer}" --load proxy.ini --center 128,128 --support-material=$sup --support-material-threshold 40 --export-gcode --output "tmp/$n-s$sup.gcode" "$f" > "tmp/$n-s$sup.log" 2>&1 || { cat "tmp/$n-s$sup.log"; exit 1; }
  echo "$n supports=$sup $(grep -E '^; filament used \[g\]' tmp/$n-s$sup.gcode) $(grep -E 'estimated printing time \(normal' tmp/$n-s$sup.gcode) warnings=$(grep -ci warning tmp/$n-s$sup.log || true)"
 done
done

