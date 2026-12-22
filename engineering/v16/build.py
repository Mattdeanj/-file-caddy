"""V16 build. mm. Exports mesh-only 3MF projects into print/."""
from model import *
from pathlib import Path
import trimesh as tm
out=Path('print'); out.mkdir(exist_ok=True)
half=WR/2+SIDE_GAP
CHEEKS=[('Standard',HF),('Light',HF-0.4),('Firm',HF+0.2)]
def tri(m):
    a=m.to_mesh(); return tm.Trimesh(a.vert_properties[:,:3],a.tri_verts)
def bed(m):
    a,b,c,d,e,f=m.bounding_box(); return m.translate([-(a+d)/2,-(b+e)/2,-c])
def write(name,m,count=1):
    x=tri(bed(m)); assert x.is_volume and x.body_count==count and max(x.extents)<250,(name,x.is_volume,x.body_count,x.extents)
    x.export(out/(name+'.3mf')); q=tm.load(out/(name+'.3mf'),force='mesh')
    assert q.is_volume and q.body_count==count and abs(x.volume-q.volume)<.1
    print(name,q.extents.round(2),round(q.volume/1000,2),'cc',q.body_count)
def make():
    tray=build_rotor(); dock,plate=build_dock()
    write('10-Tray',tray.rotate([90,0,0]))
    write('11-Dock',dock.rotate([0,-90,0]))
    for n,h in CHEEKS: write('12-Cheek-'+n,build_dock(h)[1].rotate([0,90,0]))
    write('12-Cheek-Rescue',build_dock(HF,True)[1].rotate([0,90,0]))
if __name__=='__main__': make()
