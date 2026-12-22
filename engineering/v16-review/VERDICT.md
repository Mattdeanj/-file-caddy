# File Caddy V16 · Claude's independent review

Reviewed: branch `codex/file-caddy-v16`, commit `addb7c4`, `engineering/v16`. Review only, nothing changed.
Script: `chk.py` (run from `engineering/v16` with `PYTHONPATH=.`).

## Recommendation

**PRINT V16.** Print the three-cheek plate, the V16 dock and the tray (the tray is the V14 tray, byte-identical).
Have two M3 x 10 socket-head screws on hand. Try the Standard cheek first. If the twist is tight in the last
2 degrees, the tab does not return, or a post is damaged, do not force it: take it off and fit Rescue.

No change is strictly necessary.

## Does the Rescue cheek remove the scrapped-dock risk? Yes

| Check | Result |
|---|---|
| Rescue fits with all three posts and the keeper intact | 0.99 mm clear of every head, 1.45 mm clear of the keeper, zero overlap with the dock; straight entry, no twist, no trimming |
| Screw pilots independent of the posts | (-5.6, -56.6) and (65.4, 40.0); 8.8 mm and 13.2 mm from the nearest post |
| Bore stock | solid to 2.85 mm radius over the full 7 mm engagement on both (1.55 mm wall minimum; lower bore still 99.9% solid at 3.2 mm) |
| Screw head seats | both 5.5 mm heads fully supported; lower head 0.72 mm above the counter; cheek ligament 1.72 mm (lower) and 2.64 mm (upper) |
| Tray motion with screws and heads in place | ChatGPT's sweep rerun: PASS, minimum handle gap 1.59 mm, same as V14 |
| Plate contents | Standard, Rescue, Firm (matched by volume and face count); Light is only in `print/` |
| One dock serves both cheeks | the dock built for Rescue and for Standard is the same solid (0.0 mm3 difference) |

Rescue fails only if the first cheek is jammed on so hard that it cannot be removed, or a screw boss splits.
The first is avoided by not forcing the twist. The second is the same risk V14 carries on four bosses.

Limits of two screws: they are 119.9 mm apart, the pivot sits 29 mm off the line between them and the spring
follower 16 mm. The largest steady prying load is the spring reaction, at most 1.7 N, about 50 N.mm.
Two snugged M3 screws hold that with a large margin. It is less stiff than V14's four, but adequate.

## Twist lock: what improved over V15

| | V15 | V16 |
|---|---|---|
| Radial clearance at seat | 0.25 / 0.25 / 0.25 | 0.35 / 0.45 / 0.45 |
| Three-post misfit allowed after 0.175 mm print loss per side | 0.32 mm | 0.99 mm (against about 0.165 mm expected scatter) |
| Slot entry | square | 0.60 mm flare, narrowing over the last 5.45 deg |
| Axial take-up at seat | 0.25 | 0.22 (0.44 at 2 deg, 0.77 at 5 deg) |
| Neck root | sharp | 0.75 mm radius |
| Entry angle window | 14 deg up | 12.5 deg up |
| Fallback if it fails | none | Rescue cheek |

Radial binding between the three posts is no longer a realistic failure. The remaining tight spot is axial:
0.22 mm at the seat against a typical stack of about 0.14 mm (0.23 worst case). If that goes wrong the cheek
stops about 1 degree short and the latch (contact at 0.41 deg) does not engage. That is now a "use Rescue" outcome,
not a scrapped part.

Unchanged from V15 and still true: the cheek is not clamped in twist mode, so it sits about 0.22 mm out and the
detent is about 8% lighter (Firm cancels it); if the latch is not returned the top head frees at 5 deg of reverse turn,
so check the tab. Head overlap at lock is 15.4 / 14.2 / 14.3 mm2 (was 17.6).

## Reproduced

- Hashes for all six parts and the plate: OK. Rebuild from `model.py`: dock and four cheeks 0.0 mm3 different; tray 0.07 mm3 (lettering font, as in every round).
- Slices (PrusaSlicer 2.7.2 proxy): dock 165.37 g, Rescue 26.39 g, Standard 25.84 g, 0 warnings.
- All three post roots and both bores stand on solid material.

## V14 vs V15 vs V16 for one attempt

- **V15**: screwless only, no fallback. Hold (previous verdict).
- **V14**: four screws, most rigid, nothing new to go wrong.
- **V16**: screwless if it works, and its worst case is a two-screw cabinet close to V14. It costs nothing extra to try.

Not checked by anyone: real A1 toolpaths in Bambu Studio, screw torque in printed PLA, sponge size, file pull force.
