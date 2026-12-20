"""Estimate deposited mass and gravity loads from PrusaSlicer absolute-E paths."""
from paths import paths
from model import *
import re
from pathlib import Path
import hashlib
def analyze(f):
    name=f.stem
    g=Path('tmp',name+'.gcode')
    txt=g.read_text()
    assert 'M82' in txt and 'M83' not in txt and '; top_solid_layers = 6' in txt
    log=g.with_suffix('.log').read_text()
    assert 'Slicing result exported' in log
    grams=float(re.search(r'; filament used \[g\] = ([.\d]+)',txt)[1])
    time=re.search(r'printing time .*? = (.*)',txt)[1]
    mass=mx=my=mz=0
    bridges=[]
    for x,y,X,Y,z,de,kind in paths(g):
        if kind=='Skirt/Brim':continue
        m=de*np.pi*.875**2*1.24/1000
        mass+=m;mx+=m*((x+X)/2-128);my+=m*((y+Y)/2-128);mz+=m*(z-.1)
        if kind=='Overhang perimeter':bridges.append((np.hypot(X-x,Y-y),z))
    assert .94*grams<mass<=grams+.12,(name,grams,mass)
    print(name,'g incl brim',grams,'time',time,'part g',round(mass,2),'max overhang perimeter segment (mm,Z)',tuple(round(float(k),2) for k in max(bridges,default=(0,0))))
    if 'warning:' in log:print(log[log.index('print warning:'):log.index('89 =>')].strip())
    return mass,np.array([mx,my,mz])/mass
parts={p.stem:analyze(p) for p in sorted(Path('print').glob('*.3mf'))}
m,Ct=parts['10-Tray'];md,Cd=parts['11-Dock'];mp,Cp=parts['12-Cheek-Medium']
mt=m+30.
cg=(m*np.array([Ct[2]-24,13.4-Ct[1]])+15*np.array([30.8,22.3]))/mt
Yd=(md*(Cd[1]+(D.bounds[2]-40)/2)+mp*(Cp[1]+(cheek.bounds[2]-24)/2))/(md+mp)
weight=.00981*(mt+mp+md)
print('Tray loaded CG',cg,'dock y',Yd,'total weight',weight)
front,_,rear,_=D.intersection(box(-300,-PH-1,300,-PH+.0001)).bounds
for t in [0,60,90,130]:
    y=R2(Point(*cg),t).x
    g=-.00981*mt*y
    Y=(mt*y+(md+mp)*Yd)/(mt+mp+md)
    print(t,'gravity opening torque Nmm',round(g,2),'CG y',round(Y,2))
    if t==0:print('open tip, slide',weight*(Y-front)/(PH+ZT-7),weight*.25)
    if t==130:
        print('vertical lip lift tip N',weight*(rear-Y)/(rear-R2(Point(22.4,70.3),130).x))
        print('axial pull slide N',weight*.25/(np.sin(np.deg2rad(40))+.25*np.cos(np.deg2rad(40))))
        for h in [1.6,1.8,2.]:
            k=2400*6*3**3/(4*29**3)
            for gap in [1.,.5]:
                T=18*k*(h-gap)
                print('height/gap',h,gap,'spring torque, lip lift, pink pull, rotary push',*[round(x,2) for x in (T,(T+g)/68.25,(T+g)/54.15,(T+g)/31.85)])
