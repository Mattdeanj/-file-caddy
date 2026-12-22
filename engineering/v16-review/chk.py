import numpy as np, trimesh as tm
from model import *
from shapely.geometry import Point
from shapely import affinity
half=WR/2+SIDE_GAP; O=(0,AXLE_UP)
# 1 plate contents
pl=tm.load('plates/All-Three-Cheeks.3mf',force='mesh').split()
ref={n:tm.load(f'print/12-Cheek-{n}.3mf',force='mesh') for n in ['Standard','Light','Firm','Rescue']}
for b in pl:
    best=min(ref,key=lambda n:abs(ref[n].volume-b.volume)); print('plate body vol',round(b.volume,2),'->',best,round(ref[best].volume,2),'faces',len(b.faces),len(ref[best].faces))
# 2 bayonet
P=plate_shape(); rot=lambda g,a:affinity.rotate(g,a,origin=O)
print('STUDS',STUDS,'BACKUP',BACKUP)
print('angle: per stud (neck radial clearance, head overlap area)')
for a in [0,.2,.41,1,2,3,4,5,6,8,10,12,14,16,18]:
    q=rot(P,a); print(a,[(round(Point(*s).distance(q)-NECK,3),round(Point(*s).buffer(HEAD,resolution=48).intersection(q).area,1)) for s in STUDS])
for a in np.arange(0,-3,-.01):
    if min(Point(*s).distance(rot(P,a))-NECK for s in STUDS)<0: print('over-rotation stop',round(a,2)); break
for a in np.arange(0,2,.01):
    if rot(P,a).intersects(PIN): print('latch contact at reverse',round(a,2)); break
for a in np.arange(0,20,.05):
    if max(Point(*s).buffer(HEAD).intersection(rot(P,a)).area for s in STUDS)<1e-6: print('all heads clear from',round(a,2),'deg'); break
# residual coefficient
u=[np.array([s[0],s[1]-AXLE_UP])/np.hypot(s[0],s[1]-AXLE_UP) for s in STUDS]
ab=np.linalg.solve(np.c_[u[0],u[2]],u[1]); print('u2 = a u1 + b u3',ab.round(3))
c=[.35,.45,.45]
for loss in (0,.1,.175,.25): 
    cc=[x-loss for x in c]; print('clearance loss/side',loss,'allowed residual',round(cc[1]+abs(ab[0])*cc[0]+abs(ab[1])*cc[2],3))
# 3 rescue plate
R=plate_shape(True)
print('rescue: min gap to heads',[round(Point(*s).distance(R)-HEAD,3) for s in STUDS],'to keeper',round(R.distance(PIN),3))
for b in BACKUP:
    c=Point(*b); print('screw',b,'head r2.75 bearing fraction',round(c.buffer(2.75).intersection(R).area/c.buffer(2.75).area,3),'cheek ligament beyond 3.5 hole',round(R.exterior.distance(c)-1.75,2),'head bottom above counter',round(b[1]-2.75+PH,2))
d,pR=build_dock(HF,True); d2,pS=build_dock()
print('dock same for both builds',round((d-d2).volume()+(d2-d).volume(),5),'dock^rescue',round((d^pR).volume(),6),'dock^standard',round((d^pS).volume(),6))
for y,z in BACKUP:
    for r in (2.0,2.5,2.85,3.2):
        sleeve=cylx(r,half-7,half-.02,y,z)-cylx(PILOT,half-8,half+1,y,z)
        print('pilot',(y,z),'r',r,'solid fraction over 7 mm',round((sleeve^d).volume()/sleeve.volume(),4))
for s in STUDS:
    col=cylx(NECK+.75,half-1.5,half-.02,*s); print('stud',s,'material under root (r3.1, 1.5 deep) fraction',round((col^d).volume()/col.volume(),3))
print('rescue cheek vol',round(pR.volume()/1000,2),'standard',round(pS.volume()/1000,2))
# line of screws vs pivot and face contact
p1,p2=map(np.array,BACKUP); dirv=(p2-p1)/np.linalg.norm(p2-p1); print('screw spacing',round(np.linalg.norm(p2-p1),1),'pivot offset from screw line',round(np.cross(dirv,np.array(O)-p1),1),'follower offset',round(float(np.cross(dirv,np.array(FOLLOW[:2])-p1)),1),FOLLOW)
