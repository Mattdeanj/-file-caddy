"""As-printed cam check: rebuild the tray side wall from flat layers (print Z = model y + UP) and re-measure the follower deflection."""
import sys, warnings; warnings.filterwarnings('ignore')
import numpy as np, trimesh as tm
from manifold3d import Mesh, OpType
from model import *
import build
half=WR/2+SIDE_GAP
def bedoff(m):
    a,b,c,d,e,f=m.bounding_box(); return [(a+d)/2,(b+e)/2,c]
t=tm.load('print/10-Tray.3mf',force='mesh'); off=bedoff(build_rotor().rotate([90,0,0]))
r=Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32))).translate(off).rotate([-90,0,0])
# keep only the right side wall around the cam, in bed coordinates, before slicing (fast)
t.apply_translation(off); 
cropbed=tm.creation.box(bounds=[[62,-40,0],[80,40,40]])
def layered(lh,z0):
    parts=[]
    for z in np.arange(-UP+z0+lh/2,18.0,lh):      # mesh is in the rotated frame here: z = model y, bed is at -UP
        sec=t.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
        if sec is None: continue
        pl,T=sec.to_2D()
        for poly in pl.polygons_full:
            cs_=CrossSection([np.array(poly.exterior.coords)[:-1]]+[np.array(h.coords)[:-1] for h in poly.interiors])
            parts.append(Manifold.extrude(cs_,lh).transform(np.asarray(T)[:3,:]).translate([0,0,-lh/2]))
    m=Manifold.batch_boolean(parts,OpType.Add)
    return m.rotate([-90,0,0])
_,p=build_dock()
fbx=bx(half-3.2,half+CHK-TT+0.03,FOLLOW[0]-3.4,FOLLOW[0]+3.4,FOLLOW[1]-3.4,FOLLOW[1]+3.4); f=p^fbx
crop=bx(60,80,-UP-1,18,-30,30)
def need(q,tol=1e-6):
    if (f^q).volume()<tol: return 0.0
    lo,hi=0.0,3.4
    for _ in range(14):
        mid=(lo+hi)/2
        if (f.translate([mid,0,0])^q).volume()<tol: hi=mid
        else: lo=mid
    return hi
th=np.concatenate([np.arange(0,26.01,0.5),np.arange(96,130.01,0.5)]); SEAT=[0,0,AXLE_UP-0.295]
def prof(body): return np.array([need(body.rotate([float(a),0,0]).translate(SEAT)) for a in th])
def desc(lab,a): print(f'{lab}: closed {a[0]:.3f}, closed crest {a[th<40].max():.3f} at {th[np.argmax(np.where(th<40,a,0))]:.1f} deg, rise {a[th<40].max()-a[0]:.3f} | open crest {a[th>90].max():.3f} at {th[np.argmax(np.where(th>90,a,0))]:.1f} deg, open {a[-1]:.3f}, rise {a[th>90].max()-a[-1]:.3f}')
ideal=prof(r^crop); desc('ideal mesh          ',ideal)
for lh,z0 in ((0.2,0.0),(0.2,0.1),(0.28,0.0),(0.12,0.0)):
    L=layered(lh,z0)^crop; a=prof(L); desc(f'layers {lh:.2f} mm, phase {z0:.2f}',a); print('    max deviation from ideal over the working arc %.3f mm; volume %.0f vs %.0f mm3'%(np.abs(a-ideal).max(),L.volume(),(r^crop).volume()))
