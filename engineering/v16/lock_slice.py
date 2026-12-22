"""Probe sliced post diameters, openings and latch on real G-code."""
from extrusion import paths
import trimesh as tm
from model import *
from collections import defaultdict
def read(n,lo,hi):
    src='tmp/'+n+'-s0.gcode'
    w=float(next(l for l in open(src) if l.startswith('; external perimeters extrusion width')).split('=')[1].split('mm')[0])
    sec=defaultdict(list)
    for x,y,X,Y,z,de,k in paths(src):
        if z>hi:break
        if z>=lo:sec[z].append((x,y,X,Y))
    return w,sec
def crosses(s,x0,y0,axis):
    a=np.array(s)
    if axis==0:a=a[:,[1,0,3,2]];x0,y0=y0,x0
    a=a[(a[:,0]>x0)!=(a[:,2]>x0)]
    return np.sort((a[:,1]-y0)+(x0-a[:,0])*(a[:,3]-a[:,1])/(a[:,2]-a[:,0]))
dw,ds=read('11-Dock',139.8,146)
pw,ps=read('12-Cheek-Standard',.2,3)
d=build_dock()[0].bounding_box()
p=plate_shape().bounds
def dockpt(y,z):return 128+(d[2]+d[5])/2-z,128+y-(d[1]+d[4])/2
def cheekpt(y,z):return 128+z-(p[1]+p[3])/2,128+y-(p[0]+p[2])/2
for y,z in STUDS:
    print('stud',y,z)
    for h in [141.,142.8,143.2,144.4,145.4]:
        pts=crosses(ds[h],*dockpt(y,z),0)
        pts=pts[abs(pts)<5]
        dia=np.ptp(pts)+dw
        print('height',h,'estimated outside diameter',round(dia,3))
        if h==141.:assert 4.45<dia<4.95
        if h==145.4:assert 7.4<dia<7.95
    for h in [.2,1.4,3]:
        centers=[]
        for axis in [0,1]:
            pts=crosses(ps[h],*cheekpt(y,z),axis)
            centers.extend(abs(pts)-pw/2)
        print('cheek layer Z',h,'min cardinal radius',round(min(centers),3))
        assert min(centers)>2.4
for h in [.2,1.4,3.]:
    pts=crosses(ps[h],*cheekpt(25,-52.6),0)
    # Ignore internal perimeter lines by finding the outermost path on each side of beam.
    q=pts[abs(pts)<1.55]
    print('latch section Z',h,'width',round(np.ptp(q)+pw,3))
    assert 2<np.ptp(q)+pw<2.4
print('PASS')
# Independent measurements of backup pilot bores at the mating face
# and the two through holes of the straight-entry cheek.
rw,rs=read('12-Cheek-Rescue',.2,3)
q=plate_shape(True).bounds
for y,z in BACKUP:
    rp=128+z-(q[1]+q[3])/2,128+y-(q[0]+q[2])/2
    for name,src,h,center,w,target in [('pilot',ds,139.8,dockpt(y,z),dw,2.6),('rescue',rs,1.4,rp,rw,3.5)]:
        diam=[]
        for axis in [0,1]:
            pts=crosses(src[h],*center,axis)
            diam.append(min(pts[pts>0])-max(pts[pts<0])-w)
        print(name,y,z,'diameters',np.round(diam,3))
        assert max(abs(np.array(diam)-target))<.2
