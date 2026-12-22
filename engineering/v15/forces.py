"""V15 forces and stability from the proxy slices (extrusion-weighted mass and CG) and simulated contact."""
import re, numpy as np
from model import *
import build
from extrusion import paths
def part(n):
    m=0;c=np.zeros(3)
    for x,y,X,Y,z,de,kind in paths(f'tmp/{n}-s0.gcode'):
        if kind=='Skirt/Brim':continue
        w=de*np.pi*.875**2*1.24/1000;m+=w;c+=w*np.array([(x+X)/2-128,(y+Y)/2-128,z-.1])
    return m,c/m
mt,ct=part('10-Tray');md,cd=part('11-Dock');mp,cp=part('12-Cheek-Standard')
zlo=ZB-FB-BOTTOM_ADD; zhi=ZT+FT+TOP_ADD
ty=ct[2]-UP; tz=(zlo+zhi)/2-ct[1]
front,_,rear,_=D.intersection(box(-300,-PH-1,300,-PH+.0001)).bounds
dy=cd[1]+(D.bounds[2]+D.bounds[0])/2; cb=plate_shape().bounds; py=cp[1]+(cb[2]+cb[0])/2
th,dl,dr=np.load('results/profile.npy'); arc=np.radians(th)*RF
lip=np.array(R2(Point(XS-0.8,zhi-1),TH).coords[0]); pocket=np.array([-UP+5,ZT-7]); rows=[ROWS[k]-AP for k in range(5)]
print(f'tray {mt:.1f} g, CG ({ty:.2f},{tz:.2f}) about the pivot; dock {md:.1f} g; cheek {mp:.1f} g; printed total {mt+md+mp:.0f} g')
print('row arms about the pivot, rotary to pink:',np.round(rows,2),'| opening grip horizontal arm %.1f mm at %.0f mm height | closing lip arm %.1f mm'%(pocket[1],pocket[1]+PH,abs(lip[0])))
def run(lab,load,lc,dshift=0.0,kscale=1.0,drag=2.0,verbose=True):
    M=mt+load; cg=(mt*np.array([ty,tz])+load*np.array(lc))/M if load else np.array([ty,tz])
    W=9.81e-3*(M+md+mp); Yd=(md*dy+mp*py)/(md+mp)
    grav=lambda t:-9.81e-3*M*R2(Point(*cg),t).x
    Y=lambda t:(M*R2(Point(*cg),t).x+(md+mp)*Yd)/(M+md+mp)
    lim=(0.25*W, 0.15*W, W*(Y(0)-front)/(pocket[1]+PH), W*(rear-Y(130))/(rear-lip[0]), 0.25*W/(np.sin(np.radians(40))+0.25*np.cos(np.radians(40))), 0.15*W/(np.sin(np.radians(40))+0.15*np.cos(np.radians(40))))
    if verbose: print(f'--- {lab}: weight {W:.2f} N; gravity {grav(0):+.1f} N.mm closed, {grav(130):+.1f} open, reverses at {np.degrees(np.arctan2(cg[0],cg[1])):.1f} deg | cabinet slides at {lim[0]:.2f} N (counter friction 0.25) or {lim[1]:.2f} N (0.15); tips at {lim[2]:.2f} N on the pocket; front lifts at {lim[3]:.2f} N on the lip; slides on a file-axis pull at {lim[4]:.2f} N (0.25) or {lim[5]:.2f} N (0.15)')
    out=[]
    for E,mu in ((2400,.2),(3000,.3),(3500,.35)):
        k=kscale*E*TW*TT**3/(4*LT**3); d=np.where(dl>0,np.maximum(dl+dshift,0),0); N=2*k*d
        s=np.gradient(dl,arc); g=np.array([grav(t) for t in th])
        To=RF*N*(s+mu)/(1-mu*s)+drag-g; Tc=RF*N*(-s+mu)/(1+mu*s)+drag+g
        io=np.argmax(np.where(th<15,To,-9)); ic=np.argmax(np.where(th>115,Tc,-9))
        start=RF*N[-1]*(-s[-2]+mu)/(1+mu*s[-2])+drag+g[-1]
        stall_c=max(np.max(np.where((th>2)&(th<24),Tc,-99)),0); stall_o=max(np.max(np.where((th>98)&(th<128),To,-99)),0)
        out.append((To[io]/pocket[1],Tc[ic]/abs(lip[0]),start/rows[4],Tc[ic]/rows[4],Tc[ic]/abs(rows[0]),stall_c,stall_o,To[io],Tc[ic]))
        if verbose: print(f'  E {E} MPa, cam friction {mu}: open {out[-1][7]:.1f} N.mm = {out[-1][0]:.2f} N at the pocket | close {out[-1][8]:.1f} N.mm = {out[-1][1]:.2f} N lift on the lip | pink pull: tray starts to move at {out[-1][2]:.2f} N, lets go at {out[-1][3]:.2f} N | rotary push lets go at {out[-1][4]:.2f} N | final push needed: closing {out[-1][5]:.1f}, opening {out[-1][6]:.1f} N.mm')
    return out,lim
foam_y=-UP+FL+2*SP_H/3
mid=((foam_y+XS+10)/2,(ZT+ZB)/2)
run('Standard cheek, 30 g contents evenly spread',30,mid)
run('empty tray',0,mid)
run('60 g contents',60,mid)
run('30 g, all in the back two rows',30,(mid[0],rows[0]+10))
run('30 g; total side clearance 1.4 mm instead of 1.0 (each follower 0.2 short)',30,mid,dshift=-0.2)
run('30 g; total side clearance 0.6 mm (each follower 0.2 deeper)',30,mid,dshift=+0.2)
run('30 g; springs relaxed 25% (creep)',30,mid,kscale=0.75)
run('30 g; no bearing drag',30,mid,drag=0)
run('30 g; bearing drag 5 N.mm',30,mid,drag=5)
for n,h in build.CHEEKS[1:]: run(f'{n} right cheek, 30 g',30,mid,dshift=(h-HF)/2)
print('\none-factor range over cases above with the Standard cheek (min .. max):')
allc=[run('',l,c,ds,ks,dg,False) for l,c,ds,ks,dg in [(30,mid,0,1,2),(0,mid,0,1,2),(60,mid,0,1,2),(30,(mid[0],rows[0]+10),0,1,2),(30,mid,-.2,1,2),(30,mid,.2,1,2),(30,mid,0,.75,2),(30,mid,0,1,0),(30,mid,0,1,5)]]
A=np.array([o for oo,_ in allc for o in oo]); L=np.array([l for _,l in allc])
for i,n in enumerate(['pull to open, N','lift to close, N','pink pull, tray starts to move, N','pink pull, tray lets go, N','rotary push, tray lets go, N','final push closing, N.mm','final push opening, N.mm']): print(f'  {n}: {A[:,i].min():.2f} .. {A[:,i].max():.2f}')
print(f'  smallest front-lift limit {L[:,3].min():.2f} N -> one-factor ratio limit/lift = {(L[:,3].min()/A[:,1].max()):.2f}')
print('nominal beam strain %%: closed rest %.3f, open rest %.3f, crest %.3f'%(150*TT*dl[0]/LT**2,150*TT*dl[-1]/LT**2,150*TT*dl.max()/LT**2))

# Combined screen. Prescribed eccentricity is a sensitivity input, not a
# prediction of lateral equilibrium. Evaluate each spring separately near exit.
# Do not infer friction from regions where the reference profile clips at zero.
from itertools import product
t=np.deg2rad(th)
cs0=np.cos(t); sn0=np.sin(t)
sL=np.gradient(dl,arc); sR=np.gradient(dr,arc)
# Horizontal force on front wall of recess, vertical force on moving lip.
oparm=(ZT-7)*cs0+(-UP+5)*sn0
clarm=(zhi-1)*sn0-(XS-.8)*cs0
def screen(load,lc,E,mu,relax,drag,errL,errR,axial,step):
    g=-.00981*((mt*ty+load*lc[0])*cs0-(mt*tz+load*lc[1])*sn0)
    k=E*TW*TT**3/(4*LT**3)
    def cam(sense):
        total=0.
        for disp,slope,off in [(dl,sL,errL-axial),(dr,sR,errR+axial+step)]:
            s=slope*sense
            total+=RF*k*relax*np.maximum(disp+off,0)*(s+mu)/(1-mu*s)
        return total
    to=cam(1)+drag-g
    tc=cam(-1)+drag+g
    a=th<=7; b=th>=122
    op=(to[a]/oparm[a]).max(); close=(tc[b]/clarm[b]).max()
    return np.array([op,close,tc[-1]/rows[4],tc[-1]/(rows[4]+8.5),tc[b].max()/rows[4],tc[-1]/abs(rows[0]),tc[b].max()/abs(rows[0])])
print('Combined cases at hanging pin position. Columns N: open, close, pink start, outer pink start, pink release, rotary start, rotary release')
for name,h in build.CHEEKS:
    step=h-HF
    base=screen(30,mid,3000,.30,1,2,0,0,0,step)
    print(name,'nominal centered',base.round(3))
    grid=[];ratios=[];resist=[]
    for (load,lc),E,mu,relax,drag,le,re,ax in product([(0,mid),(30,mid),(60,mid),(30,(mid[0],rows[0]+10)),(60,(XS+10,rows[4]-10)),(30,(foam_y,mid[1]))],[2400,3500],[.2,.35],[.75,1],[0,5],[-.2,.2],[-.2,.2],[-.42,0,.42]):
        vals=screen(load,lc,E,mu,relax,drag,le,re,ax,step)
        grid.append(vals)
        weight=(mt+md+mp+load)*.00981
        yopen=((mt*ty+load*lc[0])*cs0[-1]-(mt*tz+load*lc[1])*sn0[-1]+md*dy+mp*py)/(mt+md+mp+load)
        ratios.append(weight*(rear-yopen)/(rear-lip[0])/vals[1])
        resist.append(vals[0]-.15*weight)
    print('cases',len(grid),'min',np.min(grid,axis=0).round(3),'max',np.max(grid,axis=0).round(3))
    print('lowest ideal lift margin',round(min(ratios),3),'max rearward reaction required to avoid forward slide at mu=.15, N',round(max(resist),3))

print('Bayonet pull-out sensitivity. Standard, centered tray, 30 g contents. Same columns.')
for slack in [0,.15,.25,.40]:
    print(slack,screen(30,mid,3000,.30,1,2,0,-slack,0,0).round(3))
print('Single spring upper estimate with 1.99 mm deflection at 3.5 GPa',3500*TW*TT**3*1.99/(4*LT**3),'N')
