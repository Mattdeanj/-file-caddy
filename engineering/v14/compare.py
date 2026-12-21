"""Quantify all geometric changes outside the intended pocket cuts versus V13."""
import trimesh as tm
from manifold3d import Mesh,Manifold
import numpy as np
from itertools import product
def tray(v):
    t=tm.load('../'+v+'/print/10-Tray.3mf',force='mesh')
    return Manifold(Mesh(t.vertices.astype('float32'),t.faces.astype('uint32')))
a,b=tray('v13'),tray('v14')
mask=Manifold()
for x,y in product([-34.75,34.75],47.25-21.5*np.arange(5)):
    mask+=Manifold.cube([47.502,19.502,1.002],center=True).translate([x,y,4.4])
    for side in [-1,1]:
        for z in [38.4,46.4]:
            mask+=Manifold.cube([39.502,.702,4.002],center=True).translate([x,y+side*9.4,z+1.3])
for label,q in [('added',b-a),('removed',a-b)]:
    assert q.status().name=='NoError'
    rem=q-mask
    print(label,'mm3',q.volume(),'outside intended pocket changes',rem.volume(),'bounds',rem.bounding_box())
    assert abs(rem.volume())<.2
    if rem.volume()>1e-5:
        x,y,z,X,Y,Z=rem.bounding_box()
        assert max(abs(x),abs(X))<26 and -19<y<Y<-8 and -.001<z<Z<.801
