"""Checks on the distributed meshes. No elastic simulation."""
from build import *
from math import radians,sin,cos
def read(name,m):
    t=tm.load(out/(name+'.3mf'),force='mesh')
    assert t.is_volume and t.body_count==1
    x=Manifold(Mesh(np.array(t.vertices,dtype=np.float32),np.array(t.faces,dtype=np.uint32)))
    assert abs(x.volume()-m.volume())<0.15
    return x
r0=build_rotor()
d0,p0=build_dock()
def restored(n,m,a):
    lo=np.array(m.rotate(a).bounding_box())
    return read(n,m).translate([(lo[0]+lo[3])/2,(lo[1]+lo[4])/2,lo[2]]).rotate([-i for i in a])
r=restored('10-Tray',r0,[90,0,0])
d=restored('11-Dock',d0,[0,-90,0])
p=restored('12-Cheek-Medium',p0,[0,90,0])
# Remove only the follower from rigid check. The flexible arm must deflect.
cut=bx(69,73,-2,4,-21,-15)
rigid=d+(p-cut)
print('Static dock/plate overlap mm3', (d^p).volume())
assert (d^p).volume()<.001
print('Pivot height',PH,'mm. Housing',WD,D.bounds[2]+40,D.bounds[3]+PH)
print('Rotor volume cc',r.volume()/1000)
env=prism(teeth2d(),-63.5,63.5)
stats=[]
for t in np.linspace(0,130,261):
    q=r.rotate([float(t),0,0])
    e=env.rotate([float(t),0,0])
    stats.append([(q^rigid).volume(),q.min_gap(rigid,2),e.min_gap(rigid,6),min(q.bounding_box()[2],e.bounding_box()[2])+PH,D.bounds[2]-min(q.bounding_box()[1],e.bounding_box()[1])])
a=np.array(stats)
for i,title in enumerate(['Rigid overlap mm3','Rotor gap','Expanded handle envelope gap','Counter gap','Depth with handle bounds']):
    j=(np.argmax if i in (0,4) else np.argmin)(a[:,i])
    print(title,round(a[j,i],4),'at',j/2,'deg')
print('Stop gaps',a[0,1],a[-1,1])
assert max(a[:,0])<.001 and min(a[:,2])>1.4 and min(a[:,3])>4
for t in [0,65,130]:
 print('Centered plate rigid overlap incl. unloaded bump, expected during travel',t,(r.rotate([t,0,0])^p).volume())
for i,off in [(0,-4),(4,6)]:
 z=ROWS[i]-AP+off
 h=cyly(2 if i else 1.25,XS+7,XS+20,33,z)
 print('20 mm handle, row',ISO[i],'offset',off,'closed clearance',h.min_gap(rigid,10))
for h,n in [(1.6,'Light'),(1.8,'Medium'),(2.,'Firm')]:
 plate=restored('12-Cheek-'+n,build_dock(h)[1],[0,90,0])
 assert ((plate-cut)^r).volume()<.001
 for t in [0,130]:
    # Rotor biased against opposite side. No elastic deformation at rest intended.
    vol=(r.translate([-.5,0,0]).rotate([t,0,0])^(plate+d)).volume()
    print(n,t,'biased endpoint overlap',vol)
    assert vol<.001
