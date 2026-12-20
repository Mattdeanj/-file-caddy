from geometry import *
T,D,P=parts()
for dy,dz,deg in [(0,0,0),(0,0,130),(-.29,0,.251),(0,.29,-.162),(0,-.29,.257)]:
 a=T.rotate([deg,0,0]).translate([0,dy,dz])
 print('y z angle',dy,dz,deg,'rigid overlap',(a^fixed(D,P,73)).volume())
 for s,m in [(-1,D),(1,P)]:
  tip=m^box([s*73-3,-9,-15],[s*73+3,-2,-8])
  lo=-.3;hi=2.
  for i in range(20):
   c=(lo+hi)/2
   if (a^tip.translate([s*c,0,0])).volume()>1e-10:lo=c
   else:hi=c
  print(s,'nominal / wide',round(c,4),round(c-.2,4))
h,l,p=crop()
for t in [-2,0,130,133]:
 a=h.rotate([t,0,0])
 print('coupon',t,'rigid',(a^fixed(l,p,9.5)).volume(),'with tips',(a^(l+p)).volume())
for n in ['10-Tray','02-Click']:
 data=[];tag='';z=0
 import re
 for line in open('../v7/tmp/'+n+'-s1.gcode'):
  if line.startswith(';TYPE:'):tag=line
  if line.startswith(';Z:'):z=float(line[3:])
  if 'upport' in tag and line.startswith('G1 X') and ' E' in line:
   x,y=[float(j[1:])-128 for j in line.split()[1:3]]
   data.append([x,y,z])
 a=np.array(data)
 print(n,'support bounds',a.min(0),a.max(0),'min |X|',abs(a[:,0]).min())
