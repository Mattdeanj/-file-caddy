"""V8 build. mm. Exports mesh-only 3MF projects into print/."""
from model import *
from pathlib import Path
import trimesh as tm
out=Path('print'); out.mkdir(exist_ok=True)
half=WR/2+SIDE_GAP
def tri(m):
    a=m.to_mesh(); return tm.Trimesh(a.vert_properties[:,:3],a.tri_verts)
def bed(m):
    a,b,c,d,e,f=m.bounding_box(); return m.translate([-(a+d)/2,-(b+e)/2,-c])
def write(name,m,count=1):
    x=tri(bed(m)); assert x.is_volume and x.body_count==count and max(x.extents)<250,(name,x.is_volume,x.body_count,x.extents)
    x.export(out/(name+'.3mf')); q=tm.load(out/(name+'.3mf'),force='mesh')
    assert q.is_volume and q.body_count==count and abs(x.volume-q.volume)<.1
    print(name,q.extents.round(2),round(q.volume/1000,2),'cc',q.body_count)
def pack(parts,gap=8):
    w=[p.bounding_box()[3]-p.bounding_box()[0] for p in parts]
    return sum((bed(p).translate([sum(w[:i])+i*gap+w[i]/2,0,0]) for i,p in enumerate(parts)),Manifold())
def squeeze(m,side):
    """Keep only the 9.5 mm side zone of a full-width part and slide it to the centre line."""
    s=WR/2-SW                       # 63.5: inner face of the tray side wall
    return (m^bx(s,200,-300,300,-300,300)).translate([-s,0,0]) if side>0 else (m^bx(-200,-s,-300,300,-300,300)).translate([s,0,0])
def mini():
    """Two-sided click coupon: real side walls, sockets, tracks, axles and both tongues at the real spacing."""
    tray=build_rotor(); dock,plate=build_dock()
    chamf=prism(Polygon([(-UP,-11),(-UP,11),(30,60),(30,-60)]),-200,200)   # 45 degree flanks so the hub prints front face down
    disc=(cylx(22,-200,200,0,0)^chamf)+bx(-200,200,-UP,-UP+10,0,55)        # hub + lever arm lying on the bed
    mt=(squeeze(tray,1)+squeeze(tray,-1))^disc
    win=bx(-200,200,-17,FOLLOW[0]+LT+6,-37,12)                              # window around axle and tongue
    lc=squeeze(dock^bx(-200,-half+6,-300,300,-300,300),-1)^win            # left cheek crop
    rc=squeeze(plate,1)^win
    g=half-(WR/2-SW)                                                       # 9.5: inner face of each cheek after squeeze
    spacer=bx(-g,g-0.01,2,FOLLOW[0]+LT+6,-37,-25.5)
    ML=lc+spacer; MR=rc
    for y in (7.0,FOLLOW[0]+LT+1):
        ML-=cylx(1.3,g-8,g+.01,y,-31.5); MR-=cylx(1.7,g-.1,g+CHK+1,y,-31.5)
    # V8. Hard stops attached to the outer (bed-side) left cheek.
    # At the closed stop the arm contacts on y=-9, at open on y=-19.
    ML+=bx(-12.5,-9.5,-12,3,6,41)
    ML+=bx(-12.5,-3,-8.90,-2,31,37)
    ML+=bx(-12.5,-9.5,-13,3,-38,-23)
    ML+=bx(-12.5,-3,-23.5,-19.055,24,28).rotate([TH,0,0])
    # Horizontal through bore with a 45 degree roof for a test cord.
    mt-=cylx(1.7,-10,10,-14,48)
    mt-=prism(Polygon([(-12.8,46.8),(-11.6,48),(-12.8,49.2)]),-10,10)
    return mt,ML,MR
def make():
    tray=build_rotor(); dock,plate=build_dock()
    write('10-Tray',tray.rotate([90,0,0]))
    write('11-Dock',dock.rotate([0,-90,0]))
    write('12-Cheek-Standard',plate.rotate([0,90,0]))
    one=(tray+prism_text()) ^ bx(-72.5,-3,-UP,XS+1,ZT-45.4,ZT-21.9)
    write('01-Pocket',one.rotate([90,0,0]))
    gauge=bx(0,30,0,10,0,10)
    for i,diam in enumerate([2.5,2.6,2.7,2.8]): gauge-=Manifold.cylinder(9,diam/2,diam/2,48).translate([4+i*7,5,2])
    mt,ML,MR=mini()
    write('02-Click',pack([mt.rotate([90,0,0]),ML.rotate([0,-90,0]),MR.rotate([0,90,0]),gauge]),4)
if __name__=='__main__': make()

