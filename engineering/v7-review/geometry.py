"""Read v7 exports directly. Positive Y rearward, positive Z up, pivot origin. mm."""
from pathlib import Path
import hashlib, numpy as np, trimesh as tm
from manifold3d import Manifold,Mesh
P=Path('../v7/print')
def mesh(name):
 return tm.load(P/(name+'.3mf'),force='mesh')
def solid(t):
 return Manifold(Mesh(t.vertices.astype('f'),t.faces.astype('uint32')))
def box(a,b):
 return Manifold.cube(np.subtract(b,a)).translate(a)
def pose(m,i):
 # inverse bed placement. Cheek y offset from actual extrema.
 return [lambda:m.rotate([-90,0,0]).translate([0,-19,9.4]),lambda:m.rotate([0,90,0]).translate([-76,19.943162,10.402657]),lambda:m.rotate([0,-90,0]).translate([76,28.409066,9.600461])][i]()
def parts():
 return [pose(solid(mesh(n)),i) for i,n in enumerate(['10-Tray','11-Dock','12-Cheek-Standard'])]
def crop():
 h,l,r,g=sorted(mesh('02-Click').split(),key=lambda x:x.center_mass[0])
 return [solid(h).translate([76,0,0]).rotate([-90,0,0]).translate([0,-19,16.5]),solid(l).translate([34.5,0,0]).rotate([0,90,0]).translate([-12.5,11.752981,-12.5]),solid(r).translate([-22.5,0,0]).rotate([0,-90,0]).translate([12.5,11.752981,-12.5])]
def fixed(d,p,x):
 return (d-box([-x-1,-9,-15],[-x+3,-2,-8]))+(p-box([x-3,-9,-15],[x+1,-2,-8]))
if __name__=='__main__':
 for line in Path('../v7/results/SHA256SUMS').read_text().splitlines():
  if not line:continue
  digest,n=line.split()
  assert hashlib.sha256((P/n).read_bytes()).hexdigest()==digest
  t=mesh(n[:-4]); print(n,t.is_volume,t.body_count,t.extents.round(3),t.volume.round(3))
 for mini,(h,l,r) in enumerate([parts(),crop()]):
  print('mini',mini,'fixed overlap',(l^r).volume())
  stat=fixed(l,r,9.5 if mini else 73)
  e=sum([box([-63.5,31.4,z-8.5],[63.5,54.4,z+8.5]) for z in np.arange(5)*21.5-35.85],Manifold())
  for dx in [0,-.5,.5]:
   data=[]
   for t in np.arange(0,130.01,.5):
    a=h.rotate([float(t),0,0]).translate([dx,0,0])
    b=e.rotate([float(t),0,0]).translate([dx,0,0])
    data.append([(a^stat).volume(),0 if mini else b.min_gap(stat,4),min(a.bounding_box()[2],b.bounding_box()[2])+57.77215,min(a.bounding_box()[1],b.bounding_box()[1])])
   if mini:print(dx,"coupon rigid overlap",np.max(data,0)[0]); continue
   print(dx,'overlap,handle gap,counter gap,depth',np.max(data,0)[0],np.min(data,0)[1:3],74.8863-np.min(data,0)[3])
  for t in [-.5,130.4,-3,133]:
   print(t,'overlap',(h.rotate([t,0,0])^stat).volume())
  if not mini:
   for z in [-.29,0,.29]:
    for sign,start in [(-1,0),(1,130)]:
     lo=-1.;hi=1.
     for _ in range(16):
      ang=(hi+lo)/2
      if (h.rotate([start+sign*ang,0,0]).translate([0,0,z])^stat).volume()>1e-6:hi=ang
      else:lo=ang
     print('stop',z,start+sign*ang)
