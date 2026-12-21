import re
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
