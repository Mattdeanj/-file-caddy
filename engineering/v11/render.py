"""Optional studio views of V11 CAD. Run with system Python and Blender 4.3 on PATH."""
import json,subprocess
from pathlib import Path
from model import *
Path('tmp').mkdir(exist_ok=True)
items=[]
def add(m,color,moving=False):
    a=m.to_mesh()
    items.append([a.vert_properties[:,:3].tolist(),a.tri_verts.tolist(),color,moving])
dock,plate=build_dock()
for part in [dock,plate]:add(part,'body')
add(build_rotor(),'body',True)
for y,z in SCREWS:
    add(cylx(2.75,WD/2,WD/2+3,y,z)-cylx(1.45,WD/2+1.5,WD/2+4,y,z,6),'metal')
for _,_,m in build_sponges():add(m,'foam',True)
for file in build_files():
    for k in ['shaft','handle','stop','ring']:
        m=file[k]
        if m is not None:add(m,{'shaft':'metal','handle':(ISO[file['k']] if file['k'] else PTG[file['i']]),'ring':'gray','stop':'white'}[k],True)
json.dump([items,PH],open('tmp/studio.json','w'))
subprocess.run(['blender','-b','-t','3','--python-exit-code','1','-P','studio.py'],check=True)
