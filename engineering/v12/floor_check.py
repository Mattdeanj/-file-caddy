"""Measure the printed depth from planned material at ten central locations."""
from extrusion import paths
from model import *
from shapely.geometry import LineString
from shapely import linestrings,points,distance
origin=(ZT+FT+TOP_ADD+ZB-FB-BOTTOM_ADD)/2
probes=points([[128+sum(pair)/2+1.1,128+origin-row+AP+.71] for pair in POCK_X for row in ROWS])
for file in ['10-Tray-s0','10-Tray.3mf-classic']:
    layers={}
    for x,y,X,Y,z,e,k in paths('tmp/'+file+'.gcode'):
        if z>4.01:break
        if z>=2.8: layers.setdefault(z,[]).append([[x,y],[X,Y]])
    print(file)
    for z,l in layers.items():
        seg=linestrings(l)
        print('bed z',z,'probes near material within 0.26',sum(min(distance(seg,q))<.26 for q in probes))
