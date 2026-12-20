"""V9 checks on the exported meshes. Rigid geometry, follower retraction search, and an as-printed (0.2 mm layered) cam. No FEA."""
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
    b=bx(half-3.2,half+CHK-TT+0.03,FOLLOW[0]-3.4,FOLLOW[0]+3.4,FOLLOW[1]-3.4,FOLLOW[1]+3.4); return b if s>0 else b.mirror([1,0,0])
fL=d^fb(-1); FR={n:P[n]^fb(1) for n in P}; fR=FR['Standard']; rigid=(d-fb(-1))+(p-fb(1))
print('dock^cheek overlap %.4f'%(d^p).volume(), '| housing %.1f W x %.1f D x %.1f H, pivot %.2f above counter'%(WD,D.bounds[2]-D.bounds[0],D.bounds[3]+PH,PH))
env=prism(teeth2d(),-WR/2+SW,WR/2-SW)
print('\n-- rigid sweep 0..130 deg in 0.5 deg steps, tray displaced inside its bearing play (axial, back, up) --')
SEAT_OFF=(0,0.0,AXLE_UP-0.295)
PLAY=0.30                                   # radial bearing play: 8.6 mm socket on 8.0 mm pin
SEAT=(0.0,AXLE_UP-PLAY+0.005)                     # tray offset from the design axis when hanging on its pins
def pin(ey,ez): return (ey,AXLE_UP+ez)      # tray offset for a socket displaced (ey,ez) from the pin centre
cases=[('hanging on pins (normal)',a,*SEAT) for a in (0,-.5,.5)]+[('socket centred on pin',0,*pin(0,0))]
cases+=[('play %d deg'%q,a,*pin(.29*np.cos(np.radians(q)),.29*np.sin(np.radians(q)))) for q in (0,45,90,135,180,225,315) for a in (0,.5)]
for lab,ax,dy,dz in cases:
    mo=0;me=9;mc=9;dep=0
    for t in np.arange(0.5,129.01,0.5):
        q=r.rotate([float(t),0,0]).translate([ax,dy,dz]); e=env.rotate([float(t),0,0]).translate([ax,dy,dz])
        v=(q^rigid).volume(); mo=max(mo,v); me=min(me,e.min_gap(rigid,6)); mc=min(mc,min(q.bounding_box()[2],e.bounding_box()[2])+PH)
        dep=max(dep,D.bounds[2]-min(q.bounding_box()[1],e.bounding_box()[1]))
    v0=(r.translate([ax,dy,dz])^rigid).volume(); v1=(r.rotate([130.,0,0]).translate([ax,dy,dz])^rigid).volume()
    print(f'{lab:26s} axial {ax:+.1f} (tray offset back {dy:+.2f}, up {dz:+.2f}): overlap between the stops {mo:.4f} mm3; at 0 deg {v0:.2f}, at 130 deg {v1:.2f}; handle-envelope gap {me:.2f}; counter gap {mc:.2f}; swing depth {dep:.1f}')
def first_contact(sign,off=SEAT_OFF):
    lo,hi=(0.5,-1.5) if sign<0 else (129.5,131.5)
    for _ in range(16):
        mid=(lo+hi)/2
        if (r.rotate([mid,0,0]).translate(list(off))^rigid).volume()>1e-5: hi=mid
        else: lo=mid
    return hi
c0,c1=first_contact(-1),first_contact(1); print('\nstop angles, tray hanging on its pins: closed %.3f, open %.3f'%(c0,c1))
def need(f,q,sgn,tol=1e-6):
    if (f^q).volume()<tol: return 0.0
    lo,hi=0.0,3.4
    for _ in range(15):
        mid=(lo+hi)/2
        if (f.translate([sgn*mid,0,0])^q).volume()<tol: hi=mid
        else: lo=mid
    return hi
th=np.concatenate([np.arange(0,30.01,0.25),np.arange(35,91,5.0),np.arange(92,130.01,0.25)])
def prof(f,sgn,body=None,off=SEAT_OFF):
    body=r if body is None else body
    return np.array([need(f,body.rotate([float(t),0,0]).translate(list(off)),sgn) for t in th])
def describe(lab,a):
    print(f'{lab}: at closed {a[0]:.3f}, closed crest {a[th<40].max():.3f} at {th[np.argmax(np.where(th<40,a,0))]:.2f} deg, clear {th[(a==0)&(th>3)].min():.2f}..{th[(a==0)&(th<127)].max():.2f} deg, open crest {a[th>90].max():.3f} at {th[np.argmax(np.where(th>90,a,0))]:.2f} deg, at open {a[-1]:.3f}')
R0=prof(fR,1); L0=prof(fL,-1)
print('\n-- follower deflection per side (mm), ideal mesh --'); describe('right, Standard',R0); print('left/right max difference %.4f; max |mesh - designed| %.3f'%(np.abs(R0-L0).max(),np.abs(R0-np.maximum([delta_nom(t) for t in th],0)).max()))
np.save('results/profile.npy',np.vstack([th,L0,R0]))
print('\n-- preload at the stops under combined errors (mm, left/right). "short" = each follower 0.2 mm short (1.4 mm total side clearance) plus 0.1 mm tip rounding --')
for lab,off in [('hanging on pins (normal)',SEAT_OFF),('  + tray 0.25 toward right cheek',(.25,)+SEAT_OFF[1:]),('socket centred on pin',(0,)+pin(0,0)),('play forward',(0,)+pin(-.29,0)),('play back',(0,)+pin(.29,0)),('lifted to top of play',(0,)+pin(0,.29)),('tight sockets (0.15 play), hanging',(0,0,AXLE_UP-0.15))]:
    o=[]
    for sgn in (-1,1):
        tt=first_contact(sgn,off); tt=tt+0.02 if sgn<0 else tt-0.02
        q=r.rotate([tt,0,0]).translate(list(off)); o+=[tt,need(fL,q,-1),need(fR,q,1)]
    print(f'  {lab:36s} closed rests at {o[0]:6.2f} deg: {o[1]:.3f}/{o[2]:.3f}, short {max(o[1]-.3,0):.3f}/{max(o[2]-.3,0):.3f} | open rests at {o[3]:6.2f} deg: {o[4]:.3f}/{o[5]:.3f}, short {max(o[4]-.3,0):.3f}/{max(o[5]-.3,0):.3f}')
print('\n-- right cheek variants (left spring fixed; tray re-centres by half the difference) --')
for n,h in build.CHEEKS:
    s=(h-HF)/2; a=np.maximum(R0+s,0)*(R0>0)
    print(f'  {n}: follower {h:.1f} mm; per-side deflection closed {max(R0[0]+s,0):.3f}, closed crest {R0[th<40].max()+s:.3f}, open crest {R0[th>90].max()+s:.3f}, open {R0[-1]+s:.3f}')
worst=R0.max()+0.5; print('\ntray forced hard against one cheek at the open crest: %.2f mm deflection, strain %.2f%%; nominal crest %.2f%%; at rest open %.2f%%, closed %.2f%%'%(worst,150*TT*worst/LT**2,150*TT*R0.max()/LT**2,150*TT*R0[-1]/LT**2,150*TT*R0[0]/LT**2))
