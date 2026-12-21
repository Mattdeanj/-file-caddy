"""Recheck V9's worst rubbing pose, actual parallel stop envelopes, and both tilt directions."""
from solids import *
for side in [-1,1]:
    for angle in [0,5,45,90,125,130]:
        q=r.rotate([angle,0,0]).rotate([0,side*.2,0]).translate([side*.42,0,.25])
        hit=q^rigid
        print('tilt',side,angle,'total mm3',round(hit.volume(),6),'bounds',np.round(hit.bounding_box(),3) if hit.volume()>1e-5 else '-')
    for axis in [1,2]:
        for sign in [-1,1]:
            angles=[0.,0.,0.]
            angles[axis]=sign*.2
            for lo,hi in [(1.,-2.),(128.,132.)]:
                def move(q,t):
                    return q.rotate([t,0,0]).rotate(angles).translate([side*.42,0,.25])
                for _ in range(13):
                    t=(lo+hi)/2
                    if (move(r,t)^rigid).volume()>1e-5:hi=t
                    else:lo=t
                q=move(r,lo)
                print('end',side,angles,round(lo,3),'counter gap',round(q.bounding_box()[2]+PH,3),'handle gap capped at 6',round(move(env,lo).min_gap(rigid,6),3),'deflections',np.round([need(fL,q,-1),need(fR,q,1)],3))
                assert move(env,lo).min_gap(rigid,6)>1.45
