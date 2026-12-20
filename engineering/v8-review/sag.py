import sys; sys.path.insert(0,'.')
from model import *
half=WR/2+SIDE_GAP
r=build_rotor(); d,p=build_dock()
def fb(s):
    b=bx(half-3.0,half+CHK-TT+0.03,FOLLOW[0]-3.3,FOLLOW[0]+3.3,FOLLOW[1]-3.3,FOLLOW[1]+3.3); return b if s>0 else b.mirror([1,0,0])
rigid=(d-fb(-1))+(p-fb(1))
for dz in (-0.10,-0.15,-0.20,-0.30):
    row=[]
    for t in (0,1,2,5,10,20,40,60,80,100,115,125,128,129,129.5,130):
        o=r.rotate([float(t),0,0]).translate([0,0,dz])^rigid; row.append((t,round(o.volume(),2)))
    print('tray sagged',dz,row)
o=r.rotate([5.0,0,0]).translate([0,0,-.3])^rigid
print('where at 5 deg:',[np.round(q.bounding_box(),1).tolist() for q in o.decompose()][:4])
o=r.rotate([100.0,0,0]).translate([0,0,-.3])^rigid
print('where at 100 deg:',[np.round(q.bounding_box(),1).tolist() for q in o.decompose()][:4])
# nominal gap between tray and pad through the swing
pad=prism(stop_open,-WD/2,WD/2)
print('min gap tray-to-pad by angle',[(t,round(r.rotate([float(t),0,0]).min_gap(pad,3),3)) for t in (0,2,5,10,20,40,80,120,129)])
