import numpy as np, trimesh, os
from model import *
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
os.makedirs('print',exist_ok=True)
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=True)
def text_poly(txt,height):
    tp=TextPath((0,0),txt,size=10,prop=FontProperties(fname="/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"))
    polys=[Polygon(p).buffer(0) for p in tp.to_polygons() if len(p)>=4]; polys.sort(key=lambda p:-p.area); out=[]
    for p in polys:
        for i,o in enumerate(out):
            if o.contains(p.representative_point()): out[i]=o.difference(p); break
        else: out.append(p)
    g=unary_union(out); b=g.bounds; s=height/(b[3]-b[1]); g=affinity.scale(g,s,s,origin=(0,0)); b=g.bounds
    return affinity.translate(g,-(b[0]+b[2])/2,-(b[1]+b[3])/2)
def bed(m):
    b=m.bounding_box(); return m.translate([-(b[0]+b[3])/2,-(b[1]+b[4])/2,-b[2]])
def save(m,name):
    m=bed(m); t=tm(m); b=m.bounding_box()
    t.export(f'print/{name}.stl'); t.export(f'print/{name}.3mf')
    # flat contact area on bed
    area=sum(t.area_faces[(np.abs(t.triangles[:,:,2]).max(axis=1)<1e-3)])
    print(f"{name}: {b[3]-b[0]:.0f} x {b[4]-b[1]:.0f} x {b[5]-b[2]:.0f} mm, watertight={t.is_watertight}, bodies={len(m.decompose())}, bed contact {area/100:.0f} cm2, vol {m.volume()/1000:.0f} cm3")
# ---- main parts ----
rotor,_,_=build_rotor(); dock,caps=build_dock()
half=WR/2+SIDE_GAP
rstub=cylx(4.0,half-5.0,half+0.01,0,0)
cheekB=(dock^bx(half,200,-300,300,-300,300))+rstub
bodyA=(dock^bx(-200,half-0.001,-300,300,-300,300))-cylx(4.2,half-5.2,half+1,0,0)
save(rotor.rotate([90,0,0]),'FileCaddy_tray')
save(bodyA.rotate([0,-90,0]),'FileCaddy_dock_body')
save(cheekB.rotate([0,90,0]),'FileCaddy_right_cheek')
# ---- fit test: 3 pockets A (as designed), B (snug), C (loose) ----
V=[('A',19.5,52.5,1.5),('B',19.0,52.0,2.0),('C',20.0,53.0,1.0)]
X0=9.0; WELL=11.0; H=FL+PD
Ly=2*EW+sum(v[1] for v in V)+2*DV; Lx=X0+53.0+WELL
t=Manifold.cube([Lx,Ly,H]); y=EW
for name,T,Wd,lp in V:
    t-=Manifold.cube([Wd,T,PD+1]).translate([X0,y,FL])
    yc=y+T/2
    for yy,s in((y,1),(y+T,-1)):     # retaining lips along both long edges
        prof=Polygon([(yy,H),(yy+s*lp,H),(yy+s*lp,H-1.0),(yy,H-1.0-lp)])   # (y,z)
        m=Manifold.extrude(cs(prof),Wd-8).transform([[0,0,1,X0+4],[1,0,0,0],[0,1,0,0]]); t+=m
    sc=unary_union([box(yc-7,H-9,yc+7,H+1),Point(yc,H-9).buffer(7,resolution=24)])
    scm=lambda x0,x1: Manifold.extrude(cs(sc),x1-x0).transform([[0,0,1,x0],[1,0,0,0],[0,1,0,0]])
    t-=scm(X0-6.5,X0+0.01); t-=scm(X0+Wd-0.01,Lx+1)
    lab=Manifold.extrude(cs(text_poly(name,9)),0.8).rotate([90,0,0]).rotate([0,0,-90]).translate([0.8,yc,H/2-8])
    t-=lab
    y+=T+DV
save(t,'FileCaddy_fit_test')
