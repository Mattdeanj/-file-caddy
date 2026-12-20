"""Signed geometric contact via sampled actual tray triangles. Negative means gap.
Each end face samples the 1 mm flat and cone beyond, with axis parallel to X."""
from geometry import *
from matplotlib.tri import Triangulation,LinearTriInterpolator
def surface(m,side=1):
 a=m.to_mesh(); v=a.vert_properties[:,:3].astype(float); f=a.tri_verts
 x=v[:,0]*side; u=v[:,1:]; r=np.linalg.norm(u,axis=1)
 mask=((r[f]<14.201)&(r[f]>11.799)&(x[f]>69)).all(axis=1)
 f=f[mask]
 a,b,c=u[f].transpose(1,0,2)
 mask=abs((b-a)[:,0]*(c-a)[:,1]-(b-a)[:,1]*(c-a)[:,0])>1e-10
 k,j=np.unique(f[mask],return_inverse=True)
 g=Triangulation(*u[k].T,triangles=j.reshape(-1,3))
 return LinearTriInterpolator(g,x[k]-72.5)
def demand(interp,t,z=0,dy=0):
 # fixed tip polygon on the cheek. 64-point flat, sampled conical flank to check clearance.
 a=np.arange(64)*np.pi/32
 tip=np.exp(1j*a)
 radii=np.array([0,.25,.5,.55,.7,1,1.25,1.5])
 pts=13*np.exp(1j*np.deg2rad(245))-dy-z*1j+tip*radii[:,None]
 H=1.9-np.maximum(radii-.5,0)*(3.22/(3.2*np.tan(np.pi/6)))
 rot=pts[None,:,:]*np.exp(-1j*np.deg2rad(t))[:,None,None]
 h=interp(rot.real,rot.imag).filled(-999)+H[None,:,None]
 assert (h[:,2,:]>-10).all()
 return h.max((1,2))
if __name__=='__main__':
 R,L,P=parts()
 for p in (L,P,pose(solid(mesh('12-Cheek-Light')),2)):
  v=p.to_mesh().vert_properties[:,:3]
  u=v[np.linalg.norm(v[:,1:]-13*np.array([np.cos(np.deg2rad(245)),np.sin(np.deg2rad(245))]),axis=1)<.52]
  print('tip abs X',np.unique(abs(u[:,0])))
 t=np.arange(-.5,130.501,.05)
 for s in [-1,1]:
  g=surface(R,s);d=demand(g,t)
  print('side',s,'angles, min',t[(d<=0)].min(),t[d<=0].max(),d.min(),'crests',d[t<45].max(),d[t>90].max())
  print('Delta at 0/130',demand(g,np.array([0,130])))
  if s==1:np.savetxt('cam.csv',np.c_[t,d],fmt='%.6f',header='degrees,signed_mm',delimiter=',')
  for z in [-.29,0,.29]:
   print('z',z,demand(g,np.array([0,130]),z))
 def stop(dy,dz,start,sign):
  lo=-2.;hi=2.
  for _ in range(14):
   mid=(lo+hi)/2
   if (R.rotate([start+sign*mid,0,0]).translate([0,dy,dz])^rigid).volume()>1e-6:hi=mid
   else:lo=mid
  return start+sign*mid
 rigid=fixed(L,P,73)
 for dy,dz in [(0,0),(0,-.29),(0,.29),(-.29,0),(.29,0)]:
  th=np.array([stop(dy,dz,0,-1),stop(dy,dz,130,1)])
  print('bearing shift, contact angle, signed preload Standard nominal & wide',dy,dz,th,demand(g,th,dz,dy),demand(g,th,dz,dy)-.2)
 for th in [-6,-5,-4,-3,-2,-1,0,130,131,132,133,134,135,136]:
  print('end',th,demand(g,np.array([th]))[0])
 h,l,p=crop()
 print('coupon lever beyond stops')
 for th in [-8,-6,-4,0,130,134,136,138]:
  q=h.rotate([th,0,0])
  print(th,(q^fixed(l,p,9.5)).volume(),(q^(l+p)).volume())
