import sys; sys.path.insert(0,'.')
import re, numpy as np
from model import *
def paths(f):
    k='';x=y=z=e=0
    for l in open(f):
        if l.startswith(';TYPE:'):k=l[6:].strip()
        elif l.startswith('G92 E'):e=float(l[5:])
        elif l.startswith('G1 '):
            c={a:float(b) for a,b in re.findall(r'([XYZE])([-0-9.]+)',l)}
            X,Y,Z,E=c.get('X',x),c.get('Y',y),c.get('Z',z),c.get('E',e)
            if E>e and (x!=X or y!=Y): yield x,y,X,Y,Z,E-e,k
            x,y,z,e=X,Y,Z,E
def part(n):
    m=0;c=np.zeros(3)
    for x,y,X,Y,z,de,kind in paths(f'/tmp/v8chk/sl/{n}-s0.gcode'):
        if kind=='Skirt/Brim':continue
        w=de*np.pi*.875**2*1.24/1000;m+=w;c+=w*np.array([(x+X)/2-128,(y+Y)/2-128,z-.1])
    return m,c/m
mt,ct=part('10-Tray');md,cd=part('11-Dock');mp,cp=part('12-Cheek-Standard')
zlo=ZB-FB-BOTTOM_ADD; zhi=ZT+FT+TOP_ADD
ty=ct[2]-UP; tz=(zlo+zhi)/2-ct[1]
print(f'tray {mt:.1f} g CG ({ty:.2f},{tz:.2f}); dock {md:.1f}; cheek {mp:.1f}')
front,_,rear,_=D.intersection(box(-300,-PH-1,300,-PH+.0001)).bounds
dy=cd[1]+(D.bounds[2]+D.bounds[0])/2; py=cp[1]+(cheek.union(boss).bounds[2]+cheek.bounds[0])/2
th,dl,dr=np.load('/tmp/v8chk/prof.npy'); arc=np.radians(th)*RF
lip=np.array(R2(Point(XS-0.8,zhi-1),TH).coords[0]); pocket=np.array([-UP+18,ZT-7])
rows=[ROWS[k]-AP for k in range(5)]   # axial arm of each row about the pivot (k=4 front/pink)
print('row arms (rotary..pink)',np.round(rows,2),' lip at',lip.round(1),'z above counter',round(lip[1]+PH,1))
for lab,load,lc in (('30 g contents mid-pocket',30,(-UP+FL+0.55*SP_H,(ZT+ZB)/2)),('empty tray',0,(0,0)),('60 g contents',60,(-UP+FL+0.55*SP_H,(ZT+ZB)/2)),('30 g all in back two rows',30,(-UP+FL+0.55*SP_H,rows[0]+10))):
    M=mt+load; cg=(mt*np.array([ty,tz])+load*np.array(lc))/M
    W=9.81e-3*(M+md+mp); Yd=(md*dy+mp*py)/(md+mp)
    grav=lambda t:-9.81e-3*M*R2(Point(*cg),t).x
    Y=lambda t:(M*R2(Point(*cg),t).x+(md+mp)*Yd)/(M+md+mp)
    print(f'--- {lab}: W {W:.2f} N, gravity closed {grav(0):+.1f}, open {grav(130):+.1f} N.mm, reverses at {np.degrees(np.arctan2(cg[0],cg[1])):.1f} deg | slide {0.25*W:.2f} N, tip {W*(Y(0)-front)/(pocket[1]+PH):.2f} N, lip lift limit {W*(rear-Y(130))/(rear-lip[0]):.2f} N')
    for E,mu in ((2400,.2),(3000,.3),(3500,.35)):
        k=E*TW*TT**3/(4*LT**3); N=k*(dl+dr)
        s=np.gradient(dl,arc)                         # rise per mm of arc, + when deflection grows with opening
        g=np.array([grav(t) for t in th]); drag=2.0
        Topen=13*N*(s+mu)/(1-mu*s)+drag-g            # torque the hand must supply moving toward open
        Tclose=13*N*(-s+mu)/(1+mu*s)+drag+g          # moving toward closed
        io=np.argmax(np.where(th<15,Topen,-9)); ic=np.argmax(np.where(th>115,Tclose,-9))
        arm_pocket=np.hypot(*pocket)
        start_pink=(13*N[-1]*(-s[-2]+mu)/(1+mu*s[-2])+drag+g[-1])
        stall_c=np.max(np.where((th>2)&(th<24),Tclose,-99)); stall_o=np.max(np.where((th>98)&(th<128),Topen,-99))
        print(f'  E {E} mu {mu}: open {Topen[io]:.1f} N.mm at {th[io]:.2f} deg = {Topen[io]/arm_pocket:.2f} N | close {Tclose[ic]:.1f} N.mm at {th[ic]:.2f} = {Tclose[ic]/abs(lip[0]):.2f} N lift | pink start {start_pink/rows[4]:.2f} N, pink release {Tclose[ic]/rows[4]:.2f} N | rotary push release {Tclose[ic]/abs(rows[0]):.2f} N | push needed to finish closing {max(stall_c,0):.1f} N.mm, to finish opening {max(stall_o,0):.1f} N.mm')
print('strain %: closed rest',150*TT*dl[0]/LT**2,'open rest',150*TT*dl[-1]/LT**2,'crest',150*TT*dl.max()/LT**2)
