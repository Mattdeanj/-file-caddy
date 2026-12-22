"""Supplemental rigid-body poses on the actual exported triangles. Millimeters."""
from solids import *
def test_pose(label,pose,angles):
    hit=[]
    for t in angles:
        q=pose(float(t))
        hit.append((max(0,(q^rigid).volume()),t))
    print(label,'samples',len(hit),'worst (mm3,deg)',max(hit))
    assert max(hit)[0]<1e-5
for side in [-1,1]:
    # V9 side contact example with opposite offsets ~0.253 at the bearing faces.
    for axis in [1,2]:
        angles=[0.,0.,0.]
        angles[axis]=side*.20
        test_pose(('tilt',side,axis),lambda t:r.rotate([t,0,0]).rotate(angles).translate([side*.42,0,.25]),np.arange(1,129.1,2))
    test_pose(('roof relief',side),lambda t:r.translate([0,-.42,0]).rotate([t,0,0]).translate([side*.45,0,.25]),np.arange(.5,129.1,2))
for mode in ['hanging','roof','lifted','back','forward']:
    def pose(t):
        def move(q):
            base=q.translate([0,-.42,0]) if mode=='roof' else q
            return base.rotate([t,0,0]).translate(dict(hanging=[0,0,-.045],roof=[0,0,.25],lifted=[0,0,.54],back=[0,.29,.25],forward=[0,-.29,.25])[mode])
        return move(r),move(env)
    for lo,hi in [(1.,-1.),(128.,132.)]:
        for _ in range(14):
            a=(lo+hi)/2
            if (pose(a)[0]^rigid).volume()>1e-5: hi=a
            else: lo=a
        q,e=pose(lo)
        print(mode,'angle',round(lo,4),'counter',round(q.bounding_box()[2]+PH,3),'23 mm envelope gap capped at 6',round(e.min_gap(rigid,6),3),'fixed L, R Std/Light/Firm centered',np.round([need(fL,q,-1)]+[need(f,q,1) for f in FR.values()],4))
        assert e.min_gap(rigid,6)>1.5 and q.bounding_box()[2]+PH>4.9
for ang in [60.,75.]:
    q=r.rotate([ang,0,0]).translate([0,0,.25])
    offsets=[0.,.1,.5,1.,2.,3.,4.,5.,6.,8.,10.,15.,25.,50.,80.,100.,130.,145.]
    v=max(max((q.translate([u,0,0])^d).volume(),(p.translate([u,0,0])^q).volume()) for u in offsets)
    print('assembly',ang,len(offsets),'samples, max mm3',v)
    assert v<1e-5
print('Land radius versus axle center to U slot',6.35,spring_cut().distance(Point(0,.25)))
print('Rest intersects shell, mm3',(thumb_rest()^prism(D,-60,60)).volume())
print('PASS')
