import numpy as np, trimesh, os, sys
from model import *
os.makedirs('out',exist_ok=True)
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts),process=False)
rotor,brand,knob=build_rotor(); dock,caps=build_dock()
sp=build_sponges(); files=build_files()
print("rotor vol %.0f cm3, dock vol %.0f cm3"%(rotor.volume()/1000,dock.volume()/1000), "genus",rotor.genus(),dock.genus())
# collision sweep
allf=Manifold()
for f in files: allf+=f['handle']+f['stop']+(f['ring'] if f['ring'] else Manifold())
moving=rotor+allf
blocks=Manifold()
for _,_,m in build_sponges(full_block=True): blocks+=m
worst=0
for th in np.arange(0,TH+0.01,2.5):
    v=(moving.rotate([th,0,0])^dock).volume(); worst=max(worst,v)
    if v>0.5: print("  interference at %.1f deg: %.1f mm3"%(th,v))
print("max rotor+files vs dock interference over 0..%g deg: %.2f mm3"%(TH,worst))
print("min gap rotor-dock closed %.2f open %.2f"%(moving.min_gap(dock,5),moving.rotate([TH,0,0]).min_gap(dock,5)))
# sponge blocks (full 53x48x20 compressed .5) inside pockets?
print("sponge full-block vs rotor interference: %.1f mm3 (lips only expected)"%((blocks^rotor).volume()))
# floor clearance
for th in (0,45,90,TH):
    b=moving.rotate([th,0,0]).bounding_box(); print(" th=%5.1f  y[%.1f,%.1f] z[%.1f,%.1f] -> above counter %.1f"%(th,b[1],b[4],b[2],b[5],b[2]+PH))
CUTX=31.0
def exp(m,name,th=0):
    mm=m.rotate([th,0,0]).translate([0,0,PH]); tm(mm).export('out/'+name+'.stl')
    c=mm.trim_by_plane([-1,0,0],-CUTX)
    if not c.is_empty(): tm(c).export('out/'+name+'_cut.stl')
for name,th in(('closed',0),('half',55),('open',TH)):
    exp(rotor,f'rotor_{name}',th); exp(brand,f'brand_{name}',th)
    for kind in('fan',):
        for k in range(5):
            m=Manifold()
            for ci,kk,g in sp:
                if kk==k: m+=g
            exp(m,f'sponge{k}_{name}',th)
    groups={}
    for f in files:
        key='shaft'; groups.setdefault(key,Manifold()); groups[key]+=f['shaft']
        groups.setdefault('stop',Manifold()); groups['stop']+=f['stop']
        if f['kind']=='rotary':
            groups.setdefault('gold',Manifold()); groups['gold']+=f['handle']
            groups.setdefault('ring%d'%f['i'],Manifold()); groups['ring%d'%f['i']]+=f['ring']
        else:
            groups.setdefault('h_'+ISO[f['k']],Manifold()); groups['h_'+ISO[f['k']]]+=f['handle']
    for key,m in groups.items(): exp(m,f'files_{key}_{name}',th)
exp(dock+caps,'dock')
# print-ready parts
half=WR/2+SIDE_GAP
dock=dock+caps
bodyA=dock^bx(-200,half-0.001,-300,300,-300,300); cheekB=dock^bx(half,200,-300,300,-300,300)
tm(bodyA.rotate([0,90,0])).export('out/PRINT_dock_body.stl'); tm(cheekB.rotate([0,-90,0])).export('out/PRINT_dock_cheek.stl')
tm(rotor.rotate([90,0,0])).export('out/PRINT_cradle.stl')
for n,m in(('dock_body',bodyA.rotate([0,90,0])),('cheek',cheekB.rotate([0,-90,0])),('cradle',rotor.rotate([90,0,0]))):
    b=m.bounding_box(); print(n,"print bbox %.0f x %.0f x %.0f, vol %.0f cm3"%(b[3]-b[0],b[4]-b[1],b[5]-b[2],m.volume()/1000))
