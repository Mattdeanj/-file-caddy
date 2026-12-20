"""Cross-check serialized geometry against CAD, fixture vs cabinet and bearing tolerance."""
import build as b
from cam import *
T,D,P=parts()
h,l,r=crop()
for n,actual,expected in zip(['tray','dock','cheek','hub','left','right'],[T,D,P,h,l,r],[b.build_rotor(),*b.build_dock(),*b.mini()]):
 diff=(actual-expected).volume()+(expected-actual).volume()
 print(n,'symmetric difference mm3',round(diff,5))
 assert diff<.5
for H,L,R,x in [(T,D,P,73),(h,l,r,9.5)]:
 stat=fixed(L,R,x)
 print('half spacing',x)
 assert (L^R).volume()<1e-6
 def stop(dy,dz,origin,s):
  lo,hi=-2.,2.
  for _ in range(14):
   t=(lo+hi)/2
   if (H.rotate([origin+s*t,0,0]).translate([0,dy,dz])^stat).volume()>1e-6:hi=t
   else:lo=t
  return origin+s*lo
 ang=np.array([stop(0,0,0,-1),stop(0,0,130,1)])
 print('stops',ang)
 assert abs(ang[0]+.163)<.02 and abs(ang[1]-130.116)<.02
 for a in [0.,2.,60.,128.,130.]:
  q=H.rotate([a,0,0])
  vals=[]
  for s,m in [(-1,L),(1,R)]:
   tip=m^box([s*x-3,-9,-15],[s*x+3,-2,-8])
   lo,hi=-.6,2.
   for _ in range(18):
    mid=(lo+hi)/2
    if (q^tip.translate([s*mid,0,0])).volume()>1e-10:lo=mid
    else:hi=mid
   vals.append(mid)
  target=demand(surface(T),np.array([a]))[0]
  print('angle',a,'solid deflections',np.round(vals,4),'surface',round(target,4))
  assert np.max(abs(np.array(vals)-target))<.006
 if H is T:
  interp=surface(T)
  limits=[]
  for phi in range(0,360,15):
   dy,dz=.29*np.exp(1j*np.deg2rad(phi)).real,.29*np.exp(1j*np.deg2rad(phi)).imag
   angle=np.array([stop(dy,dz,0,-1),stop(dy,dz,130,1)])
   deflections=demand(interp,angle,dz,dy)-.2
   print('axis angle',phi,'stops',angle.round(4),'wide per side',deflections.round(4))
   limits.append(deflections)
  print('worst sampled wide 0.29 radial offsets',np.min(limits,axis=0))
  assert np.min(limits)>.10
print('PASS')
