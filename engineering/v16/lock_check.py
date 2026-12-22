"""V16 axial entry, bayonet travel and independent planar latch screen, mm."""
from solids import *
from shapely import segmentize
from shapely.ops import transform
def twist(m,a):
    return m.translate([0,0,-AXLE_UP]).rotate([float(a),0,0]).translate([0,0,AXLE_UP])
def hit(a,b):return max(0,(a^b).volume())
# Isolate only the keeper above the dock end face for flex testing.
keeper=prism(PIN.buffer(.01),half-.005,WD/2+.05)
hard=d-keeper
trays=[r.rotate([a,0,0]).translate([0,0,AXLE_UP]) for a in [60,67,75]]
for name,part in P.items():
    high=[0.,0.,0.]
    for shift in np.linspace(12,0,49):
        m=twist(part,TWIST).translate([float(shift),0,0])
        high[0]=max(high[0],hit(m,d))
        high[1]=max(high[1],max(hit(m,t) for t in trays))
    for a in np.linspace(TWIST,0,81):
        m=twist(part,a)
        high[2]=max(high[2],hit(m,hard))
        high[1]=max(high[1],max(hit(m,t) for t in trays))
    print(name,'worst volume, axial vs dock / any vs tray / turn vs rigid dock',high)
    assert max(high)<1e-5
# Keeper must block release before a head can leave its slot.
for a in (0,.2,.6,1,2,4,6,8,12,16):
    print('unflexed interference deg/mm3',a,round(hit(twist(p,a),d),5))
assert hit(twist(p,1),d)>1 and hit(p,d)<1e-5
for a in (0,.1,.2,.3,.4):
    print('straight pull, mm and interference mm3',a,hit(p.translate([a,0,0]),d))
assert hit(p.translate([.4,0,0]),d)>1e-4
# Planar beam loaded near tooth. Small-deflection Euler-Bernoulli shape,
# linear continuation beyond the force point. No deformation of dock pin.
beam=plate_shape().intersection(box(1,-56.5,47.5,-50))
beam=segmentize(beam,.15)
L=ROOT-TOOTH
def bent(delta):
    def warp(y,z):
        s=ROOT-y
        v=s*s*(3*L-s)/(2*L**3) if s<L else 1+1.5*(s-L)/L
        return y,z+delta*v
    return transform(warp,beam)
gaps=[]; lift=[]
for a in np.linspace(0,TWIST,321):
    stop=affinity.rotate(PIN,-a,origin=(0,AXLE_UP))
    if beam.intersects(stop):
        lo,hi=0,2.25
        for i in range(10):
            mid=(lo+hi)/2
            if bent(mid).intersects(stop):lo=mid
            else:hi=mid
        lift.append((hi,a))
    gaps.append(bent(2.1).distance(stop))
print('peak ideal tip lift, angle',max(lift),'min keeper clearance held 2.10',min(gaps))
print('clearance to upper wall at 2.1',-48.4-bent(2.1).bounds[3])
assert min(gaps)>.15 and bent(2.1).bounds[3]<-48.55
for delta in (max(lift)[0],2.1):
    print('lift',delta,'nominal strain %',150*2.2*delta/L**2,'beam force N at 2.4 to 3.5 GPa',np.array([2400,3500])*3*2.2**3*delta/(4*L**3))
for y,z in STUDS:
    g=Point(y,z)
    print('stud',y,z,'radial clearance',g.distance(plate_shape()),'minus',NECK,'head overlap area',g.buffer(HEAD).intersection(plate_shape()).area)
print('PASS')
