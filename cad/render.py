import bpy, bmesh, sys, os, math, glob
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
state,view,out=args[0],args[1],args[2]; W=int(args[3]); H=int(args[4]); SAMPLES=int(args[5])
SRC=args[6] if len(args)>6 else 'out'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; S=0.01
def mat(name,col,rough=0.4,metal=0.0,alpha=1.0,bevel=0.6,spec=0.5,sss=0.0,trans=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    c=[int(col[i:i+2],16)/255 for i in (1,3,5)]; c=[x**2.2 for x in c]
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Alpha'].default_value=alpha
    if 'Transmission Weight' in b.inputs: b.inputs['Transmission Weight'].default_value=trans
    if sss and 'Subsurface Weight' in b.inputs:
        b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(0.02,0.02,0.02)
    if bevel:
        bv=nt.nodes.new('ShaderNodeBevel'); bv.inputs['Radius'].default_value=bevel*S; bv.samples=4
        nt.links.new(bv.outputs['Normal'],b.inputs['Normal'])
    return m
ghost = (view=='section')
M=dict(
 body=mat('body','#F1EADB',0.38,sss=0.05), body2=mat('body2','#F1EADB',0.38,sss=0.05),
 teal=mat('teal','#1E8C8C',0.32), foam=mat('foam','#8FB4DA',0.95,bevel=0.3,alpha=0.42 if ghost else 1.0),
 steel=mat('steel','#C8CCD2',0.25,metal=1.0,bevel=0), gold=mat('gold','#D4A843',0.28,metal=1.0,bevel=0.1),
 stop=mat('stop','#2B5FA8',0.6,bevel=0.1),
 pink=mat('pink','#F2A0C4',0.45,bevel=0.2), gray=mat('gray','#9A9DA1',0.45,bevel=0.2), purple=mat('purple','#7B3FA6',0.45,bevel=0.2), white=mat('white','#FAFAF7',0.45,bevel=0.2),
 r0=mat('r0','#E88A2A',0.4,bevel=0), r1=mat('r1','#7B3FA6',0.4,bevel=0), r2=mat('r2','#FAFAF7',0.4,bevel=0), r3=mat('r3','#E8C81E',0.4,bevel=0), r4=mat('r4','#C8202A',0.4,bevel=0), r5=mat('r5','#1F5FB4',0.4,bevel=0),
 floor=mat('floor','#C9CDD1',0.5,bevel=0))
def load(name,m,smooth=35):
    p=f'{SRC}/{name}.stl'
    if not os.path.exists(p): return None
    bpy.ops.wm.stl_import(filepath=p); o=bpy.context.selected_objects[0]; o.scale=(S,S,S)
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bm.to_mesh(o.data); bm.free()
    for poly in o.data.polygons: poly.use_smooth=True
    try: o.data.set_sharp_from_angle(angle=math.radians(smooth))
    except Exception as e: print('sharp fail',e)
    o.data.materials.append(m); return o
sfx='_cut' if ghost else ''
load('dock'+sfx,M['body'])
load(f'rotor_{state}{sfx}',M['body2']); 
for k in range(5): load(f'sponge{k}_{state}{sfx}',M['foam'])
for key,m in (('shaft','steel'),('stop','stop'),('gold','gold'),('h_white','white'),('h_purple','purple'),('h_gray','gray'),('h_pink','pink')):
    load(f'files_{key}_{state}{sfx}',M[m])
for i in range(6): load(f'files_ring{i}_{state}{sfx}',M[f'r{i}'])
# floor
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,0)); bpy.context.object.data.materials.append(M['floor'])
# world
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0.80,0.82,0.84,1); w.node_tree.nodes['Background'].inputs[1].default_value=0.32
def light(loc,size,power,rot):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.size=size; l.data.energy=power; l.rotation_euler=rot; return l
def look(o,target):
    d=Vector(target)-o.location; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
k=light((-3.5,-4.0,5.0),4.0,150,(0,0,0)); look(k,(0,0,0.6))
f=light((4.5,-2.5,3.0),5.0,45,(0,0,0)); look(f,(0,0,0.6))
r=light((0.5,4.0,3.5),3.0,70,(0,0,0)); look(r,(0,0,0.8))
if view=='section':
    w.node_tree.nodes['Background'].inputs[0].default_value=(0.95,0.95,0.94,1); w.node_tree.nodes['Background'].inputs[1].default_value=0.55
    sl=light((6,-1.5,3.0),5.0,260,(0,0,0)); look(sl,(0,0.2,0.7))
bpy.ops.object.camera_add(); cam=bpy.context.object; sc.camera=cam
if view=='hero':
    cam.location=(-2.9,-4.7,2.55); look(cam,(0.0,-0.12,0.62)); cam.data.lens=75
elif view=='front':
    cam.location=(0.0,-5.2,2.6); look(cam,(0,-0.1,0.6)); cam.data.lens=70
elif view=='top':
    cam.location=(0.0,-2.9,4.6); look(cam,(0,-0.25,0.5)); cam.data.lens=70
elif view=='section':
    cam.data.type='ORTHO'; cam.data.ortho_scale=2.35; cam.location=(6,0.18,0.72); look(cam,(0,0.18,0.72))
sc.render.engine='CYCLES'; sc.cycles.samples=SAMPLES; sc.cycles.use_denoising=True; sc.cycles.device='CPU'
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.filepath=out; sc.render.image_settings.file_format='PNG'
sc.view_settings.view_transform='AgX'; sc.view_settings.look='None'
sc.render.threads_mode='AUTO'
bpy.ops.render.render(write_still=True)
