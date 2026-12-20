"""Mass, centre of gravity and operating forces from the proxy slices (extrusion-weighted toolpaths)."""
import re, numpy as np
from paths import paths
from model import *
half=WR/2+SIDE_GAP
def part(n):
    m=0; c=np.zeros(3); sup=[]
    for x,y,X,Y,z,de,kind in paths(f'tmp/{n}-s0.gcode'):
        if kind=='Skirt/Brim': continue
        w=de*np.pi*.875**2*1.24/1000; m+=w; c+=w*np.array([(x+X)/2-128,(y+Y)/2-128,z-.1])
    return m,c/m
def supports(n):
    b=[]
    for x,y,X,Y,z,de,kind in paths(f'tmp/{n}-s1.gcode'):
        if 'upport' in kind: b.append((x-128,y-128,z))
    b=np.array(b); return None if len(b)==0 else (b.min(0).round(1),b.max(0).round(1))
for n in ('10-Tray','11-Dock','12-Cheek-Standard','02-Click'): print(n,'support zone if enabled (bed x,y,z min/max):',supports(n))
mt,ct=part('10-Tray'); md,cd=part('11-Dock'); mp,cp=part('12-Cheek-Standard')
# bed frame -> side-plane (y,z about pivot). Tray: rotate [90,0,0] then centred; front face on bed.
ty=ct[2]-UP; tz=(ZT+FT+ZB-FB)/2-ct[1]            # bed z = depth from front face; bed y = -z_model (centred on tray extents incl. flanges)
load=30.0; lc=np.array([XS-UP*0+ -UP+FL+SP_H*0.55 + UP*0, (ZT+ZB)/2])   # contents: mid-pocket depth, mid-height
lc=np.array([-UP+FL+0.55*SP_H,(ZT+ZB)/2])
cg=(mt*np.array([ty,tz])+load*lc)/(mt+load); M=mt+load
# dock: rotate [0,-90,0]; bed x = model z? keep simple: use area centroid check instead of trusting axes
dy=cd[1]+(D.bounds[2]+D.bounds[0])/2; py=cp[1]+(cheek.union(boss).bounds[2]+cheek.bounds[0])/2
Yd=(md*dy+mp*py)/(md+mp); W=9.81e-3*(M+md+mp)
front,_,rear,_=D.intersection(box(-300,-PH-1,300,-PH+.0001)).bounds
print(f'tray {mt:.1f} g + {load:.0f} g contents, dock {md:.1f} g, cheek {mp:.1f} g, total weight {W:.2f} N')
print(f'loaded tray CG about pivot (closed): y {cg[0]:.2f} (+ = toward the hood), z {cg[1]:.2f}; gravity reverses at {np.degrees(np.arctan2(cg[0],cg[1])):.1f} deg; dock+cheek CG y {Yd:.1f}; base contact y {front:.1f} .. {rear:.1f}')
def grav(t): return -9.81e-3*M*R2(Point(*cg),t).x      # + = toward open
def Y(t): return (M*R2(Point(*cg),t).x+(md+mp)*Yd)/(M+md+mp)
for t in (0,2.5,5,10,20,30,60,90,110,120,125,130): print(f'  {t:5.1f} deg: gravity torque {grav(t):+6.1f} N.mm (+ = opening), whole-unit CG y {Y(t):.1f}')
pocket=np.array([-UP+18,ZT-7]); lip=np.array(R2(Point(XS-1.2,ZT+FT-1),TH).coords[0])
print(f'opening grip (top pocket) radius {np.hypot(*pocket):.1f} mm at height {pocket[1]+PH:.0f} mm; closing lip at y {lip[0]:.1f}, z {lip[1]+PH:.1f} above counter, horizontal arm {abs(lip[0]):.1f}, radius {np.hypot(*lip):.1f}')
mu_c=0.25
print(f'limits: slide {mu_c*W:.2f} N (counter friction {mu_c}); forward tip from a horizontal pull at the pocket {W*(Y(0)-front)/(pocket[1]+PH):.2f} N; front lifts from a vertical pull on the lip {W*(rear-Y(130))/(rear-lip[0]):.2f} N; downward press on the lip tips at {W*(Y(130)-front)/(front-lip[0]):.2f} N')
prof=np.load('results_profile.npy'); th,dl,dr=prof
for E,mu in ((2400,.2),(3000,.3),(3500,.35)):
    k=E*TW*TT**3/(4*LT**3); phi=np.arctan(mu); F=k*(dl+dr)
    Fc=F[th<40].max(); Fo=F[th>90].max(); tc=th[np.argmax(np.where(th<40,F,0))]; to=th[np.argmax(np.where(th>90,F,0))]
    out_c=Fc*RF*np.tan(np.radians(A_OUT_C)+phi)-grav(tc); out_o=Fo*RF*np.tan(np.radians(A_OUT_O)+phi)+grav(to)
    in_c=Fc*RF*np.tan(np.radians(A_IN_C)+phi)+grav(tc+1); in_o=Fo*RF*np.tan(np.radians(A_IN_O)+phi)-grav(to-1)
    print(f'E {E} mu {mu}: open it: {out_c:.1f} N.mm = {out_c/np.hypot(*pocket):.2f} N at the pocket | close it: {out_o:.1f} N.mm = {out_o/abs(lip[0]):.2f} N vertical lift on the lip | pink-row pull before the tray starts to move {(grav(130)+F[-1]*RF*np.tan(np.radians(A_OUT_O)+phi))/54.15:.2f} N, before it lets go {out_o/54.15:.2f} N | rotary push before it lets go {out_o/31.85:.2f} N | extra push needed to seat: closed {max(in_c,0):.1f}, open {max(in_o,0):.1f} N.mm')
