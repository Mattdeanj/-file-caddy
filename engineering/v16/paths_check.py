"""Inspect first layer coverage and small follower loops on the unsupported proxy."""
import shapely as sh
from math import pi,hypot
from extrusion import paths
from model import *
for n,tip in [('10-Tray',0),('11-Dock',5.8),('12-Cheek-Standard',5.8),('12-Cheek-Rescue',5.8),('12-Cheek-Light',5.4),('12-Cheek-Firm',6.)]:
    seg=[]; wid=[]; loop=[]; bridge=0
    for x,y,X,Y,z,e,k in paths('tmp/'+n+'-s0.gcode'):
        if z>max(1.,tip)+.01: break
        if z==.2:
            seg.append([(x,y),(X,Y)])
            wid.append(e*pi*.875**2/.2/hypot(x-X,y-Y)+.2*(1-pi/4))
        if k=='Bridge infill' and z==1:bridge=max(bridge,hypot(X-x,Y-y))
        if tip and abs(z-tip)<.001 and abs(y-(128+FOLLOW[0]-sum((D if n.startswith('11') else cheek).bounds[::2])/2))<2 and abs(x-128)<20 and abs(x-X)<3:
            loop.append([x,y])
    g=sh.unary_union(sh.buffer(sh.linestrings(seg),np.array(wid)/2,quad_segs=3))
    areas=[a.area for a in sh.get_parts(g) if a.area>.1]
    print(n,'layer 1 regions >0.1 mm2',len(areas),'area',round(sum(areas),2))
    if tip:
        assert len(loop)>3
        print('tip bed Z',tip,'segments',len(loop),'XY span of centerline',np.ptp(loop,axis=0).round(3))
    else:print('longest layer 5 bridge move mm',round(bridge,2))
