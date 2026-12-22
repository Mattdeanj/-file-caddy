"""Commanded XY duration, ignoring acceleration, Z, retracts and pauses."""
import math,re,sys
from collections import defaultdict
s=defaultdict(float)
x=y=z=f=0
for line in open(sys.argv[1] if len(sys.argv)>1 else 'tmp/11-Dock-s0.gcode'):
    if line.startswith('G1 '):
        c={k:float(v) for k,v in re.findall(r'([XYZF])([-0-9.]+)',line.split(';')[0])}
        X,Y,z,f=c.get('X',x),c.get('Y',y),c.get('Z',z),c.get('F',f)
        if z>=139.8 and f>0:s[z]+=math.hypot(X-x,Y-y)*60/f
        x,y=X,Y
for k,v in sorted(s.items()):
    if v>.1:print('Z',k,'XY seconds',round(v,2))
