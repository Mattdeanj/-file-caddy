import sys, numpy as np, trimesh as tm
for f in sys.argv[1:]:
    m=tm.load(f,force='mesh'); n=m.face_normals; a=m.area_faces; c=m.triangles_center
    for lim in (45,55,65):
        sel=(n[:,2]<-np.sin(np.radians(lim)))&(c[:,2]>0.3)
        print(f, 'overhang steeper than %d deg from vertical: %.1f mm2'%(lim,a[sel].sum()), 'z range', (c[sel,2].min().round(1),c[sel,2].max().round(1)) if sel.any() else '')
    print(' extents',m.extents.round(2))
