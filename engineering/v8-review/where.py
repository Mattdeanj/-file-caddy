import sys; sys.path.insert(0,'.')
exec(open('/tmp/v8chk/check.py').read().split("fR=p^fb(1)")[0].split("for n in ['00-Both-Tests'")[0])
r=build_rotor(); d,p=build_dock()
def fb(s):
    b=bx(half-3.0,half+CHK-TT+0.03,FOLLOW[0]-3.3,FOLLOW[0]+3.3,FOLLOW[1]-3.3,FOLLOW[1]+3.3); return b if s>0 else b.mirror([1,0,0])
rigid=(d-fb(-1))+(p-fb(1))
for lab,t,off in [('y+0.29 closed',0,(0,.29,0)),('y+0.29 open',130,(0,.29,0)),('z-0.29 open',130,(0,0,-.29)),('y-0.29 closed',0,(0,-.29,0)),('z+0.29 closed',0,(0,0,.29))]:
    o=r.rotate([t,0,0]).translate(list(off))^rigid
    print(lab,'overlap',round(o.volume(),2),'pieces',[np.round(q.bounding_box(),1).tolist() for q in o.decompose()][:6])
# seal extension clearances at closed
ext=seal_extensions()
print('extension-only min gap to dock at closed:',round(ext.min_gap(rigid,5),3),'; with pin 0.29 up',round(ext.translate([0,0,.29]).min_gap(rigid,5),3),'; pin 0.29 back',round(ext.translate([0,.29,0]).min_gap(rigid,5),3),'; pin 0.29 down',round(ext.translate([0,0,-.29]).min_gap(rigid,5),3))
g=[ext.rotate([float(t),0,0]).min_gap(rigid,5) for t in np.arange(0,130.1,1)]; print('extension min gap over sweep',round(min(g),3),'at',int(np.argmin(g)))
print('stop pad top y range',stop_open.bounds,'PH',PH)
