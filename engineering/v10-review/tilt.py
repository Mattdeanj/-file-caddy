"""Independent axial-freedom / tilt check. Run inside a version folder (needs model.py, build.py, print/)."""
import sys, numpy as np, trimesh as tm
from manifold3d import Mesh
from model import *
import build
half=WR/2+SIDE_GAP
def bedoff(m):
    a,b,c,d,e,f=m.bounding_box(); return [(a+d)/2,(b+e)/2,c]
def man(t): return Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
def restore(n,m,rot):
    t=tm.load(f'print/{n}.3mf',force='mesh'); off=bedoff(m.rotate(rot)); return man(t).translate(off).rotate([-x for x in rot])
r=restore('10-Tray',build_rotor(),[90,0,0]); d0,p0=build_dock(); d=restore('11-Dock',d0,[0,-90,0]); p=restore('12-Cheek-Standard',p0,[0,90,0])
def fb(s):
    b=bx(half-3.6,half+CHK-TT+0.03,FOLLOW[0]-3.4,FOLLOW[0]+3.4,FOLLOW[1]-3.4,FOLLOW[1]+3.4); return b if s>0 else b.mirror([1,0,0])
rigid=(d-fb(-1))+(p-fb(1))
print('SIDE_GAP',SIDE_GAP)
for axis in (1,2):
  for tilt in (0.0,0.20,0.24):
    if tilt==0 and axis==2: continue
    res=[]
    for t in (2,10,30,50,70,90,110,128):
        a=[0.,0.,0.]; a[axis]=tilt
        pose=lambda s:r.rotate([float(t),0,0]).rotate(a).translate([s,0,AXLE_UP])
        if (pose(0)^rigid).volume()>1e-6: res.append((t,-1,0)); continue
        lo,hi=0,1.3
        for _ in range(12):
            m=(lo+hi)/2
            if (pose(m)^rigid).volume()>1e-6: hi=m
            else: lo=m
        h=(pose(hi+0.03)^rigid); b=h.bounding_box(); cy,cz=(b[1]+b[4])/2,(b[2]+b[5])/2
        rad=max(np.hypot(y,z-AXLE_UP) for y in (b[1],b[4]) for z in (b[2],b[5]))
        res.append((t,round(lo,3),round(rad,1)))
    print(f'axis {"xyz"[axis]} tilt {tilt:.2f} deg: (tray angle, axial travel to first contact, outer radius of contact patch mm)',res)
