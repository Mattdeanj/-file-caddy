"""File Caddy - parametric model. Side-plane coords: y = depth (back +), z = up, pivot at origin. X = width."""
import numpy as np
from shapely.geometry import Polygon, box, Point, LineString, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
from manifold3d import Manifold, CrossSection
# ---------------- parameters (mm) ----------------
SP_W, SP_SIDE, SP_T = 48.0, 53.0, 20.0     # broad edge chord, sloping side, thickness (from a product photo; unmeasured)
H_STRAIGHT=float(np.sqrt(SP_SIDE**2-(SP_W/2)**2))   # 47.25: point to broad edge if that edge is straight
H_ARC=SP_SIDE                                        # 53.0: point to crown if the edge is an arc struck from the point
SP_H=H_STRAIGHT
# V14: the pocket is deliberately between the two. Envelope (RIM, pivot, hood) is V11's, unchanged; only the floor rises.
PD=51.5; RIM=55.4; FL=RIM-PD               # straight edge sits 4.25 below the rim, a full arc 1.5 above it
RIB_H=0.7; RIB_D=(9.0,17.0)                # V14 grip ribs on the long pocket walls: height, depth of each crest below the rim
EXP=23.0; TIPC=0.0                          # max exposed handle + clearance
EW=2.4; PT=19.5; DV=2.0                     # end wall, pocket thickness (0.5 squeeze), divider
PW=SP_W-0.5; SW=9.0; CW=22.0                    # pocket width, outer side wall, centre well
A=2*EW+5*PT+4*DV                            # 110.3 stack length
WR=2*SW+2*PW+CW                             # 135 rotor width
ROWS=[EW+PT/2+k*(PT+DV) for k in range(5)]  # a of row centres; k=4 = FRONT row (#06), k=0 = rotary
import os
UP, AP = float(os.environ.get("FC_UP",22.0)), float(os.environ.get("FC_AP",48.0))                         # pivot position in rotor frame (u,a)
TH = 130.0                                  # opening rotation -> files lean 40 deg toward operator
GAP=2.1; WALL=2.6; LAND=0.40; SIDE_GAP=0.5+LAND; CHK=3.0
WD=WR+2*SIDE_GAP+2*CHK                      # 142.8 overall width
FT, FB = 8.0, 3.5                           # sealing flanges at rim (top/bottom when closed)
LIP=1.5
XS=RIM-UP                                   # rim plane (closed) = seam
ZT=A-AP; ZB=-AP
# ---- V14 inherits the V9 detent (follower moved to 335 deg so both exit ramps lie across the print layers, not up them)
# ---- V8 detent: soft tongue in EACH cheek, follower runs clear in a V track and climbs a bump near each stop ----
AXLE_UP=0.25                                # V9: axles sit this much above the design axis, so the tray is on-axis once its 8.6 mm sockets hang on the 8.0 mm pins
RF=13.0; PHI0=335.0                         # follower radius from pivot, angle (deg)
FOLLOW=(RF*np.cos(np.radians(PHI0)),RF*np.sin(np.radians(PHI0)))
LT=40.0; TW=6.0; TT=2.2; SLOT=1.6           # tongue length, width, thickness; slot width
HF=2.4+LAND                                      # follower projection beyond the cheek inner face
PTIP=HF-SIDE_GAP                            # tip depth into the tray side when centred (1.9)
W0=1.2; CLR=0.4; RT=0.5                             # track floor half-width; running clearance under the tip
DS_C, DS_O = 0.45, 1.05                       # preload deflection at the closed stop (storage: lower load) and the open stop (working: firm)
DC_C, A_OUT_C, A_IN_C = 0.80, 30.0, 12.0     # closed bump: crest deflection, ramp leaving the stop, ramp approaching it
DC_O, A_OUT_O, A_IN_O = 1.5, 40.0, 15.0     # open bump
def R2(g,th): return affinity.rotate(g,th,origin=(0,0))
def fillet(p,r): return p.buffer(-r).buffer(r)
def body2d():
    b=box(-UP,ZB,XS,ZT)
    # 45 degree bed-side chamfers
    for z,sign in [(ZT,-1),(ZB,1)]:
        b=b.difference(Polygon([(-UP,z),(-UP+3,z),(-UP,z+sign*3)]))
    ft=Polygon([(XS-2.4,ZT),(XS,ZT),(XS,ZT+FT),(XS-2.4,ZT+FT),(XS-2.4-FT,ZT)])
    fb=Polygon([(XS-2.4,ZB),(XS,ZB),(XS,ZB-FB),(XS-2.4,ZB-FB),(XS-2.4-FB,ZB)])
    return unary_union([b,ft,fb])
def teeth2d():
    return unary_union([box(XS,a-AP-8.5,XS+EXP+TIPC,a-AP+8.5) for a in ROWS])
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
# V9: keep the pad 0.6 mm clear of the closed tray so bearing sag cannot seat the tray on the pad tip
stop_open=stop_open.difference(body2d().buffer(0.6)); stop_open=max(stop_open.geoms,key=lambda g:g.area) if isinstance(stop_open,MultiPolygon) else stop_open
stop_closed2=box(XS+.2,ZT+0.4,XS+7,ZT+FT+1).intersection(free).union(box(XS+.2,ZT+1,XS+5,ZT+FT))
# Only outside the envelope of all pocket openings. Left stop grows from bed cheek.
stop_closed2=stop_closed2.intersection(free)
TOP=(D.intersection(LineString([(0,53),(100,53)])).bounds[0]+4.6,53)
boss=Point(*TOP).buffer(6.2)
# Extra stock around tongue, including the free end.
cheek=cheek.union(box(FOLLOW[0]-9,FOLLOW[1]-6,FOLLOW[0]+LT+3,FOLLOW[1]+6).buffer(2)).intersection(box(-UP,-PH,300,300))
cheek=cheek.union(Point(-14.5,-PH+3.9).buffer(5.2).intersection(box(-UP-1.5,-PH,300,300)))   # V9: wider tab round the low front screw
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
    tp=TextPath((0,0),"File Caddy",size=10,prop=FontProperties(family="DejaVu Sans",weight="bold"))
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
    # V9: stencil ties. The islands inside e, a, d, d would otherwise be loose 2 mm dots on the first layer.
    ties=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        for h in q.interiors:
            c=Polygon(h).representative_point(); ties.append(box(c.x-0.5,c.y-height,c.x+0.5,c.y))
    if ties: g=g.difference(unary_union(ties))
    # Open up the narrow first-layer wedge between the second d and y.
    tail=max(g.geoms,key=lambda p:p.bounds[2])
    g=g.difference(tail).union(affinity.translate(tail,1.05,0))
    b=g.bounds
    return affinity.translate(g,-(b[0]+b[2])/2,-(b[1]+b[3])/2)
# Moving seam extensions. Keep the original hood and stop datums.
# These shift away from the hood as opening starts. Validate against the actual housing.
TOP_ADD=5.0
BOTTOM_ADD=1.0
def seal_extensions():
    edges=[]
    for z,sgn,h in [(ZT+FT,1,TOP_ADD),(ZB-FB,-1,BOTTOM_ADD)]:
        base=ZT if sgn==1 else ZB
        edges.append(Polygon([(XS,base),(XS,z+sgn*h),
          (XS-1.6,z+sgn*h),(XS-1.6-h-abs(z-base),base)]))
    return prism(unary_union(edges),-WR/2,WR/2)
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
                for dd in RIB_D:      # V14: local foam contact. Catch face (toward the floor) is 45 deg, prints unsupported.
                    yc=XS-dd; rib=Polygon([(yc-RIB_H-0.05,zz-sgn*0.05),(yc-RIB_H,zz),(yc,zz+sgn*RIB_H),(yc+1.3,zz),(yc+1.35,zz-sgn*0.05)])
                    r+=prism(rib,x0+4,x1-4)
    for a in ROWS:   # finger scoops: centre well + outer walls
        sc=unary_union([box(XS-9,a-AP-7,XS+1,a-AP+7),Point(XS-9,a-AP).buffer(7,resolution=24)])
        r-=prism(sc,-CW/2-0.01,CW/2+0.01)
        r-=prism(sc,-WR/2+SW-6.5,-WR/2+SW+0.01); r-=prism(sc,WR/2-SW-0.01,WR/2-SW+6.5)
    for s in(-1,1):  # pivot sockets
        x0=s*WR/2; r-=cylx(4.3,min(x0,x0-s*5.6),max(x0,x0-s*5.6),0,0)
        # Relieve the crown of a horizontal bore with a tangent roof.
        cap=Polygon([(3.04,-3.04),(5.55,-.53),(5.55,.53),(3.04,3.04)])
        r-=prism(cap,min(x0,x0-s*5.6),max(x0,x0-s*5.6))
        ch=cone(WR/2-0.7,WR/2+0.01,4.3,5.01,0,0)      # V9: 0.7 mm lead-in so the socket mouth cannot ride on the axle root flare
        r-=ch if s>0 else ch.mirror([1,0,0])
    blk=Polygon([(XS,ZT),(XS,ZT+FT),(XS-8,ZT+FT),(XS-16,ZT)])
    r+=prism(blk,WR/2-SW,WR/2)+prism(blk,-WR/2,-WR/2+SW)
    r+=seal_extensions()
    r-=track(1)+track(-1)                 # V8 cam tracks, one per side
    SLW=18.0
    slot=unary_union([box(-UP+5+4,ZT-14,-UP+31-4,ZT+1),box(-UP+5,ZT-10,-UP+31,ZT+1),Point(-UP+9,ZT-10).buffer(4,resolution=16),Point(-UP+27,ZT-10).buffer(4,resolution=16)])
    # Bevel the roof shoulders over the handhold to shorten the free span.
    roof=CrossSection([np.array([[-9.,-25.],[9.,-25.],[9.,1.],[3.,7.],[-3.,7.],[-9.,1.]])])
    r-=prism(slot,-SLW/2,SLW/2) ^ Manifold.extrude(roof,25).translate([0,0,ZT-18])
    brand=prism_text()
    r-=brand
    return r
def prism_text():
    g=brand_poly(8.0)                       # text x -> X, text y -> Z ; on front face y=-UP, read from the front (-Y)
    m=Manifold.extrude(cs(g),0.8)           # XY text, extruded +Z
    m=m.rotate([90,0,0])                    # (x,y,z)->(x,-z,y): depth now -Y
    return m.translate([0,-UP+0.8,A/2-AP+18])
def cone(x0,x1,r0,r1,y,z):
    return Manifold.cylinder(x1-x0,r0,r1,64).rotate([0,90,0]).translate([x0,y,z])
def spring_cut():
    """U-slot around a tongue LT long x TW wide, root at +y end."""
    y0=FOLLOW[0]-TW/2-0.5-SLOT/2; y1=FOLLOW[0]+LT; zc=FOLLOW[1]; o=TW/2+SLOT/2
    lines=LineString([(y1,zc+o),(y0,zc+o),(y0,zc-o),(y1,zc-o)])
    return lines.buffer(SLOT/2).union(Point(y1,zc+o).buffer(1.2)).union(Point(y1,zc-o).buffer(1.2))
def tongue_area():
    y0=FOLLOW[0]-TW/2-0.5; return box(y0-SLOT,FOLLOW[1]-TW/2-SLOT,FOLLOW[0]+LT+1.2,FOLLOW[1]+TW/2+SLOT)
def floor_nom(t):
    """Cam floor expressed as follower deflection (mm) vs tray angle for a point follower. Negative = clear."""
    Rr=np.radians(1)*RF; sh=RT/Rr                 # the flat tip touches a ramp RT ahead of its centre
    def bump(u,dc,aout,ain,ds):
        uc=sh+(dc-ds)/(np.tan(np.radians(aout))*Rr)
        return np.where(u<uc,dc-np.tan(np.radians(aout))*Rr*(uc-u),dc-np.tan(np.radians(ain))*Rr*(u-uc))
    t=np.asarray(t,dtype=float)
    return np.maximum(np.maximum(bump(t,DC_C,A_OUT_C,A_IN_C,DS_C),bump(TH-t,DC_O,A_OUT_O,A_IN_O,DS_O)),-CLR)
def delta_nom(t):
    """Deflection of the real follower (flat tip radius RT) = floor profile dilated by the tip."""
    sh=RT/(np.radians(1)*RF); return float(np.max(floor_nom(t+np.linspace(-sh,sh,41))))
def track(side):
    """V-groove cam in the tray side wall. Floor depth follows delta_nom; 45 degree walls, check the unsupported sector in the slicer."""
    ts=np.arange(-9.0,TH+9.01,0.5); secs=[]
    ph0=np.arctan2(FOLLOW[1],FOLLOW[0])
    for t in ts:
        d=PTIP-float(floor_nom(t))
        if t<-5: d=min(d,max(0.05,d*(t+9)/4))
        if t>TH+5: d=min(d,max(0.05,d*(TH+9-t)/4))
        a=ph0-np.radians(t); e=np.array([np.cos(a),np.sin(a)])
        xf=WR/2-d; xo=WR/2+0.1; wo=W0+d+0.1
        pts=[(xf,*(e*(RF-W0))),(xf,*(e*(RF+W0))),(xo,*(e*(RF-wo))),(xo,*(e*(RF+wo)))]
        secs.append(np.array([(side*p[0],p[1],p[2]) for p in pts]))
    m=Manifold.batch_hull([Manifold.hull_points(np.vstack([secs[i],secs[i+1]])) for i in range(len(secs)-1)]) if False else None
    out=Manifold()
    parts=[Manifold.hull_points(np.vstack([secs[i],secs[i+1]])) for i in range(len(secs)-1)]
    return Manifold.batch_boolean(parts,__import__('manifold3d').OpType.Add)

def follower(side,hf):
    half=WR/2+SIDE_GAP; x_tip=half-hf; x_base=half+(CHK-TT)
    c=cone(x_tip,x_base+0.02,RT,RT+(x_base-x_tip)*np.tan(np.radians(30)),*FOLLOW)
    return c if side>0 else c.mirror([1,0,0])
def tongue_relief(side):
    half=WR/2+SIDE_GAP
    m=prism(tongue_area(),half-0.01,half+(CHK-TT))      # thin the tongue from the inner face
    return m if side>0 else m.mirror([1,0,0])
def thumb_rest():
    """Fixed thumb reaction above the hood. The dock prints in +X.
    The underside follows the existing outer slope. A convex launch from
    inside the shell limits the outward cantilever on the early layers.
    """
    root=Polygon([(37,75.3),(39,74.3),(45,70.8),(45,71.4),(39,75.1),(37,76.0)]).convex_hull
    top=Polygon([(37,75.3),(37,80.3),(42,80.3),(50,68.8),
                 (50,67.5),(45,70.8),(39,74.3)]).convex_hull
    pad=top.buffer(-1.1).buffer(1.1)
    foot=prism(root,-27,-26.8)
    return Manifold.batch_hull([foot,prism(pad,-16,16),prism(root,26.8,27)]).translate([0,0,1.55])

def pivot_land():
    """Right thrust face at x=68. Mirror for left. Integral axle unchanged."""
    a=WR/2+0.5
    return (cylx(6.35,a,a+LAND+.1,0,AXLE_UP)+cylx(4,a-5,a+.05,0,AXLE_UP)
            +cone(a-.38,a+.05,3.97,4.25,0,AXLE_UP))

# Positive angle rotates the top of the loose cheek toward the front.
TWIST=16.
STUDS=[(-14.3,-55.25),(60.,-52.2),TOP]
NECK=2.35
HEAD=3.85
RUN=.35
BACKUP=[(-5.6,-56.6),(65.4,40.)]
PILOT=1.30
BOSS_R=3.3
ROOT=49.
TOOTH=9.80
PIN=box(10.2,-58.2,13.8,-54.2)
BEAM=Polygon([(3,-53.7),(8,-55.95),(TOOTH,-55.95),(TOOTH,-53.7),(ROOT+2,-53.7),(ROOT+2,-51.5),(3,-51.5)])
from functools import lru_cache
@lru_cache(None)
def slot_at(y,z):
    # Looser secondary posts. A flared entry narrows toward the closed seat.
    base=NECK+RUN+(.0 if (y,z)==STUDS[0] else .10)
    pts=[]
    for a in np.linspace(0,TWIST+2,37):
        c=affinity.rotate(Point(y,z),-a,origin=(0,AXLE_UP))
        pts.append(c.buffer(base+min(.60,.11*a),resolution=24))
    return unary_union([pts[i].union(pts[i+1]).convex_hull for i in range(len(pts)-1)]).simplify(.002,preserve_topology=True)
@lru_cache(None)
def plate_shape(rescue=False):
    blank=cheek.union(boss).union(stop_closed2)
    if rescue:
        # Straight entry with all studs and keeper intact. Open the two edge cutouts.
        p=cheek.union(stop_closed2).union(Point(*BACKUP[1]).buffer(4.4))
        for y,z in STUDS:
            cut=Point(y,z).buffer(4.85)
            if y<0:cut=cut.union(box(-30,z-4.85,y,z+4.85)).union(box(-30,-63,y+4.85,z))
            elif z<0:cut=cut.union(box(y-4.85,-63,y+4.85,z))
            else:cut=cut.union(box(y, z-4.85,85,z+4.85))
            p=p.difference(cut)
        p=p.difference(box(9,-62,15,-53.0).buffer(.25))
        return p.buffer(-.7).buffer(.7)
    cut=box(-8,-62,16,-48.4).union(box(0,-54.95,ROOT,-48.4))
    cut=cut.buffer(-1.15).buffer(1.15)
    p=blank.difference(cut).union(BEAM).buffer(.50).buffer(-.50)
    for pt in STUDS:p=p.difference(slot_at(*pt))
    return p
def retainer(y,z):
    x=WD/2
    # 0.75 mm quarter-round transitions into neck, printable by decreasing radius.
    root=Manifold()
    for a,b in zip(np.linspace(0,90,10)[:-1],np.linspace(0,90,10)[1:]):
        def pt(t):return x-3.02+.75*(1-np.cos(np.radians(t))),NECK+.75*(1-np.sin(np.radians(t)))
        xa,ra=pt(a);xb,rb=pt(b)
        root+=cone(xa,xb,ra,rb,y,z)
    return root+cylx(NECK,x-3.4,x-.13,y,z)+cone(x-.13,x+1.37,NECK,HEAD,y,z)+cylx(HEAD,x+1.37,x+2.8,y,z)
def build_dock(hf=HF,rescue=False):
    half=WR/2+SIDE_GAP
    body=prism(D.union(stop_open),-WD/2,half-.01)+prism(cheek,-WD/2,-half)
    body+=prism(stop_closed2,-half-.02,-half+7.0)
    body+=pivot_land().mirror([1,0,0])+thumb_rest()
    by,bz=TOP
    body+=cylx(4.6,59,half-.01,by,bz)
    body+=Manifold.batch_hull([cylx(.65,50,50.1,by-3.5,bz),cylx(4.6,59,59.1,by,bz)])
    # left spring: tongue in the bed-side cheek
    body-=prism(spring_cut(),-WD/2-1,-half+1)
    body-=tongue_relief(-1)
    body+=follower(-1,HF)
    plate=prism(plate_shape(rescue),half,WD/2)
    plate+=prism(stop_closed2.difference(D.buffer(.3)),half-7.0,half+.05)
    plate+=pivot_land()
    plate-=prism(spring_cut(),half-1,WD/2+1)
    plate-=tongue_relief(1)
    plate+=follower(1,hf)
    for y,z in STUDS:body+=retainer(y,z)
    body+=prism(PIN,half-.4,WD/2-.2)
    # Extra shell stock at upper recovery screw, flaring outward from the hood.
    sy,sz=BACKUP[1]
    body+=Manifold.batch_hull([cylx(.45,57.05,57.15,sy-.85,sz),cylx(BOSS_R,60.9,61.0,sy,sz)])
    body+=cylx(BOSS_R,60.9,half-.01,sy,sz)
    for y,z in BACKUP:
        body-=cylx(PILOT,half-8,half+.1,y,z)
        if rescue:plate-=cylx(1.75,half-.1,WD/2+.1,y,z)
    if not rescue:
        # Inner face relief over the reinforced stud roots.
        for y,z in STUDS:
            for i,extra in enumerate([.62,.42,.22]):
                plate-=prism(slot_at(y,z).buffer(extra,resolution=3).simplify(.006),half-.05,half+.20*(i+1))
    return body,plate

def fan2d():
    """Uncompressed cross-section, 48 mm straight across by 53 mm normal height."""
    return Polygon([(-SP_W/2,SP_H),(0,0),(SP_W/2,SP_H)])

def build_sponges(full_block=False):
    # Visual surrogate for compression. 0.05 mm/side numerical clearance.
    out=[]
    for ci,(x0,x1) in enumerate(POCK_X):
        for k,a in enumerate(ROWS):
            xc=(x0+x1)/2
            outline=box(-SP_W/2,0,SP_W/2,SP_H) if full_block else fan2d()
            outline=affinity.scale(outline,(PW-.10)/SP_W,(PD-.10)/SP_H,origin=(0,0))
            block=Manifold.extrude(cs(outline),PT-.10).translate([xc,-UP+FL+.05,a-AP-PT/2+.05])
            z=a-AP; w=PT/2-.05
            neck=Polygon([(-UP,z-w),(XS-2.6,z-w),(XS-1.1,z-w+LIP),(XS,z-w+LIP),
                (XS,z+w-LIP),(XS-1.1,z+w-LIP),(XS-2.6,z+w),(-UP,z+w)])
            out.append((ci,k,block^prism(neck,x0,x1)))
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
                x=xc+(i-2.5)*5.0; z=a-AP+rng.uniform(-1,1)
                e=rng.uniform(17.5,20.5)             # exposed length above sponge
                top=XS+e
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
