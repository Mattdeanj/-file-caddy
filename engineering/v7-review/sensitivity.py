from geometry import *
import sys
sys.path.insert(0,'../v7')
import model as cad
from shapely.geometry import Point
for y,z in cad.SCREWS:
 center=Point(y,z)
 print('y,height, pilot ligament, plate edge distance',np.round([y,z+cad.PH,center.distance(cad.D.union(cad.stop_open).union(cad.boss).boundary)-1.3,center.distance(cad.cheek.union(cad.boss).union(cad.stop_closed2).boundary)],3))
h,l,r=parts()
stat=fixed(l,r,73)
for extra in [0,2,3]:
 e=sum([box([-63.5,31.4,z-8.5],[63.5,54.4+extra,z+8.5]) for z in np.arange(5)*21.5-35.85],Manifold())
 gaps=[(e.rotate([float(a),0,0]).min_gap(stat,4),(e.rotate([float(a),0,0])^stat).volume(),a) for a in np.arange(0,130.01,.5)]
 print('projection, min gap, max overlap and angle',23+extra,min(gaps)[0],max(gaps,key=lambda a:a[1])[1:])
