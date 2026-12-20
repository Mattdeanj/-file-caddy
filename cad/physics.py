import numpy as np, trimesh
from model import *
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.array(me.vert_properties)[:,:3],np.array(me.tri_verts))
rotor,_,_=build_rotor(); dock,caps=build_dock(); dock=dock+caps
RHO=1.27e-3; FILL_T=0.55; FILL_D=0.50      # g/mm3, assumed printed fraction of solid volume
r=tm(rotor); d=tm(dock)
mt=r.volume*RHO*FILL_T; md=d.volume*RHO*FILL_D
# contents: foam ~1.5 g each at pocket centre, 6 files ~0.25 g each near rim
cm=[];cw=[]
for a in ROWS:
    for _ in range(2):
        cm.append(np.array([-UP+FL+24,a-AP])); cw.append(1.5); cm.append(np.array([XS+2,a-AP])); cw.append(1.5)
cw=np.array(cw); cm=np.array(cm); mc=cw.sum()
cgt=(np.array(r.center_mass[1:])*mt+(cm*cw[:,None]).sum(0))/(mt+mc); mT=mt+mc
print("tray %.0f g printed + %.0f g contents ; dock %.0f g ; total %.0f g"%(mt,mc,md,mT+md))
print("loaded tray CG rel pivot (closed): y=%.1f z=%.1f"%tuple(cgt))
g=9.81e-3 # N per g
rot=lambda p,t:(p[0]*np.cos(np.radians(t))-p[1]*np.sin(np.radians(t)), p[0]*np.sin(np.radians(t))+p[1]*np.cos(np.radians(t)))
print("gravity torque on tray (N.mm, + = toward OPEN):")
for t in (0,15,30,60,90,110,130): y,z=rot(cgt,t); print("  %3d deg: CG y=%6.1f  torque %+6.1f"%(t,y,-y*mT*g))
# base contact
bc=D.intersection(box(-300,-PH-1,300,-PH+0.3)).bounds; yf,yb=bc[0],bc[2]; print("base on counter y from %.1f to %.1f (depth %.1f)"%(yf,yb,yb-yf))
dcg=d.center_mass[1]; W=(mT+md)*g
for name,t in (("closed",0),("mid 60",60),("open",TH)):
    y,z=rot(cgt,t); Y=(md*dcg+mT*y)/(md+mT); print("%s: whole-unit CG y=%.1f ; margin to front edge %.1f mm, to back edge %.1f mm"%(name,Y,Y-yf,yb-Y))
# loads when open
al=np.radians(TH-90); axd=np.array([-np.sin(al),np.cos(al)])
y,z=rot(cgt,TH); Yo=(md*dcg+mT*y)/(md+mT)
print("OPEN: push a sponge along the file axis (down-and-back):")
for k,a in enumerate(ROWS):
    p=np.array(rot((XS,a-AP),TH)); arm=a-AP            # torque about pivot per N: +arm => toward open? 
    # force direction = -axd ; torque about pivot (x-axis) = y*Fz - z*Fy
    F=-axd; tq=p[0]*F[1]-p[1]*F[0]                    # + = rotates +theta (opening)
    # cabinet tipping about front edge / back edge per N
    P=np.array([p[0],p[1]+PH]); tf=(P[0]-yf)*F[1]-(P[1])*F[0]; 
    print("  row %d (%s): torque on tray %+5.1f N.mm per N (%s)"%(k,ISO[k],tq,"into the stop" if tq>0 else "against the catch"))
print("  vertical press on the front lip: cabinet tips forward above %.1f N"%(W*(Yo-yf)/abs(rot((XS,ZT+FT),TH)[0]-yf)))
lip=rot((XS-4,ZT+FT/2),TH); print("  lip at y=%.1f, z=%.1f above counter"%(lip[0],lip[1]+PH))
print("CLOSE by lifting the lip: cabinet front lifts if lift > %.1f N  -> max catch torque %.0f N.mm (lip radius %.0f mm)"%(W*(yb-Yo)/(yb-lip[0]), W*(yb-Yo)/(yb-lip[0])*np.hypot(*lip), np.hypot(*lip)))
y,z=rot(cgt,0); Yc=(md*dcg+mT*y)/(md+mT); hp=PH+ZT-7
print("OPEN from closed, pull forward in top pocket at %.0f mm height: cabinet tips above %.1f N, slides above ~%.1f N (mu 0.6)"%(hp,W*(Yc-yf)/hp,0.6*W))
print("   pocket radius from pivot %.0f mm"%np.hypot(-UP+18,ZT-7))
