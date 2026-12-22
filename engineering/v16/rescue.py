"""Check the installed rescue without removing or relying on studs, then model removal damage."""
from solids import *
b=restore('12-Cheek-Rescue',build_dock(HF,True)[1],[0,90,0])
def hit(a,b):return max(0,(a^b).volume())
def clear(a,b):return a.min_gap(b,5)
# Fastener models include full shank through the clearance hole. The thread
# displaces the pilot walls on purpose, so test pilot stock separately.
hardware=Manifold()
for y,z in BACKUP:
    head=cylx(2.75,WD/2,WD/2+3,y,z)
    shank=cylx(1.5,half,WD/2,y,z)
    stock=cylx(2.85,half-7,half-.02,y,z)-cylx(1.31,half-7.01,half,y,z)
    core=cylx(1.29,half-7.95,half+.01,y,z)
    pad=cylx(2.75,WD/2-.4,WD/2-.01,y,z)-cylx(1.76,WD/2-.5,WD/2,y,z)
    print('pilot',y,z,'missing stock, blocked bore, missing head pad, screw clash',[(stock-d).volume(),hit(core,d),(pad-b).volume(),hit(head+shank,b)])
    print('counter gap',z+PH-2.75,'thread length in dock',WD/2-3.01-(WD/2-10))
    assert max((stock-d).volume(),hit(core,d),(pad-b).volume(),hit(head+shank,b),hit(head+shank,d))<1e-4
    assert z+PH>2.75
    hardware+=head+shank
for y,z in STUDS:
    # Enlarge all three post heads by 0.75 radially along their whole height.
    fat=cylx(HEAD+.75,half-.005,WD/2+3,y,z)
    print('oversize stud',y,z,'margin',clear(fat,b))
    assert hit(fat,b)<1e-5
assert hit(prism(PIN.buffer(.65),half,WD/2),b)<1e-5
trays=[r.rotate([a,0,0]).translate([0,0,AXLE_UP]) for a in [60,67,75]]
m=0.
for shift in np.linspace(0,14,57):
    q=b.translate([float(shift),0,0])
    m=max(m,hit(q,d),max(hit(q,t) for t in trays))
print('straight entry maximum intersection',m);assert m<1e-5
# A missing post is a subset of the already clear dock. Exclude
# spring contacts as in solids.py. Check the alternate plate and screws.
frame=(d-fb(-1))+(b-fb(1))+hardware
for ax,dy,dz in [(0,0,-.045),(.5,0,-.045),(-.5,0,-.045),(0,.205,.455),(0,0,.54)]:
    worst=0;gap=6
    for angle in np.arange(.5,129.1,.5):
        off=[ax,dy,dz]
        tray=r.rotate([float(angle),0,0]).translate(off)
        e=env.rotate([float(angle),0,0]).translate(off)
        worst=max(worst,hit(frame,tray))
        gap=min(gap,clear(frame,e))
    print('screw mode',off,'max hit',worst,'min gap',gap)
    assert worst<1e-5 and gap>1.5
print('PASS')
