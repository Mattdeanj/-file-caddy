"""Pack both tests on one plate from the checked individual exports."""
from geometry import *
from build import write
click=solid(mesh('02-Click'))
pocket=solid(mesh('01-Pocket')).translate([0,59,0])
assert click.min_gap(pocket,12)>8
write('00-Both-Tests',click+pocket,5)
t=mesh('00-Both-Tests')
assert len(t.split())==5 and t.extents[0]<230 and t.extents[1]<230
