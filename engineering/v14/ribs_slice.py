"""Infer openings from actual toolpath centerlines and nominal extrusion width."""
from extrusion import paths
from collections import defaultdict
import numpy as np
for f in ['10-Tray-s0','10-Tray.3mf-classic']:
    data=defaultdict(list)
    src='tmp/'+f+'.gcode'
    width=float(next(l for l in open(src) if l.startswith('; external perimeters extrusion width')).split('=')[1].split('mm')[0])
    for x,y,X,Y,z,de,k in paths(src):
        if not (3.59<z<4.21 or 37<z<40.2 or 45<z<48.2 or 54<z<56): continue
        if abs(X-x)<.001:continue
        for xc in [93.25,162.75]:
            if min(x,X)<=xc<max(x,X): data[z,xc].append(y+(Y-y)*(xc-x)/(X-x))
    def spans(z):
        out=[]
        for xc in [93.25,162.75]:
            for row in range(5):
                d=np.array(data[z,xc])-(175.25-21.5*row)
                out.append(min(d[d>0])-max(d[d<0])-width)
        return np.array(out)
    floor=max(z for z in (3.6,3.8,4.0,4.2) if max(spans(z))<1)
    assert min(spans(round(floor+.2,1)))>19
    print(f,'floor',floor,'depth',55.4-floor,'lip gap',spans(55.4).mean())
    for z in [38.4,46.4]:
        vals=np.min([spans(round(z+i*.2,1)) for i in range(-3,5)],axis=0)
        print('crest near',z,'10 gaps',np.round(vals,3))
        assert min(vals)>17.9 and max(vals)<18.4
