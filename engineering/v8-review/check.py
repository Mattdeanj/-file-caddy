import sys; sys.path.insert(0,'.')
import numpy as np, trimesh as tm
from manifold3d import Mesh
from model import *
import build
half=WR/2+SIDE_GAP
def bedoff(m):
    a,b,c,d,e,f=m.bounding_box(); return [(a+d)/2,(b+e)/2,c]
def loadt(n): return tm.load(f'print/{n}.3mf',force='mesh')
def man(t): return Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
for n in ['00-Both-Tests','01-Pocket','02-Click','10-Tray','11-Dock','12-Cheek-Standard']:
    t=loadt(n); print(n,'watertight',t.is_watertight,'bodies',t.body_count,'extents',t.extents.round(2),'vol cc',round(t.volume/1000,2))
def restore(n,m,rot):
    off=bedoff(m.rotate(rot)); f=man(loadt(n)); mb=m.rotate(rot).translate([-off[0],-off[1],-off[2]])
    sd=(f-mb).volume()+(mb-f).volume(); print(f'{n}: file vs my rebuild of the CAD, symmetric difference {sd:.4f} mm3')
    return f.translate(off).rotate([-r for r in rot])
r=restore('10-Tray',build_rotor(),[90,0,0]); d0,p0=build_dock(); d=restore('11-Dock',d0,[0,-90,0]); p=restore('12-Cheek-Standard',p0,[0,90,0])
def fb(s):
    b=bx(half-3.0,half+CHK-TT+0.03,FOLLOW[0]-3.3,FOLLOW[0]+3.3,FOLLOW[1]-3.3,FOLLOW[1]+3.3); return b if s>0 else b.mirror([1,0,0])
fR=p^fb(1); fL=d^fb(-1); rigid=(d-fb(-1))+(p-fb(1))
env=prism(teeth2d(),-WR/2+SW,WR/2-SW)
print('closed: tray-to-dock min gap',round(r.min_gap(rigid,5),3))
# sweep with axial and radial pin offsets (pin 8.0 in 8.6 socket -> 0.3 radial)
worst=[]
for ax,dy,dz in [(0,0,0),(-.5,0,0),(.5,0,0),(0,.29,0),(0,-.29,0),(0,0,.29),(0,0,-.29),(.5,.2,.2),(-.5,-.2,.2),(.5,.2,-.2)]:
    mo=0;me=9;ang=None;first=None;last=None
    for t in np.arange(0,130.01,0.5):
        q=r.rotate([float(t),0,0]).translate([ax,dy,dz]); e=env.rotate([float(t),0,0]).translate([ax,dy,dz])
        v=(q^rigid).volume(); 
        if v>mo: mo=v;ang=t
        me=min(me,e.min_gap(rigid,6))
    print(f'offset axial {ax:+.1f} y {dy:+.2f} z {dz:+.2f}: max rigid overlap {mo:.4f} mm3 at {ang}, min handle-envelope gap {me:.2f}')
# where is the overlap for radial offsets? (stops engage early when the tray is displaced toward them)
def first_contact(sign,dy=0,dz=0):
    lo,hi=(0.0,-1.0) if sign<0 else (130.0,131.0)
    for _ in range(14):
        mid=(lo+hi)/2
        if (r.rotate([mid,0,0]).translate([0,dy,dz])^rigid).volume()>1e-5: hi=mid
        else: lo=mid
    return hi
print('cabinet stop angles (centred): closed %.3f open %.3f'%(first_contact(-1),first_contact(1)))
def need(f,q,sgn):
    if (f^q).volume()<1e-6: return 0.0
    lo,hi=0.0,3.2
    for _ in range(15):
        mid=(lo+hi)/2
        if (f.translate([sgn*mid,0,0])^q).volume()<1e-6: hi=mid
        else: lo=mid
    return hi
th=np.concatenate([np.arange(0,30.01,0.25),np.arange(35,91,5.0),np.arange(92,130.01,0.25)])
def prof(f,sgn,ax=0,dy=0,dz=0): return np.array([need(f,r.rotate([float(t),0,0]).translate([ax,dy,dz]),sgn) for t in th])
R0=prof(fR,1); L0=prof(fL,-1)
print('follower deflection per side: at closed %.3f, closed crest %.3f at %.2f deg, clear from %.2f to %.2f deg, open crest %.3f at %.2f deg, at open %.3f; L/R max diff %.4f'%(R0[0],R0[th<40].max(),th[np.argmax(np.where(th<40,R0,0))],th[(R0==0)&(th>3)].min(),th[(R0==0)&(th<127)].max(),R0[th>90].max(),th[np.argmax(np.where(th>90,R0,0))],R0[-1],np.abs(R0-L0).max()))
np.save('/tmp/v8chk/prof.npy',np.vstack([th,L0,R0]))
print('preload at the stops under combined errors (mm, left/right). wide = each follower 0.2 short (total side clearance 1.4):')
for lab,ax,dy,dz in [('centred',0,0,0),('tray 0.3 toward right cheek',0.3,0,0),('tray hard right 0.5',0.5,0,0),('pin 0.29 forward',0,-.29,0),('pin 0.29 back',0,.29,0),('pin 0.29 up',0,0,.29),('pin 0.29 down',0,0,-.29),('0.3 right + 0.29 forward',0.3,-.29,0),('0.3 right + 0.29 up',0.3,0,.29)]:
    out=[]
    for t in (0.0,130.0):
        # tray sits on whichever stop it meets: back off to the first non-overlapping angle
        tt=t
        for _ in range(40):
            if (r.rotate([tt,0,0]).translate([ax,dy,dz])^rigid).volume()<1e-5: break
            tt+= 0.05 if t==0 else -0.05
        q=r.rotate([tt,0,0]).translate([ax,dy,dz]); out+= [tt,need(fL,q,-1),need(fR,q,1)]
    print(f'  {lab:28s} closed rests at {out[0]:6.2f} deg: {out[1]:.3f}/{out[2]:.3f}  wide {max(out[1]-.2,0):.3f}/{max(out[2]-.2,0):.3f} | open rests at {out[3]:6.2f}: {out[4]:.3f}/{out[5]:.3f}  wide {max(out[4]-.2,0):.3f}/{max(out[5]-.2,0):.3f}')
# coupon
mt,ML,MR=build.mini()
cl=loadt('02-Click'); parts=cl.split(); print('click plate bodies',len(parts),[p.extents.round(1).tolist() for p in parts])
fbm=bx(-9.49,9.49,FOLLOW[0]-3.3,FOLLOW[0]+3.3,FOLLOW[1]-3.3,FOLLOW[1]+3.3)
rigm=(ML+MR)-fbm
def cfirst(sign):
    lo,hi=(0.0,-3.0) if sign<0 else (130.0,133.0)
    if (mt.rotate([lo,0,0])^rigm).volume()>1e-5: return 'overlap already at nominal'
    for _ in range(14):
        mid=(lo+hi)/2
        if (mt.rotate([mid,0,0])^rigm).volume()>1e-5: hi=mid
        else: lo=mid
    return round(hi,3)
print('coupon stop angles: closed',cfirst(-1),'open',cfirst(1))
w=max((mt.rotate([float(t),0,0])^rigm).volume() for t in np.arange(0,130.1,1.0)); print('coupon rigid overlap in travel',w)
fRm=MR^fbm; print('coupon follower deflection at 0 and 130:',round(need(fRm,mt,1),3),round(need(fRm,mt.rotate([130,0,0]),1),3))
print('cord hole radius from pivot',np.hypot(-14,48))
