# File Caddy: design review brief

**For the reviewer.** This is a request for an independent engineering review of a 3D-printable product that has been designed and checked in CAD but never printed. Please read this brief, look at the renders in `renders/`, and read `cad/model.py` (about 190 lines, all dimensions in mm). Then tell us (1) anything that will not work, (2) anything that is likely to fail on the first print, and (3) improvements worth making. Please separate "this is wrong" from "this could be better", say how confident you are, and where you disagree with a number below, show your own working. Section 9 lists the specific questions we most want answered.

The design was produced by an AI assistant (Claude) working with the owner. The claims below are labelled as **measured in CAD**, **calculated**, or **assumed**. Nothing is measured on a physical part.

## 1. What it is for

An endodontist keeps hand files (ISO sizes 06, 08, 10, 15) and a rotary set (ProTaper Gold as the example) pushed into fan-shaped foam ring sponges. Today these live in a pencil box. The File Caddy replaces the box with a small enclosed cabinet that opens with one hand to present all ten sponges at once.

Owner's requirements:

- Ten uncut sponges, five rows by two columns. Left column 21 mm files, right column 25 mm. Front to back: 06, 08, 10, 15, rotary. Each row higher than the one in front.
- 15 to 20 mm of file handle exposed above the sponge.
- A sponge must stay put when a file is pulled out, but a gloved assistant must be able to swap a whole sponge.
- Enclosed when closed. Opens and closes one-handed. No lid overhead, nothing to remove and set down.
- Smallest practical counter footprint.
- Prints on a Bambu Lab A1 (256 mm cube), single colour, minimal supports, wipeable surfaces.
- Printed features preferred. Magnets and screws are acceptable.
- No rubber feet, no glue. Magnets are dropped in during a print pause.

## 2. The design: a "roll-over cradle"

The owner first asked for a bottom-hinged tilt-out drawer. A grid search over pivot positions (not in this repo) estimated that layout at roughly 118 mm deep closed, 183 mm open and 172 mm tall, with the centre of mass swinging far forward. The design instead uses a pivot at mid height.

- **Tray (rotor).** One part holding all ten sponge pockets in a flat 5 x 2 grid. Pocket 52.5 x 19.5 mm in plan, 48 mm deep, on a 2.4 mm floor. Dividers 2.0 mm, end walls 2.4 mm, outer side walls 9 mm with 6.5 mm finger scoops, and a 22 mm centre column between the two pocket columns.
- **Dock.** A base, a rear hood and two side cheeks. The left cheek is printed in one piece with the base and hood; the right cheek is a separate 3 mm plate held by four M3 x 10 screws.
- **Pivot.** Printed stub axles 8 mm in diameter on the cheeks run in 8.6 mm sockets in the tray sides. The axis is 24 mm behind the tray's front face and about 63.5 mm above the counter.
- **Closed.** The tray stands vertical. Its floor is the cabinet's front panel, the rows are stacked one above another, and the files lie horizontal pointing back into the hood.
- **Open.** The tray has turned 130 degrees. The pocket floor now faces down and back, the rows step up 13.8 mm for every 16.5 mm of run, and the files lean 40 degrees toward the operator.
- **Hood shape.** The hood and base cavity is the 2D swept area of the tray plus file handles over the whole rotation, grown by 1.5 mm, with a 2.6 mm wall around it.
- **Stops.** Closed: blocks inside the hood's side zones meet a lip on the tray rim. Open: the tray lands on a full-width pad on a 16 mm toe at the front of the base.
- **Handholds.** To open, a finger goes in a pocket 18 mm wide and 14 mm deep in the top of the tray's centre column and pulls forward. To close, a finger lifts an 8 mm lip on the tray's front edge.
- **Catches.** Four 6 x 3 mm neodymium discs in two pairs, all on the left side, each sealed inside the plastic. See section 5.
- **Sponge retention.** A 1.5 mm lip overhangs each long edge of every pocket (45 degree underside so it prints without support), leaving a 16.5 mm opening for a nominal 20 mm sponge. The pocket is 0.5 mm undersized in thickness and width for a light squeeze.
- **Branding.** "File Caddy" recessed 0.8 mm into the front face.

Overall size (measured in CAD): closed 152 wide (154 over the pivot bosses) x 104 deep including the toe x 146 high. Open 139 deep. The swing never exceeds 143 mm of depth.

## 3. What has been checked, and how

| Check | Method | Result | Kind |
|---|---|---|---|
| Tray and files clear the dock through the whole swing | 3D boolean intersection of tray + file handles against the dock every 2.5 degrees from 0 to 130 (`cad/build.py`) | 0.00 mm^3 interference at every step | Measured in CAD |
| Running clearance at the stops | Same script | 0.20 mm at the closed stop, 0.12 mm at the open pad | Measured in CAD |
| Tray clears the counter when open | Same script | Lowest point at least 4.5 mm up | Measured in CAD |
| Printed parts are valid solids | trimesh watertight and body-count check (`cad/build_print.py`) | All four parts watertight, one body each | Measured in CAD |
| Magnet cavities are where the pause heights say | Split each mesh into shells and read the cavity z range | Tray cavities at z 1.0 to 4.4 and 44.0 to 47.4; dock body cavities both at 4.8 to 11.2 | Measured in CAD |
| Screw bosses have material around them | 2D point-in-polygon with 3.2 mm margin | All four pass | Measured in CAD |
| Balance and tipping | Rigid-body sums in `cad/physics.py` | Section 4 | Calculated |
| Magnet force | Numeric integration of the charged-disc (Coulomb) model for two coaxial discs | Section 5 | Calculated |

Not checked: the 3MF files have not been opened in Bambu Studio. No slicing, no print-time or support estimate. No tolerance stack-up beyond the nominal gaps. No stress or fatigue analysis of the stub axles, lips or screw bosses.

## 4. Balance and forces (calculated)

Assumed masses: tray 198 g, sponges and files 30 g, dock 196 g, total about 423 g. The printed masses come from solid volume times an assumed effective density, not from a slicer.

- Closed, the loaded tray's centre of mass is 0.4 mm from the vertical through the pivot, so gravity neither opens nor closes it (about 1 N.mm).
- Gravity torque toward open rises to about 25 N.mm at 90 degrees and is about 20 N.mm at the open stop, so gravity helps hold it open.
- The whole unit's centre of mass stays 43 to 51 mm inside the edges of the counter contact patch in every position.
- Pushing a file into a sponge when open: the front three rows push the tray into its pad. The 15 row pushes against the catch with 10.3 N.mm per newton, and the rotary row with 31.8 N.mm per newton.
- Closing by lifting the lip (74 mm from the pivot): the front of the cabinet itself lifts if the finger force exceeds about 1.6 N.
- Opening by pulling in the top pocket (60 mm from the pivot, 123 mm above the counter): the cabinet tips above about 1.7 N. With no rubber feet and an assumed friction coefficient of 0.25 on a bare counter, it slides at about 1 N. (`physics.py` still prints the older 2.5 N figure for rubber feet at 0.6; the 1 N figure is 0.25 x 4.1 N by hand.)
- Pressing straight down on the front lip when open tips the cabinet above about 5.6 N.

## 5. Magnets (calculated)

An earlier version used eight magnets with pairs about 3 mm apart. The disc model gives about 2 N per pair at that distance for N52, which works out near 210 N.mm on the open catch and 280 N.mm on the closed one. Both are far above what the cabinet can react without sliding or lifting, so the layout was changed.

Current layout, N42 to N52 grade assumed:

| Catch | Face-to-face separation | Force per pair | Lever arm | Holding torque | Finger force to release |
|---|---|---|---|---|---|
| Open (tray underside to base pad) | 4.0 mm (1.0 tray skin + 2.9 pad skin + 0.12 gap) | 1.15 to 1.37 N | 53 mm | 61 to 73 N.mm | about 1.2 N at the lip, including gravity |
| Closed (tray rim lip to hood stop) | 7.0 mm (3.0 + 3.8 + 0.2) | 0.36 to 0.43 N | about 67 mm | 25 to 30 N.mm | about 0.45 N at the pocket |

With the open catch at about 67 N.mm plus 20 N.mm of gravity, the rotary row tolerates roughly 2.7 N of insertion force before the tray lifts off its pad.

Print-in procedure: the tray prints front face down and is paused at 4.4 mm and 47.4 mm, one magnet lying flat each time. The dock body prints left cheek down and is paused once at 11.2 mm for two magnets standing on edge in 6.4 x 6.4 x 3.4 mm slots. Flat cavities are 6.4 mm across and 3.4 mm deep. Layer height 0.2 mm.

Base magnets (added at the owner's request so the cabinet grips a steel instrument tray): four more 6 x 3 mm discs lie flat 0.8 mm above the underside of the base, two near the left side sealed in at the same 11.2 mm pause, and two near the right side in slots open to the joint face that the screwed-on right cheek closes. By the image method the pull on thick mild steel is about 4 N per magnet; on thin sheet it will be less, and on aluminium or austenitic stainless it is zero. Total magnets: eight.

Known weaknesses of this calculation: it treats the magnets as ideal uniformly magnetised discs, ignores the lateral offset between magnets as the tray seats, and has an uncertainty we put at 20 to 30 percent. Sealed magnets cannot be shimmed afterwards.

## 6. Printing plan

| Part | Orientation | Bounding box on the bed |
|---|---|---|
| Tray | Front face on the bed, pocket mouths up | 145 x 122 x 50 |
| Dock body (base + hood + left cheek) | Left cheek on the bed | 142 x 104 x 149 |
| Right cheek | Flat, stub axle up | 142 x 104 x 8 |
| Fit test | Three trial pockets A, B, C | 73 x 67 x 50 |

Screws go through 3.4 mm clearance holes in the right cheek into 2.6 mm pilot holes 8 mm deep in the edges of the dock body, self-tapping into the plastic.

## 7. Assumptions that are not verified

1. **Sponge size.** 53 wide x 48 high x 20 thick is the owner's provisional figure. The real fan outline has not been measured. The owner has said to assume fit-test pocket A (52.5 x 19.5, 1.5 mm lip) is right, but the test has not been printed.
2. **Handle exposure.** 20 mm of exposed handle plus 2 mm clearance is assumed for the longest file. The tallest real handle has not been measured.
3. **Horizontal storage.** When closed, files lie horizontal and rely on foam grip alone. Nobody has confirmed files stay put through repeated opening and closing.
4. **Masses** in section 4 are estimates.
5. **Friction coefficient** of 0.25 for printed plastic on a counter is a guess.
6. **Material.** PLA or PETG is assumed. The sterilisation or disinfection method is unknown, which could rule PLA out.
7. **Insertion force** of a file into the foam is unknown; the 2.7 N tolerance on the back row may or may not be enough.

## 8. Risks we already see

- The cabinet weighs about 420 g and has no feet. The closing force (about 1.2 N) is above the estimated sliding threshold (about 1 N), so it may scoot backward when closed one-handed.
- The closed catch is weak by design (about 0.4 N). A knock could swing the tray open, and gravity gives no help in the closed position because the tray is balanced there.
- The back two rows push against the open catch. A firm push on a rotary file could rock the tray.
- The 0.12 to 0.20 mm gaps at the stops are smaller than typical printing error. The stops are meant to touch, but elephant's foot or a blob could stop the tray short of where the magnets were calculated.
- The dock body prints on its side, 149 mm tall, with the hood as a large curved wall and the inside of the cabinet as a wide bridge or overhang toward the top. Support needs have not been assessed.
- Printed 8 mm stub axles are loaded across the layer lines on the left cheek and take all the handling load.
- A magnet may jump to the hot end or the nozzle when the print resumes over it. Only 0.4 mm of headroom is left above each magnet.
- Magnets heated by the layers printed over them could lose some strength, depending on grade.
- Many internal corners between pockets, under lips and around the pivot will be hard to wipe clean.
- Polarity mistakes are permanent once sealed.

## 9. Questions for the reviewer

1. Is the kinematic concept sound? Is there anything about a 130 degree mid-pivot roll-over that the collision sweep would not catch, such as files sagging in the foam, or a sponge shifting toward the hood when the tray is vertical?
2. Check the magnet numbers independently. For two axially magnetised 6 mm x 3 mm N42 or N52 discs, coaxial, what attraction do you get at 3, 4 and 7 mm face-to-face? Are our 1.2 to 1.4 N and about 0.4 N reasonable?
3. Given no feet and about 420 g, are the two catches well chosen? Are four 6 x 3 mm base magnets enough to matter on a steel tray? The owner has ruled out coin or shot ballast and rubber feet, so on a wooden counter the sliding threshold stays near 1 N; is there another way to improve that? Would you make the closed catch stronger, add a detent, or move the pivot so gravity holds it closed?
4. Is printing magnets into sealed cavities with 0.4 mm headroom and a 1.0 mm skin sensible on a Bambu A1? What would you change about the cavity size, the skin thickness, or the pause procedure?
5. Are the chosen print orientations right? Where will supports be needed, and would a different split of the dock (for example a separate hood) print better?
6. Are 8 mm printed stub axles in 8.6 mm sockets adequate, or should this be a metal pin through both cheeks?
7. Are 2.6 mm pilot holes 8 mm deep right for M3 screws in PLA or PETG, or should they be heat-set inserts?
8. Are the sponge lips (1.5 mm overhang each side on a 20 mm sponge, 45 degree underside) likely to retain the sponge against a file pull while still letting a gloved hand swap it?
9. Is 2.6 mm wall and 2.0 mm divider thickness right for a part this size, or heavier than needed?
10. What would you change for cleanability and for a material that tolerates clinical surface disinfectants?
11. Anything else you would test first on a small print before committing to the full parts?

## 10. Files

- `cad/model.py`: parameters and geometry. `build_rotor()` and `build_dock()` build the two bodies.
- `cad/build.py`: collision sweep and assembled-state STL export.
- `cad/build_print.py`: splits the dock, orients parts for the bed, writes `print/`.
- `cad/physics.py`: the sums in section 4.
- `cad/render.py`, `cad/cutaway.py`: Blender render and dimensioned section.
- `print/`: STL and 3MF for the tray, dock body, right cheek and fit test.
- `renders/mockup_three_states_v2.jpg`, `renders/cutaway_section_v2.png`, `renders/cutaway_3d_v2.jpg`.

To rebuild: `pip install shapely manifold3d trimesh networkx matplotlib`, then `python build.py` and `python build_print.py` inside `cad/`.
