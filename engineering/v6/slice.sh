#!/bin/bash
set -eu
mkdir -p tmp
for f in print/*.3mf; do
 n=$(basename "$f" .3mf)
 "${SLICER:-prusa-slicer}" --load proxy.ini --center 128,128 --export-gcode --output "tmp/$n.gcode" "$f" > "tmp/$n.log" 2>&1 || { cat "tmp/$n.log"; exit 1; }
 grep -E 'estimated printing time|filament used \[g\]' "tmp/$n.gcode"
done
