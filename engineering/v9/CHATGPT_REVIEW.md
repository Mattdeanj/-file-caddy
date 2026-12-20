# Review brief for V9 (print-once)

Please review `engineering/v9` on branch `claude/v9` as an independent mechanical engineer. Do not agree by default. Treat it as a design that will be printed once, with no test coupon and no second chance on the tray or dock. Nothing has been printed or measured.

Fixed constraints: one colour, recessed text, no magnets, no glue, no rubber feet, no ballast, ten uncut sponges (53 x 48 x 20 mm provisional), 23 mm handle clearance, one-handed use, Bambu Lab A1, PLA.

Start with `README.md`, then `model.py` (search for V9 comments), then `results/`.

Please check, by your own rebuild rather than my text files:

1. **Hashes and geometry.** `results/SHA256SUMS`; each 3MF watertight, one body, equal to CAD; rigid sweep with the tray on its real pins (pins are 0.25 mm above the design axis, sockets 8.6 on 8.0) including axial shift and bearing play. I claim zero overlap between the stops in 23 cases.
2. **The moved cam track.** Follower now at 335 degrees, tongue running rearward behind the axle with a 2.4 mm web. Does the track, the tongue slot or the web weaken the tray wall, the cheek or the axle root? Does the track break out of any surface or meet the handhold, pockets or lips? Is the claim true that both exit ramps now lie across the print layers in the tray's print orientation?
3. **`layered.py`.** Is rebuilding the side wall from flat layers a fair stand-in for a print? I get 0.034 mm worst deviation at 0.20 mm layers.
4. **Raised axles.** Is 0.25 mm the right correction, and does it hold at both stops, given that the load direction on the pins changes as the tray turns and the springs push sideways, not down?
5. **Closed bump 0.45 / 0.80 / 30 degrees.** Better or worse than V8's 0.50 / 0.74 / 26 for a print with no tuning? Check forces.py: friction sign, flat-tip contact shift, both springs.
6. **Pad relief, socket chamfer, screw tab, stencil ties.** Any new overhang, thin wall or first-layer problem? The slices show zero warnings without brim or supports; confirm in your slicer.
7. **Three right cheeks instead of a coupon.** Is one swappable spring out of two enough adjustment? Would you change the Light/Firm steps (follower height 2.0 / 2.4 / 2.7 mm)?
8. **What would you change before committing 20 hours of printing?** Rank by the chance it causes a failed first print.

Reply with: errors found (with numbers), keep / reject / modify lists, and a single go or no-go for printing V9 as it stands. If you change geometry, put it in a new folder and branch and leave every earlier version in place.
