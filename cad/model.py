"""File Caddy - parametric model. Side-plane coords: y = depth (back +), z = up, pivot at origin. X = width."""
import numpy as np
from shapely.geometry import Polygon, box, Point, LineString, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
from manifold3d import Manifold, CrossSection
# ---------------- parameters (mm) ----------------
SP_W, SP_H, SP_T = 53.0, 48.0, 20.0        # sponge (provisional, from brief)
FL=2.4; PD=48.0; RIM=FL+PD                 # rotor floor, pocket depth
EXP=20.0; TIPC=2.0                          # max exposed handle + clearance
EW=2.4; PT=19.5; DV=2.0                     # end wall, pocket thickness (0.5 squeeze), divider
PW=52.5; SW=9.0; CW=22.0                    # pocket width, outer side wall, centre well
A=2*EW+5*PT+4*DV                            # 110.3 stack length
WR=2*SW+2*PW+CW                             # 139 rotor width
ROWS=[EW+PT/2+k*(PT+DV) for k in range(5)]  # a of row centres; k=4 = FRONT row (#06), k=0 = rotary
UP, AP = 24.0, 44.0                         # pivot position in rotor frame (u,a)
TH = 130.0                                  # opening rotation -> files lean 40 deg toward operator
GAP=1.5; WALL=2.6; SIDE_GAP=0.5; CHK=3.0
WD=WR+2*SIDE_GAP+2*CHK                      # 146 overall width
FT, FB = 8.0, 3.5                           # sealing flanges at rim (top/bottom when closed)
LIP=1.5
XS=RIM-UP                                   # rim plane (closed) = seam
ZT=A-AP; ZB=-AP
def R2(g,th): return affinity.rotate(g,th,origin=(0,0))
def fillet(p,r): return p.buffer(-r).buffer(r)
def body2d():
    b=box(-UP,ZB,XS,ZT)
    # round the two front corners (R10 top, R6 bottom)
    c1=box(-UP,ZT-5,-UP+5,ZT).difference(Point(-UP+5,ZT-5).buffer(5,resolution=32))
    c2=box(-UP,ZB,-UP+5,ZB+5).difference(Point(-UP+5,ZB+5).buffer(5,resolution=32))
    b=b.difference(c1).difference(c2)
    ft=Polygon([(XS-2.4,ZT),(XS,ZT),(XS,ZT+FT),(XS-2.4,ZT+FT),(XS-2.4-FT,ZT)])
    fb=Polygon([(XS-2.4,ZB),(XS,ZB),(XS,ZB-FB),(XS-2.4,ZB-FB),(XS-2.4-FB,ZB)])
    return unary_union([b,ft,fb])
def teeth2d():
    return unary_union([box(XS,a-AP-3.2,XS+EXP+TIPC,a-AP+3.2) for a in ROWS])
KNOB_A=A-24
A_MAG=A-13.0; ZMAG=1.0
T_OPEN_SKIN=1.0; D_OPEN_SKIN=2.9      # open pair ends up 4.0 mm apart
T_CLOSE_SKIN=3.0; D_CLOSE_SKIN=3.8    # closing pair ends up 7.0 mm apart
BASE_Y=(); BASE_SKIN=0.8   # base magnets off (owner decision); set e.g. (-17.0,33.0) to restore
SLOT_X=(-WR/2+1.3,-WR/2+7.7)            # both dock slots share one top height -> one pause
def knob2d(): return box(-UP-8,KNOB_A-AP-9,-UP,KNOB_A-AP+9)
def rotor2d(): return unary_union([body2d(),teeth2d()])
def sweep(g,step=1.0): return unary_union([R2(g,t) for t in np.arange(0,TH+1e-6,step)])
S=sweep(rotor2d()); Sbody=sweep(body2d())
C=S.buffer(GAP,resolution=24)               # cavity (swept volume + running clearance)
C=unary_union([C,C.buffer(14,resolution=24).buffer(-14,resolution=24).intersection(box(XS,-20,200,200))])  # smooth the hood interior
zmin=S.bounds[1]; PH=-zmin+GAP+3.0          # pivot height above counter
# ---- dock side profile ----
back=C.bounds[2]
shell=C.buffer(WALL,resolution=24)
K=unary_union([box(XS+0.2,-200,200,200), box(-UP+0.0,-200,200,ZB-3.0)])
back=C.bounds[2]
plinth=box(-UP+1.0,-PH-10,back+WALL-10,-PH+24).buffer(-8).buffer(8,resolution=24).intersection(box(-200,-PH,200,200))
ring=shell.difference(C)
D=unary_union([ring.intersection(K), plinth.difference(C)])
D=D.intersection(box(-UP,-PH,300,300))
D=max(D.geoms,key=lambda g:g.area) if isinstance(D,MultiPolygon) else D
TOE=16.0
toe=box(-UP-TOE,-PH,-UP+3,-PH+3.0).difference(C)
D=unary_union([D,toe]); D=max(D.geoms,key=lambda g:g.area) if isinstance(D,MultiPolygon) else D
# cheek outline
hub=Point(0,0).buffer(17,resolution=48)
Kc=unary_union([box(XS-1.0,-200,200,200), hub, Polygon([(XS,26),(-6,-22),(-UP,ZB-6),(-UP,-200),(200,-200),(200,26)])])
cheek=unary_union([shell,plinth]).intersection(Kc).intersection(box(-UP,-PH,300,300))
cheek=unary_union([cheek,hub]); cheek=cheek.buffer(4).buffer(-8).buffer(4)
cheek=cheek.intersection(box(-300,-PH,300,300))
# stops (side zones only): regions of cavity never swept by the body, next to the flanges at end of travel
p_open=np.array(R2(Point(XS,ZB-FB/2),TH).coords[0]); p_closed=np.array([XS,ZT+FT/2])
free=C.difference(Sbody.buffer(0.15))
def blob(g,p,r):
    g=g.intersection(Point(*p).buffer(r)); 
    if isinstance(g,MultiPolygon): g=min(g.geoms,key=lambda q:q.centroid.distance(Point(*p)))
    return g
_op=R2(body2d(),TH); _lx=min(_op.exterior.coords,key=lambda c:c[1])[0]
stop_open=box(_lx-3,-PH+0.01,_lx+16,-PH+12).difference(S.buffer(0.12)).intersection(box(-UP-TOE,-PH,-UP+3,0)); stop_open=max(stop_open.geoms,key=lambda g:g.area) if isinstance(stop_open,MultiPolygon) else stop_open
stop_open_old=blob(free,p_open,9.0); stop_closed=blob(free.intersection(box(XS+0.2,-200,200,200)),p_closed,8.0)
SCREWS=[(44.0,-PH+7.0),(40.0,-PH+18.0),(-10.0,-PH+4.5),(XS+5.5,ZT-5.0)]
stop_closed2=unary_union([stop_closed,Point(XS+5.5,ZT-5.0).buffer(4.6,resolution=24),box(XS+0.2,ZT+ZMAG-4.6,XS+0.2+D_CLOSE_SKIN+3.4+1.6,ZT+ZMAG+4.6)]).intersection(free)
stop_closed2=max(stop_closed2.geoms,key=lambda g:g.area) if isinstance(stop_closed2,MultiPolygon) else stop_closed2
# ---------------- 3D helpers ----------------
def cs(poly):
    polys=list(poly.geoms) if hasattr(poly,'geoms') else [poly]
    cont=[]
    from shapely.geometry.polygon import orient
    for p in polys:
        if p.is_empty or p.area<1e-6: continue
        p=orient(p,1.0)
        cont.append(np.array(p.exterior.coords)[:-1])
        for h in p.interiors: cont.append(np.array(h.coords)[:-1])
    return CrossSection(cont)
def prism(poly,x0,x1):
    m=Manifold.extrude(cs(poly),x1-x0)
    return m.transform([[0,0,1,x0],[1,0,0,0],[0,1,0,0]])
def bx(x0,x1,y0,y1,z0,z1): return Manifold.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cylx(r,x0,x1,y,z,n=64): return Manifold.cylinder(x1-x0,r,r,n).rotate([0,90,0]).translate([x0,y,z])
def cyly(r,y0,y1,x,z,n=64): return Manifold.cylinder(y1-y0,r,r,n).rotate([-90,0,0]).translate([x,y0,z])
POCK_X=[(-WR/2+SW,-WR/2+SW+PW),(CW/2,CW/2+PW)]   # left (21 mm), right (25 mm)
def brand_poly(height=9.0):
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp=TextPath((0,0),"File Caddy",size=10,prop=FontProperties(fname="/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"))
    polys=[Polygon(p) for p in tp.to_polygons() if len(p)>=4]
    polys=[p.buffer(0) for p in polys]; polys.sort(key=lambda p:-p.area)
    out=[]
    for p in polys:
        placed=False
        for i,o in enumerate(out):
            if o.contains(p.representative_point()): out[i]=o.difference(p); placed=True; break
        if not placed: out.append(p)
    g=unary_union(out); b=g.bounds; s=height/(b[3]-b[1])
    g=affinity.scale(g,s,s,origin=(0,0)); b=g.bounds
    return affinity.translate(g,-(b[0]+b[2])/2,-(b[1]+b[3])/2)
def build_rotor():
    """closed pose, pivot at origin"""
    r=prism(body2d(),-WR/2,WR/2)
    for (x0,x1) in POCK_X:
        for a in ROWS:
            z0=a-AP-PT/2; z1=a-AP+PT/2
            r-=bx(x0,x1,-UP+FL,XS+1,z0,z1)
            for zz,sgn in((z0,1),(z1,-1)):
                lip=Polygon([(XS,zz),(XS,zz+sgn*LIP),(XS-1.0,zz+sgn*LIP),(XS-1.0-LIP,zz)])
                r+=prism(lip,x0+4,x1-4)
    for a in ROWS:   # finger scoops: centre well + outer walls
        sc=unary_union([box(XS-9,a-AP-7,XS+1,a-AP+7),Point(XS-9,a-AP).buffer(7,resolution=24)])
        r-=prism(sc,-CW/2-0.01,CW/2+0.01)
        r-=prism(sc,-WR/2+SW-6.5,-WR/2+SW+0.01); r-=prism(sc,WR/2-SW-0.01,WR/2-SW+6.5)
    for s in(-1,1):  # pivot sockets
        x0=s*WR/2; r-=cylx(4.3,min(x0,x0-s*5.6),max(x0,x0-s*5.6),0,0)
    MXc=WR/2-4.5; MD=4.4; MR=3.1
    blk=Polygon([(XS,ZT),(XS,ZT+FT),(XS-8,ZT+FT),(XS-16,ZT)])
    r+=prism(blk,WR/2-SW,WR/2)+prism(blk,-WR/2,-WR/2+SW)
    # sealed magnet cavities (left side only), filled during a print pause; tray prints front face down
    r-=cyly(3.2,-UP+T_OPEN_SKIN,-UP+T_OPEN_SKIN+3.4,-MXc,A_MAG-AP)      # open catch: 1.0 mm skin on the front face
    r-=cyly(3.2,XS-T_CLOSE_SKIN-3.4,XS-T_CLOSE_SKIN,-MXc,ZT+ZMAG)       # closing catch: under the rim face
    SLW=18.0
    slot=unary_union([box(-UP+5+4,ZT-14,-UP+31-4,ZT+1),box(-UP+5,ZT-10,-UP+31,ZT+1),Point(-UP+9,ZT-10).buffer(4,resolution=16),Point(-UP+27,ZT-10).buffer(4,resolution=16)])
    r-=prism(slot,-SLW/2,SLW/2)
    brand=prism_text()
    r-=brand
    knob=Manifold()
    return r,brand,knob
def prism_text():
    g=brand_poly(11.0)                       # text x -> X, text y -> Z ; on front face y=-UP, read from the front (-Y)
    m=Manifold.extrude(cs(g),0.8)           # XY text, extruded +Z
    m=m.rotate([90,0,0])                    # (x,y,z)->(x,-z,y): depth now -Y
    return m.translate([0,-UP+0.8,A/2-AP+18])
def build_dock():
    half=WR/2+SIDE_GAP
    sh=prism(D,-WD/2,WD/2)-prism(C,-half,half)
    ch=prism(cheek,half,WD/2)+prism(cheek,-WD/2,-half)
    stubs=cylx(4.0,half-5.0,half+0.01,0,0)+cylx(4.0,-half-0.01,-half+5.0,0,0)
    st=Manifold(); SWd=9.5; MXc=WR/2-4.5; MD=4.4; MR=3.1
    st+=prism(stop_closed2,half-SWd,half+0.01)+prism(stop_closed2,-half-0.01,-half+SWd)
    st+=prism(stop_open,-WD/2,WD/2)
    caps=cylx(10,WD/2-0.01,WD/2+0.8,0,0)+cylx(10,-WD/2-0.8,-WD/2+0.01,0,0)
    dock=sh+ch+stubs+st
    n=np.array([np.cos(np.radians(TH)),np.sin(np.radians(TH))])*-1.0     # into the pad, normal to the open tray face
    p0=np.array(R2(Point(-UP,A_MAG-AP),TH).coords[0])-n*0.3
    phi=np.degrees(np.arctan2(-n[0],n[1]))
    p0=np.array(R2(Point(-UP,A_MAG-AP),TH).coords[0])
    c=p0+n*(D_OPEN_SKIN+1.7); xs0,xs1=SLOT_X
    dock-=Manifold.cube([xs1-xs0,6.4,3.4],True).rotate([phi,0,0]).translate([(xs0+xs1)/2,c[0],c[1]])   # pad slot, disc on edge
    dock-=bx(xs0,xs1,XS+0.2+D_CLOSE_SKIN,XS+0.2+D_CLOSE_SKIN+3.4,ZT+ZMAG-3.2,ZT+ZMAG+3.2)               # hood-stop slot
    for yb in BASE_Y:                                   # base magnets (grip a steel tray): disc flat to the floor, 0.8 skin
        dock-=bx(xs0,xs1,yb-3.2,yb+3.2,-PH+BASE_SKIN,-PH+BASE_SKIN+3.4)          # left: sealed, same pause as the catch slots
        dock-=bx(half-6.4,half+0.01,yb-3.2,yb+3.2,-PH+BASE_SKIN,-PH+BASE_SKIN+3.4) # right: open to the joint face, closed by the cheek
    for (y,z) in SCREWS:
        dock-=cylx(1.3,half-8.0,half+0.01,y,z,24); dock-=cylx(1.7,half-0.01,WD/2+2,y,z,24)
    return dock, caps
def fan2d():
    """sponge face outline in (w,u): fan inside the 53 x 48 box"""
    top=[(26.5*np.sin(t)/np.sin(0.5),48-(1-np.cos(t))*26.5/np.sin(0.5)*0.35) for t in np.linspace(-0.5,0.5,21)]
    pts=[(-13,0),(13,0)]+[(x,z) for x,z in top[::-1]]
    return Polygon(pts).buffer(-1.5).buffer(1.5)
def build_sponges(full_block=False):
    out=[]
    for ci,(x0,x1) in enumerate(POCK_X):
        xc=(x0+x1)/2
        for k,a in enumerate(ROWS):
            if full_block: m=bx(xc-SP_W/2+0.25,xc+SP_W/2-0.25,-UP+FL,-UP+FL+SP_H,a-AP-PT/2+0.05,a-AP+PT/2-0.05)
            else:
                m=Manifold.extrude(cs(fan2d()),PT-0.1)        # (w,u,t)
                m=m.transform([[1,0,0,xc],[0,1,0,-UP+FL],[0,0,1,a-AP-PT/2+0.05]])
            out.append((ci,k,m))
    return out
ISO=['rotary','white','purple','gray','pink']   # k=0..4
PTG=['#f2f2f2','#7a3fa0','#f2f2f2','#e8c81e','#c8202a','#1f5fb4']  # SX(no ring, shown pale), S1 purple, S2 white, F1 yellow, F2 red, F3 blue
def build_files(seed=3):
    """returns list of dict(kind,col,k,parts) parts: handle, shaft, stop, ring"""
    rng=np.random.default_rng(seed); out=[]
    for ci,(x0,x1) in enumerate(POCK_X):
        L=21 if ci==0 else 25
        xc=(x0+x1)/2
        for k,a in enumerate(ROWS):
            for i in range(6):
                x=xc+(i-2.5)*8.0; z=a-AP+rng.uniform(-1,1)
                e=rng.uniform(15.5,19.5)             # exposed length above sponge
                top=XS-1.0+e
                if k==0:
                    hl=13.0; h=cyly(1.25,top-hl,top,x,z,24)+cyly(1.9,top-hl,top-hl+1.2,x,z,24); ring=cyly(1.32,top-4.2,top-2.6,x,z,24)
                    kind='rotary'
                else:
                    hl=11.0; h=cyly(2.0,top-hl+1.5,top-0.8,x,z,24)+Manifold.cylinder(1.5,1.1,2.0,24).rotate([-90,0,0]).translate([x,top-hl,z])+Manifold.cylinder(0.8,2.0,1.4,24).rotate([-90,0,0]).translate([x,top-0.8,z]); ring=None
                    kind='hand'
                emb=L-(e-hl)                          # blade length inside foam
                y_tip=top-hl-L
                shaft=Manifold.cylinder(L,0.12,0.45,12).rotate([-90,0,0]).translate([x,y_tip,z])
                stop=cyly(1.7,XS-1.0+1.0,XS-1.0+2.6,x,z,20)
                out.append(dict(kind=kind,k=k,ci=ci,i=i,handle=h,shaft=shaft,stop=stop,ring=ring,e=e,emb=emb))
    return out
if __name__=="__main__":
    print(f"A={A} WR={WR} WD={WD} PH={PH:.1f} XS={XS} back={back:.1f}")
    print("closed: depth %.1f  height %.1f  width %.1f"%(back+WALL+UP, PH+max(ZT+FT,C.bounds[3]+WALL), WD+2))
    op=R2(rotor2d(),TH); print("open front-most %.1f -> depth %.1f ; swing front %.1f -> %.1f"%(op.bounds[0],back+WALL-op.bounds[0],S.bounds[0],back+WALL-S.bounds[0]))
    print("stops area",stop_open.area,stop_closed.area)
