# Independent review requested for File Caddy V8

Review branch codex/file-caddy-v8, engineering/v8. Parent 213e900 includes the prior independent V7 review. Keep all versions. Please review before changing geometry. No part has been printed. Preserve one-handed operation, ten uncut sponges, one color, A1, no magnets, glue, feet or ballast.

1. Read README.md, then ../v7/README.md and ../v7-review/README.md. Inspect model.py, build.py and plate.py, all six print files, results and verification scripts. Verify published hashes before regenerating. Identify missing files explicitly.
2. Independently reconstruct the actual print poses. Check the extended upper and lower flanges through the entire sweep, including off-axis pin motion, side rubbing and overtravel contact. Could the longer top lip strike a stop, interfere with the grip or create a printing problem? Check the housing and both coupon assemblies for insertion and screw access.
3. Challenge the 24-direction preload test. Combine real axial offsets, radial clearance, tip printing error, creep and wall compliance. Is 0.50 mm closed preload worth the lower energy barrier and increased storage load? Check both contacts on the actual triangles. Test whether one side can jam even with an acceptable sum.
4. Verify 00 contains the intended five bodies and 02 reproduces both stop angles and cam contact. Check the 50 mm lever, force direction, pin bias, pilot gauge and print orientations. Explain what the coupon cannot establish.
5. Recompute opening, closing, file forces, counter stability and ramp work independently. Use the actual extended lip and row arms. Include outer-row offsets, partial loads and off-axis pulls. Check the 23 mm envelope. File working length is distinct from exposed projection. The 53 × 48 × 20 mm foam size remains provisional.
6. Inspect unsupported grooves, follower flat, slot brims, flange backing and fixture stops in an independent slicer if possible. Clearly separate CAD, estimates and physical unknowns.

Give separate go/no-go decisions for 00-Both-Tests and the complete cabinet. Rank concrete corrections by benefit versus disruption. State what measured evidence would change your decisions. Use a new branch and folder for any follow-up work.
