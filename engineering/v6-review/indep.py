# Independent check: uses only the distributed 3MF meshes + parameters re-derived here.
import sys, numpy as np, trimesh as tm
from manifold3d import Manifold, Mesh
P=sys.argv[1]
def load(n):
    t=tm.load(f'{P}/{n}.3mf',force='mesh'); 
    return t, Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
for n in ['10-Tray','11-Dock','12-Cheek-Light','12-Cheek-Medium','12-Cheek-Firm','01-Pocket','02-Click']:
    t,m=load(n); print(n,'watertight',t.is_watertight,'bodies',t.body_count,'ext',t.extents.round(2),'vol cc',round(t.volume/1000,1), 'winding',t.is_winding_consistent)
