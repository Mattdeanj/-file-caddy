"""Read absolute-E proxy paths separately. XYZE only, no arcs or firmware retractions."""
from pathlib import Path
from collections import defaultdict
import numpy as np
import math,re
def part(n,tip=None):
 a=b=h=e=0.; tag='';w=x=y=z=0.
 pts=defaultdict(list);lever=np.zeros(3);cnt=0
 for line in Path('../v7/tmp/'+n+'-s0.gcode').open():
  if line.startswith(';TYPE:'):tag=line[6:].strip()
  if line.startswith('G92 E'):e=float(line.split()[1][1:])
  if not line.startswith('G1 '): continue
  v={p[0]:float(p[1:]) for p in line.split(';')[0].split()[1:] if p[0] in 'XYZE'}
  X,Y,Z,E=[v.get(k,t) for k,t in zip('XYZE',(a,b,h,e))]
  if E>e and (a!=X or Y!=b) and tag!='Skirt/Brim':
   dm=(E-e)*math.pi*.875**2*.00124
   A=(a+X)*.5-128;B=(b+Y)*.5-128;C=Z-.1
   w+=dm;x+=dm*A;y+=dm*B;z+=dm*C
   if n=='02-Click' and A<-63:lever+=dm*np.array([1,C-19,16.5-B])
   if tip and math.hypot(A-tip[0],B-tip[1])<1.7 and Z>=4.6:pts[Z].append((X-128-tip[0],Y-128-tip[1]))
  a,b,h,e=X,Y,Z,E
 print(n,round(w,4),'centroid from bed',np.round([x/w,y/w,z/w],4))
 if tip:
  for Z,points in sorted(pts.items()):
   print('tip layer',Z,'segments',len(points),'max path diameter',round(2*max(math.hypot(*p) for p in points),3))
 if n=='02-Click':print('lever mass g, first moments g mm',lever,'gravity torque at 0 and 130',-.00981*lever[1],-.00981*(lever[1]*math.cos(math.radians(130))-lever[2]*math.sin(math.radians(130))))
 return w,x/w,y/w,z/w
if __name__=='__main__':
 m,_,a,b=part('10-Tray')
 d,_,u,_=part('11-Dock',(11.782+10.40266,-5.494-19.94316))
 p,_,v,_=part('12-Cheek-Standard',(-11.782-9.60046,-5.494-28.40907))
 part('12-Cheek-Light',(-11.782-9.60046,-5.494-28.40907))
 part('02-Click')
 np.savetxt('mass.txt',[[m,b-19,9.4-a],[d,u+19.94316,0],[p,v+28.40907,0]],header='mass_g y_mm tray_z_mm (housing Z unused)')
