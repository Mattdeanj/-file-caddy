"""Check the changed pockets, loaded proxy, and screw material on released exports."""
from solids import *
import shapely
from shapely.geometry import LineString
print('Raw triangle width / normal height / sloping side',SP_W,SP_H,np.hypot(SP_H,SP_W/2))
assert abs(SP_H-np.sqrt(53**2-24**2))<1e-9
# Sections in actual print frame. Check lateral clear width away from scoops.
t=loadt('10-Tray')
center=(ZT+FT+TOP_ADD+ZB-FB-BOTTOM_ADD)/2
def width(pt,axis,z):
    arr=tm.intersections.mesh_plane(t,[0,0,1],[0,0,z])
    other=1-axis
    seg=arr[(arr[:,0,other]-pt[other])*(arr[:,1,other]-pt[other])<0]
    a,b=seg[:,0,:],seg[:,1,:]
    vals=a[:,axis]+(b[:,axis]-a[:,axis])*(pt[other]-a[:,other])/(b[:,other]-a[:,other])
    return min(vals[vals>pt[axis]])-max(vals[vals<pt[axis]])
sponges={(ci,k):m for ci,k,m in build_sponges()}
for (ci,k),foam in sponges.items():
    pt=[sum(POCK_X[ci])/2+.013,center-ROWS[k]+AP+.013]
    dims=[width(pt,0,22.13),width(pt,1,22.13),width(pt,1,RIM-.31)]
    # Raycast from above the opening onto the actual floor in the supplied print pose.
    hits,_,_=t.ray.intersects_location([[*pt,65.]],[[0.,0.,-1.]])
    depth=t.bounds[1,2]-max(hits[:,2])
    print('rim to floor',round(depth,6))
    assert abs(depth-np.sqrt(53**2-24**2))<1e-4
    hit=(foam^r).volume()
    print(ci,k,np.round(dims,3),'proxy foam/plastic overlap mm3',round(hit,6))
    assert np.allclose(dims,[47.5,19.5,16.5],atol=.001) and hit<1e-5
def bounds(m):return np.array(m.bounding_box()).reshape(2,3)
used=[];projection=[];outside=[];side=[]
for file in build_files():
    ci,k=file['ci'],file['k']
    z=ROWS[k]-AP
    foam=sponges[ci,k]
    # Test shaft portion stopping 0.1 below exposed face. Endpoints may not emerge from a sloping side.
    subsurface=file['shaft']^bx(-90,90,-UP,XS-.15,-90,90)
    outside.append((subsurface-foam).volume())
    for name in ['shaft','handle','ring','stop']:
        m=file[name]
        if m is None:continue
        used.append((m^r).volume())
        projection.append(bounds(m)[1,1]-XS)
        side.append(np.abs(bounds(m)[:,2]-z).max())
print('60-file illustration, max exposed / row offset',max(projection),max(side))
print('worst shaft outside foam below surface and file/plastic interference mm3',max(outside),max(used))
assert max(outside)<1e-5 and max(used)<1e-5 and max(projection)<23 and max(side)<8.5
for i,(y,z) in enumerate(SCREWS):
    # 1.3 mm radius already drilled. Test continuous pilot annulus to thread depth in exported dock.
    tube=cylx(2.75,half-7.,half-.05,y,z)-cylx(1.31,half-7.01,half,y,z)
    missing=(tube-d).volume()
    shaft=cylx(1.5,half,WD/2+.01,y,z)
    seated=(shaft^p).volume()
    print('screw',i,'y,z',y,z,'missing stock to 2.75 radius mm3',missing,'plate hit',seated,'5.5 head to table mm',PH+z-2.75)
    assert missing<1e-4 and seated<1e-5 and PH+z-2.75>1
print('PASS')
