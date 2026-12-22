import numpy as np, trimesh as tm
from model import *
from shapely.geometry import Point
half=WR/2+SIDE_GAP
body=D.union(stop_open)
for s in STUDS:
    c=Point(*s).buffer(NECK,resolution=48)
    print('stud',s,'neck footprint on dock end face: supported fraction',round(c.intersection(body).area/c.area,3),'edge distance of body beyond neck',round(Point(*s).distance(body.exterior)-NECK,2) if body.contains(Point(*s)) else 'centre off body')
k=PIN; print('keeper supported fraction',round(k.intersection(body).area/k.area,3))
# top boss column under TOP stud
print('TOP',TOP,'boss r 4.6 column from x=59; D contains TOP?',D.contains(Point(*TOP)), 'dist to D',round(D.distance(Point(*TOP)),2))
d,p=build_dock()
m=d.to_mesh(); t=tm.Trimesh(m.vert_properties[:,:3],m.tri_verts)
# section just below joint face and above
for x in (68.2,68.6,70,71.6,72.5,73.5):
    sec=t.section(plane_origin=[x,0,0],plane_normal=[1,0,0]); 
    pl,_=sec.to_planar(); print('x',x,'islands',len(pl.polygons_full),'areas',[round(q.area,1) for q in pl.polygons_full][:8])
