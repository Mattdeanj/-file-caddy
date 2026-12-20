"""V7 checks on the distributed meshes. Rigid geometry plus a follower-retraction search. No FEA."""
import numpy as np, trimesh as tm
from manifold3d import Mesh
from model import *
half=WR/2+SIDE_GAP
def bedoff(m):
    a,b,c,d,e,f=m.bounding_box(); return m.translate([-(a+d)/2,-(b+e)/2,-c]),[(a+d)/2,(b+e)/2,c]
def load(n):
    t=tm.load(f'print/{n}.3mf',force='mesh'); assert t.is_watertight and t.body_count==1,n
    return Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
def restore(n,m,rot):
    mb,off=bedoff(m.rotate(rot)); f=load(n); sd=(f-mb).volume()+(mb-f).volume()
    print(f'{n}: file vs rebuilt CAD symmetric difference {sd:.3f} mm3'); assert sd<0.5
    return f.translate(off).rotate([-r for r in rot])
r=restore('10-Tray',build_rotor(),[90,0,0])
d0,p0=build_dock(); d=restore('11-Dock',d0,[0,-90,0]); p=restore('12-Cheek-Standard',p0,[0,90,0])
pl=restore('12-Cheek-Light',build_dock(HF-0.4)[1],[0,90,0])
fb=lambda s: bx(half-3.0,half+CHK-TT+0.03,FOLLOW[0]-3.3,FOLLOW[0]+3.3,FOLLOW[1]-3.3,FOLLOW[1]+3.3) if s>0 else bx(-half-(CHK-TT)-0.03,-half+3.0,FOLLOW[0]-3.3,FOLLOW[0]+3.3,FOLLOW[1]-3.3,FOLLOW[1]+3.3)
fR=p^fb(1); fRl=pl^fb(1); fL=d^fb(-1)
rigid=(d-fb(-1))+(p-fb(1))
print('dock^cheek overlap',round((d^p).volume(),4))
print(f'pivot height {PH:.2f}; housing W {WD:.1f} x D {D.bounds[2]-D.bounds[0]:.1f} x H {D.bounds[3]+PH:.1f}')
env=prism(teeth2d(),-WR/2+SW,WR/2-SW)
for ax in (-0.5,0.0,0.5):
    st=[]
    for t in np.arange(0,130.01,0.5):
        q=r.translate([ax,0,0]).rotate([float(t),0,0]); e=env.rotate([float(t),0,0])
        st.append([(q^rigid).volume(),q.min_gap(rigid,3),e.min_gap(rigid,6),min(q.bounding_box()[2],e.bounding_box()[2])+PH,D.bounds[2]-min(q.bounding_box()[1],e.bounding_box()[1])])
    a=np.array(st); print(f'axial {ax:+.1f}: max rigid overlap {a[:,0].max():.4f} mm3, min rotor gap {a[:,1].min():.3f}, min handle-envelope gap {a[:,2].min():.3f}, min counter gap {a[:,3].min():.2f}, max depth in swing {a[:,4].max():.1f}')
    if ax==0: assert a[:,0].max()<1e-3 and a[:,2].min()>1.4
for t in (-0.5,130.4): print('overtravel',t,'deg overlap',round((r.rotate([float(t),0,0])^rigid).volume(),1),'mm3 (stops are hard)')
# ---- follower retraction needed at each angle ----
def need(f,q,sgn):
    if (f^q).volume()<1e-4: return 0.0
    lo,hi=0.0,3.2
    for _ in range(12):
        mid=(lo+hi)/2
        if (f.translate([sgn*mid,0,0])^q).volume()<1e-4: hi=mid
        else: lo=mid
    return hi
th=np.concatenate([np.arange(0,30.01,0.5),np.arange(35,91,5.0),np.arange(92,130.01,0.5)])
def prof(f,sgn,ax): return np.array([need(f,r.translate([ax,0,0]).rotate([float(t),0,0]),sgn) for t in th])
R0=prof(fR,1,0.0); L0=prof(fL,-1,0.0)
print('max |right-left| profile difference',round(np.abs(R0-L0).max(),3),'| max |mesh-designed| where engaged',round(np.abs(R0-np.maximum([delta_nom(t) for t in th],0)).max(),3))
def report(name,dl,dr):
    """dl, dr: per-side deflection arrays; k per side."""
    out=[]
    for E,mu in ((2400,0.20),(3000,0.30),(3500,0.35)):
        k=E*TW*TT**3/(4*LT**3); F=k*(dl+dr); phi=np.arctan(mu)
        ic=np.argmax(np.where(th<40,F,0)); io=np.argmax(np.where(th>90,F,0))
        To=F[io]*RF*np.tan(np.radians(A_OUT_O)+phi); Tc=F[ic]*RF*np.tan(np.radians(A_OUT_C)+phi)
        Tin_o=F[io]*RF*np.tan(np.radians(A_IN_O)+phi); Tin_c=F[ic]*RF*np.tan(np.radians(A_IN_C)+phi)
        out.append((E,mu,k,F[ic],F[io],Tc,To,Tin_c,Tin_o,F[0],F[-1]))
    print(name)
    for o in out: print('   E %d mu %.2f k %.2f N/mm/side | crest force closed %.2f N open %.2f N | detent torque to leave closed %.1f, to leave open %.1f N.mm | torque to enter closed %.1f, to enter open %.1f | preload at stops %.2f / %.2f N'%o)
    return out
print('free play at stops (deg): closed',th[np.argmax(R0>0.02)],' open',130-th[::-1][np.argmax(R0[::-1]>0.02)],'| deflection at stops',R0[0].round(3),R0[-1].round(3),'| crest closed',R0[th<40].max().round(3),'at',th[np.argmax(np.where(th<40,R0,0))],'deg; crest open',R0[th>90].max().round(3),'at',th[np.argmax(np.where(th>90,R0,0))],'deg')
print('running clear (deflection 0) from',th[(R0==0)&(th>3)].min(),'to',th[(R0==0)&(th<127)].max(),'deg')
nom=report('Standard cheek, nominal width',L0,R0)
# width error: total side clearance +/-0.4 mm => each side +/-0.2 once the two springs centre the tray
for e in (0.2,-0.2):
    report(f'total side clearance {"+" if e>0 else "-"}0.4 mm',prof(fL,-1,e),prof(fR,1,-e))
report('Light right cheek (left unchanged; tray re-centres 0.2 mm)',prof(fL,-1,0.2),prof(fRl,1,0.2))
worst=prof(fR,1,0.5).max(); print('tray forced hard against one cheek: max deflection',round(worst,2),'mm; outer-fibre strain %.2f%%'%(150*TT*worst/LT**2),'; nominal crest strain %.2f%%'%(150*TT*R0.max()/LT**2),'; at rest %.3f%%'%(150*TT*R0[0]/LT**2))
np.save('results_profile.npy',np.vstack([th,L0,R0]))
