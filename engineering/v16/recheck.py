from pathlib import Path
from manifold3d import Mesh,Manifold
import trimesh as tm
def read(path):
    t=tm.load(path,force='mesh')
    assert t.is_volume and t.body_count==1
    return Manifold(Mesh(t.vertices.astype('float32'),t.faces.astype('uint32')))
for f in sorted(Path('print').glob('*.3mf')):
    a,b=read(f),read(Path('tmp/rebuild')/f)
    delta=(a-b).volume()+(b-a).volume()
    print(f, 'independent export difference mm3', delta)
    assert abs(delta)<.1
