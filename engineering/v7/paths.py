import glob,re,sys
from collections import defaultdict
import math
def paths(f):
    k='';x=y=z=e=0
    for l in open(f):
        if l.startswith(';TYPE:'):k=l[6:].strip()
        elif l.startswith('G92 E'):e=float(l[5:])
        elif l.startswith('G1 '):
            c={a:float(b) for a,b in re.findall(r'([XYZE])([-0-9.]+)',l)}
            X,Y,Z,E=c.get('X',x),c.get('Y',y),c.get('Z',z),c.get('E',e)
            if E>e and (x!=X or y!=Y): yield x,y,X,Y,Z,E-e,k
            x,y,z,e=X,Y,Z,E
if __name__=='__main__':
 for f in sys.argv[1:]:
    b=defaultdict(list)
    for x,y,X,Y,z,e,k in paths(f):
        if 'ridge' in k or 'verhang' in k:b[k].append((round(math.hypot(X-x,Y-y),2),z,x,y,X,Y))
    print(f,[(k,max(w),sorted(set(a[1] for a in w))[:20]) for k,w in b.items()])
