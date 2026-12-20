# File Caddy

A 3D-printable chairside organizer for endodontic hand and rotary files. Ten uncut fan-shaped foam ring sponges sit in one tray that rolls 130 degrees on a mid-height pivot inside a fixed dock: closed it is an enclosed cabinet, open it is a five-step stadium with the files leaning 40 degrees toward the operator.

![Closed, part-open and open](renders/mockup_three_states_v2.jpg)

- `REVIEW_BRIEF.md` is the place to start: a self-contained brief for an outside reviewer.
- `cad/` holds the parametric model (Python, shapely + manifold3d + trimesh). `model.py` has every dimension; `build.py` runs the collision sweep; `build_print.py` exports the print files; `physics.py` does the balance and tipping sums.
- `print/` holds bed-oriented STL and 3MF files for a Bambu Lab A1.
- `renders/` holds the mock-up and the dimensioned cutaway.

Status: nothing has been printed yet. Sponge dimensions are provisional.
