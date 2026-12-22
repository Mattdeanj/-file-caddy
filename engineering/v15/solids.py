"""V15 checks on the exported meshes. Rigid geometry, follower retraction search, and an as-printed (0.2 mm layered) cam. No FEA."""
import numpy as np, trimesh as tm, itertools
from manifold3d import Mesh
from shapely.geometry import Polygon as SPoly
from model import *
import build
half=WR/2+SIDE_GAP
def bedoff(m):
    a,b,c,d,e,f=m.bounding_box(); return [(a+d)/2,(b+e)/2,c]
def loadt(n): return tm.load(f'print/{n}.3mf',force='mesh')
def man(t): return Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
def restore(n,m,rot):
    t=loadt(n); assert t.is_watertight and t.body_count==1 and t.volume>0,n
    off=bedoff(m.rotate(rot)); f=man(t); mb=m.rotate(rot).translate([-off[0],-off[1],-off[2]])
    sd=(f-mb).volume()+(mb-f).volume(); print(f'{n}: watertight, 1 body, extents {t.extents.round(2)}, file vs rebuilt CAD {sd:.4f} mm3'); assert sd<0.5
    return f.translate(off).rotate([-r for r in rot])
r=restore('10-Tray',build_rotor(),[90,0,0]); d0,p0=build_dock(); d=restore('11-Dock',d0,[0,-90,0])
P={n:restore('12-Cheek-'+n,build_dock(h)[1],[0,90,0]) for n,h in build.CHEEKS}; p=P['Standard']
def fb(s):
    b=bx(half-3.6,half+CHK-TT+0.03,FOLLOW[0]-3.4,FOLLOW[0]+3.4,FOLLOW[1]-3.4,FOLLOW[1]+3.4); return b if s>0 else b.mirror([1,0,0])
fL=d^fb(-1); FR={n:P[n]^fb(1) for n in P}; fR=FR['Standard']; rigid=(d-fb(-1))+(p-fb(1))
print('dock^cheek overlap %.4f'%(d^p).volume(), '| housing %.1f W x %.1f D x %.1f H, pivot %.2f above counter'%(WD+2.8,D.bounds[2]-D.bounds[0],d.bounding_box()[5]+PH,PH))
env=prism(teeth2d(),-WR/2+SW,WR/2-SW)
def need(f,q,sgn,tol=1e-6):
    if (f^q).volume()<tol: return 0.0
    lo,hi=0.0,3.4
    for _ in range(15):
        mid=(lo+hi)/2
        if (f.translate([sgn*mid,0,0])^q).volume()<tol: hi=mid
        else: lo=mid
    return hi
