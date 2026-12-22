"""Approach travel and sensitivity on the exterior retaining edge in the locked plane."""
from model import *
p=plate_shape()
for angle in [0,.2,.4,1,2,3,4,5,6,8,10,12,14,16]:
    gaps=[affinity.rotate(Point(y,z),-angle,origin=(0,AXLE_UP)).distance(p)-NECK for y,z in STUDS]
    travel=[round(g-.13,3) if g<HEAD-NECK else 'clear' for g in gaps]
    print('angle',angle,'shank gaps',np.round(gaps,3),'outward travel',travel)
    if angle==0:
        for offset in [0,.16,.30,.45]:
            print('combined radial error',offset,'remaining at head',np.round(np.array(gaps)-.13-offset,3))
        assert min(gaps)>.345
    if angle==16:assert min(gaps)>HEAD-NECK+.5
