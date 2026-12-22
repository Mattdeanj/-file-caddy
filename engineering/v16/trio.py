"""Optional combined right-cheek 3MF. Uses released meshes at the supplied scale."""
from pathlib import Path
import trimesh as tm
from math import pi
from scipy.spatial import cKDTree
Path('plates').mkdir(exist_ok=True)
scene=tm.Scene()
parts=[]
for name,x,y in [('Standard',-51,-52),('Rescue',-51,52),('Firm',73,0)]:
    m=tm.load('print/12-Cheek-'+name+'.3mf',force='mesh')
    if name=='Firm':m.apply_transform(tm.transformations.rotation_matrix(pi/2,[0,0,1]))
    m.apply_translation([x,y,0])
    scene.add_geometry(m,node_name=name,geom_name=name)
    parts.append(m)
file='plates/All-Three-Cheeks.3mf'
scene.export(file)
allm=tm.load(file,force='mesh')
assert allm.is_volume and allm.body_count==3 and max(allm.extents)<245
for part in parts:
    match=min(allm.split(),key=lambda t:abs(t.centroid-part.centroid).sum())
    dist=cKDTree(match.vertices).query(part.vertices)[0].max()
    assert dist<.0001 and abs(match.volume-part.volume)<.05 and len(match.faces)==len(part.faces)
    print('reimport center',match.centroid.round(1),'max vertex distance',dist)
print('three cheeks',allm.extents,'bed positions relative to center',allm.bounds)
