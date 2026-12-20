import sys; sys.path.insert(0,'.')
import numpy as np, trimesh as tm
from model import *
from manifold3d import Mesh
def bed(m):
    a,b,c,d,e,f=m.bounding_box(); return m.translate([-(a+d)/2,-(b+e)/2,-c]), np.array([(a+d)/2,(b+e)/2,c])
def load(n):
    t=tm.load(f'print/{n}.3mf',force='mesh')
    return Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
def restore(n,m,rot):
    mb,off=bed(m.rotate(rot)); f=load(n)
    sd=(f-mb).volume()+(mb-f).volume()
    back=f.translate(list(off)).rotate([-r for r in rot])
    return back,sd
r0=build_rotor(); out={}
r,sd=restore('10-Tray',r0,[90,0,0]); print('tray file vs rebuilt CAD symmetric diff mm3',round(sd,4))
d0,_=build_dock(); d,sd=restore('11-Dock',d0,[0,-90,0]); print('dock diff',round(sd,4))
cheeks={}
for h,n in [(1.6,'Light'),(1.8,'Medium'),(2.,'Firm')]:
    p0=build_dock(h)[1]; cheeks[n],sd=restore('12-Cheek-'+n,p0,[0,90,0]); print('cheek',n,'diff',round(sd,4))
half=WR/2+SIDE_GAP
fbox=bx(half-2.2,half+0.06,-4,6,-23,-13)   # follower region inboard of cheek inner face
p=cheeks['Medium']; follower=p^fbox; rigid=d+(p-fbox)
print('follower vol',round(follower.volume(),2),'bbox',np.round(follower.bounding_box(),2))
print('dock^cheek overlap',(d^p).volume())
# sweep incl. beyond the stops and with axial shifts and full handle envelope
env=prism(teeth2d(),-WR/2+SW,WR/2-SW)
for ax in (-0.5,0,0.5):
    worst=0;mg=9;eg=9
    for t in np.arange(0,130.01,1.0):
        q=r.translate([ax,0,0]).rotate([float(t),0,0]); e=env.rotate([float(t),0,0])
        worst=max(worst,(q^rigid).volume()); mg=min(mg,q.min_gap(rigid,3)); eg=min(eg,e.min_gap(rigid,6))
    print('axial',ax,'max overlap',round(worst,4),'min rotor gap',round(mg,3),'min env gap',round(eg,3))
for t in (-1,-0.5,130.3,130.6,131):
    q=r.rotate([float(t),0,0]); print('overtravel',t,'overlap mm3',round((q^rigid).volume(),3))
import pickle
np.save('/tmp/v6chk/ok.npy',np.array([1]))
