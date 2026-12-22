"""Bounded misregistration screen. Only test compatible plate poses."""
from solids import *
angles=[0.,.2,-.12]
for deg in angles:
    base=p.translate([0,0,-AXLE_UP]).rotate([deg,0,0]).translate([0,0,AXLE_UP])
    for dy,dz in [(0.,0.),(.2,0.),(-.2,0.),(0.,.2),(0.,-.2)]:
        part=base.translate([0,dy,dz])
        if (part^d).volume()>1e-5:continue
        body=(d-fb(-1))+(part-fb(1))
        # Tray socket center midway between the two pin centers.
        off=[0,dy/2,AXLE_UP+dz/2]
        vals=[]
        for t in np.arange(.75,129.01,2):
            q=r.rotate([float(t),0,0]).translate(off)
            e=env.rotate([float(t),0,0]).translate(off)
            vals.append(((body^q).volume(),e.min_gap(body,6)))
        print('angle,offset',deg,dy,dz,'max hit',round(max(a for a,b in vals),5),'min gap',round(min(b for a,b in vals),3))
        assert max(a for a,b in vals)<1e-5
