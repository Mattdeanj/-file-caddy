"""Independent release probes. No fitted or stretched foam used here."""
import trimesh as tm
from pathlib import Path
import numpy as np
from math import sqrt, sin
from model import build_files
from scipy.spatial import cKDTree
from itertools import product
old=Path('../v14')
for name in [*Path('print').glob('*.3mf'),*Path('plates').glob('*.3mf')]:
    if name.name=='10-Tray.3mf':
        assert name.read_bytes()==(old/name).read_bytes()
        print(name,'identical bytes to V14')
plate=tm.load('plates/All-Three-Cheeks.3mf',force='mesh')
pieces=plate.split()
assert len(pieces)==3 and plate.is_volume
for name,x,y in [('Standard',-51,-52),('Rescue',-51,52),('Firm',73,0)]:
    cheek=tm.load('print/12-Cheek-'+name+'.3mf',force='mesh')
    if name=='Firm': cheek.apply_transform(tm.transformations.rotation_matrix(np.pi/2,[0,0,1]))
    cheek.apply_translation([x,y,0])
    err=cKDTree(plate.vertices).query(cheek.vertices)[0].max()
    assert err<1e-4
    print(name,'max vertex deviation on plate',err)
t=tm.load('print/10-Tray.3mf',force='mesh')
v=t.vertices
for x,y in product([-34.75,34.75],47.25-21.5*np.arange(5)):
    a,_,_=t.ray.intersects_location([[x,y,65]],[[0,0,-1]])
    assert abs(55.4-max(a[:,2])-51.5)<1e-4
    for z,sgn in product([38.4,46.4],[-1,1]):
        pts=v[(abs(v[:,0]-x)<20)&(abs(v[:,1]-y-sgn*9.05)<.001)&(abs(v[:,2]-z)<.001)]
        assert np.allclose([pts[:,0].min(),pts[:,0].max()],[x-19.75,x+19.75])
for z in [38.4,46.4]:
    h=t.triangles[:,:,2]
    q=(abs(h.max(axis=1)-z)<.001)&(abs(h.min(axis=1)-z+.7)<.001)
    assert q.any() and np.allclose(t.face_normals[q,2],-sqrt(.5),atol=.0001)
print('10 depths 51.5, 40 rib crests, 39.5 span, 18.1 opposed gap, 45 degree catches')
H=sqrt(53**2-24**2)
print('If 48 follows arc, chord',106*sin(24/53))
for flat,compression in product([0,3,5],[0,1]):
    lost=flat*H/48+compression
    for shape,base in [('straight',H),('arc',53)]:
        crown=base-lost-51.5
        print(shape,'flat width',flat,'compression',compression,'rim offset %.3f, upper crest below center %.3f, file at center %.3f'%(crown,crown+9,crown+20.5))
files=build_files()
for kind in ['straight','arc']:
    margin=[]; proj=[]
    for f in files:
        x=abs(f['i']-2.5)*5
        height=H if kind=='straight' else sqrt(53**2-x*x)
        margin.append(height-f['emb']-(x+.12)*H/24)
        proj.append(height-51.5+f['e'])
    assert min(margin)>0 and max(proj)<=22.001
    print(kind,len(proj),'upright axes, max projection',max(proj),'min tip depth reserve',min(margin))
