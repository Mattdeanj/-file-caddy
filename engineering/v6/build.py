"""V6 bench build. Coordinates in mm. Exports mesh-only projects."""
from model import *
from pathlib import Path
import trimesh as tm
import json
from manifold3d import Mesh
out=Path('print')
out.mkdir(exist_ok=True)
def tri(m):
    a=m.to_mesh()
    return tm.Trimesh(a.vert_properties[:,:3],a.tri_verts)
def bed(m):
    a,b,c,d,e,f=m.bounding_box()
    return m.translate([-(a+d)/2,-(b+e)/2,-c])
def write(name,m,count=1):
    x=tri(bed(m))
    assert x.is_volume and x.body_count==count and max(x.extents)<255,(name,x.is_volume,x.body_count)
    x.export(out/(name+'.3mf'))
    q=tm.load(out/(name+'.3mf'),force='mesh')
    assert q.is_volume and q.body_count==count and abs(x.volume-q.volume)<.1
    print(name, q.extents.round(2),round(q.volume/1000,2),'cc',q.body_count)
def pack(parts):
    w=[p.bounding_box()[3]-p.bounding_box()[0] for p in parts]
    return sum((bed(p).translate([sum(w[:i])+i*8+w[i]/2,0,0]) for i,p in enumerate(parts)),Manifold())
def make():
    tray=build_rotor()
    dock,plate=build_dock()
    write('10-Tray',tray.rotate([90,0,0]))
    write('11-Dock',dock.rotate([0,-90,0]))
    for h,n in [(1.6,'Light'),(1.8,'Medium'),(2.,'Firm')]:
        write('12-Cheek-'+n,build_dock(h)[1].rotate([0,90,0]))
    # Crop actual spring and axle. Rigid test hub has original socket and seat cuts.
    hub=tray ^ bx(64.5,72.5,-22,8,-22,55)
    test=plate ^ bx(60,77,-13,39,-29,10)
    gauge=bx(0,30,0,10,0,10)
    for i,diam in enumerate([2.5,2.6,2.7,2.8]):
        gauge-=Manifold.cylinder(9,diam/2,diam/2,48).translate([4+i*7,5,2])
    one=(tray+prism_text()) ^ bx(-72.5,-3,-24,27,ZT-45.4,ZT-21.9)
    write('01-Pocket',one.rotate([90,0,0]))
    def shim(t):
        return Manifold.cylinder(t,7,7,64)-Manifold.cylinder(t+1,4.6,4.6,64)
    write('02-Click',pack([hub.rotate([90,0,0]),test.rotate([0,90,0]),gauge,shim(.6),shim(1.)]),5)
if __name__=='__main__': make()
