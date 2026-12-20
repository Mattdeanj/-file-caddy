import sys; sys.path.insert(0,'.')
import numpy as np
from model import *
half=WR/2+SIDE_GAP
r=build_rotor()
fbox=bx(half-2.3,half+0.0,-4,6,-23,-13)
th=np.concatenate([np.arange(0,12.01,0.25),np.arange(14,116,6.0),np.arange(118,130.01,0.25)])
def delta(f,q):
    if (f^q).volume()<1e-4: return 0.0
    lo,hi=0.0,2.3
    for _ in range(13):
        mid=(lo+hi)/2
        if (f.translate([mid,0,0])^q).volume()<1e-4: hi=mid
        else: lo=mid
    return hi
res={}
for h,n in [(1.6,'Light'),(1.8,'Medium'),(2.0,'Firm')]:
    f=build_dock(h)[1]^fbox
    for ax in (-0.5,-0.25,0.0):     # tray axial position (-0.5 = against left cheek)
        d=np.array([delta(f,r.translate([ax,0,0]).rotate([float(t),0,0])) for t in th])
        res[(n,ax)]=d
        # free play: first angle from each stop where delta>0.02
        c=th[np.argmax(d>0.02)]; o=th[::-1][np.argmax(d[::-1]>0.02)]
        plateau=np.median(d[(th>20)&(th<110)])
        print(n,'axial',ax,'| delta at closed stop',round(d[0],3),'at open stop',round(d[-1],3),'| free play closed',c,'deg, open',round(130-o,2),'deg | plateau delta',round(plateau,3),
              '| reaches plateau at',th[np.argmax(d>plateau-0.02)],'deg and leaves at',th[::-1][np.argmax(d[::-1]>plateau-0.02)])
np.save('/tmp/v6chk/th.npy',th); import pickle; pickle.dump(res,open('/tmp/v6chk/res.pkl','wb'))
d=res[('Medium',-0.5)]
print('Medium ax -0.5 profile near closed:',[(float(t),round(float(x),2)) for t,x in zip(th,d) if t<=8 and t%0.5==0])
print('near open:',[(float(t),round(float(x),2)) for t,x in zip(th,d) if t>=124 and t%0.5==0])
