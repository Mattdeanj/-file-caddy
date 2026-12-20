"""Reproduce the original mesh-based checks from the parent repo. Run as its own process."""
import sys
from pathlib import Path
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'cad'))
from model import *
import trimesh as tm
from manifold3d import Mesh
def load(n):
    t=tm.load(root/'print'/('FileCaddy_'+n+'.3mf'),force='mesh')
    assert t.is_volume
    return t,Manifold(Mesh(np.array(t.vertices,'f'),np.array(t.faces,'uint32')))
r,R=load('tray')
d,B=load('dock_body')
q,Q=load('right_cheek')
R=R.rotate([-90,0,0]).translate([0,-UP,13.4])
dock=B.rotate([0,90,0]).translate([-76,11.928864,7.552987])+Q.rotate([0,-90,0]).translate([76,11.928864,7.552987])
print('Overlap',max((R.rotate([t,0,0])^dock).volume() for t in range(131)))
F=Manifold()
for f in build_files():F+=f['handle']+f['shaft']+f['stop']+(f['ring'] if f['ring'] else Manifold())
print('Original handles gap',min(F.rotate([t,0,0]).min_gap(dock,6) for t in range(131)))
for k in [0,4]:
 for off in [0,2,3,4,5,6]:
  z=ROWS[k]-AP+off*(1 if k==4 else -1)
  top=46.4
  if k:h=cyly(2,top-9.5,top-.8,33,z,48)+Manifold.cylinder(.8,2,1.4,48).rotate([-90,0,0]).translate([33,top-.8,z])
  else:h=cyly(1.25,top-13,top,33,z,48)+cyly(1.9,top-13,top-11.8,33,z)
  print(ISO[k],off,round(h.min_gap(dock,5),3),round((h^dock).volume(),3))
mt=r.volume*.00127*.55
md=(d.volume+q.volume)*.00127*.5
yd=(d.volume*d.center_mass[1]+q.volume*q.center_mass[1])*.00127*.5/md+11.928863
def rot(t):
 a=np.deg2rad(t)
 return np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
cen=(np.array([r.center_mass[2]-24,13.4-r.center_mass[1]])*mt+15*np.array([2.4+28.4,22.3]))/(mt+30)
print('masses',mt,md,yd,cen)
m=mt+30;W=(m+md)*.00981
print('W',W)
for t in [0,60,90,92,130]:
 y,z=rot(t)@cen;Y=(m*y+md*yd)/(m+md)
 print(t,y,z,-m*.00981*y,Y,Y+40,53.8577-Y)
 if not t:print('open',W*(Y+40)/(PH+59.3))
l=rot(130)@[22.4,70.3]
print('lip',l, W*(53.8577-Y)/(53.8577-l[0]),W*(Y+40)/(73.8867-40))
print('swing',S.bounds,PH+max(S.bounds[3],D.bounds[3]),'depth',D.bounds[2]-S.bounds[0])
for geom in [cheek,D]:
 print('contact',geom.intersection(box(-300,-PH-1,300,-PH+.00001)).bounds)
for a in ROWS:
 p=rot(130)@[XS,a-AP]+[0,PH]
 print(a-AP,p,'tipping pull front',W*(Y+40)/((p[0]+40)*.766+p[1]*.6428),'insert back',W*(53.8577-Y)/((p[0]-53.8577)*.766+p[1]*.6428))
print('pad normal',R2(stop_open,-130).intersection(LineString([(-40,53.3),(0,53.3)])))
print('lip calc',rot(130)@[24,70.3])
