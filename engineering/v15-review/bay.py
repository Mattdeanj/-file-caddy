import numpy as np
from model import *
from shapely.geometry import Point
from shapely import affinity
P=plate_shape(); O=(0,AXLE_UP)
def rot(g,a): return affinity.rotate(g,a,origin=O)   # +a = CCW in (y,z)
print('plate area',round(P.area,1),'bounds',np.round(P.bounds,2))
# which sign is "twist" for the plate? stud in plate frame at twist t sits at slot param: plate rotated by +TWIST? test both
for sgn in (1,-1):
    pl=rot(P,sgn*TWIST)
    print('sgn',sgn,[round(Point(*s).distance(pl),3) for s in STUDS],'neck clear if >=',NECK)
sgn=[s for s in (1,-1) if min(Point(*q).distance(rot(P,s*TWIST)) for q in STUDS)>NECK][0]
print('twist sign',sgn)
print('angle: head-to-plate gap per stud (neg=overlap depth), head overlap area')
for a in [0,.42,1,2,3,4,5,6,7,8,10,12,14,15,16,17,18,19,20]:
    pl=rot(P,sgn*a); row=[]
    for s in STUDS:
        h=Point(*s).buffer(HEAD,resolution=48); row.append((round(Point(*s).distance(pl)-HEAD,2),round(h.intersection(pl).area,1)))
    print(a,row)
# radii and directions
for s in STUDS:
    r=np.hypot(s[0],s[1]-AXLE_UP); print('stud',s,'radius',round(r,2),'bearing deg',round(np.degrees(np.arctan2(s[1]-AXLE_UP,s[0])),1),'16deg arc mm',round(r*np.radians(16),1))
# slot end: how far past 0 can the cheek over-rotate (locking direction) before neck hits slot end
for a in np.arange(0,-3,-0.02):
    pl=rot(P,sgn*a)
    if min(Point(*s).distance(pl) for s in STUDS)<NECK: print('over-rotation stop at',round(a,2),'deg'); break
# latch
print('tooth-keeper gap',PIN.distance(BEAM), 'at r',round(np.hypot(10,-55-AXLE_UP),1))
for a in np.arange(0,2,0.01):
    if rot(P,sgn*a).intersects(PIN): print('latch contact at reverse',round(a,2),'deg'); break
# local plate width beside each slot (prong widths) at locked stud position
for s in STUDS:
    c=Point(*s); ring=c.buffer(9).intersection(P); print('stud',s,'plate area within 9mm',round(ring.area,1),'of',round(np.pi*81- c.buffer(9).intersection(slot_at(*s)).area,1))
