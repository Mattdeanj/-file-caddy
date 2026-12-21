import bpy, json, math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=16
s.cycles.use_denoising=False
s.render.resolution_x=1050
s.render.resolution_y=850
s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=91
s.world=bpy.data.worlds.new('soft')
s.world.color=(.42,.46,.52)
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
def mat(c):
    if c in mats:return mats[c]
    rgb={'body':(.055,.215,.225),'metal':(.44,.48,.5),'foam':(.8,.75,.62),'white':(.93,.93,.92),'pink':(.94,.17,.41),'purple':(.36,.07,.69),'gray':(.34,.36,.4),'bg':(.68,.71,.74)}
    m=bpy.data.materials.new(c);m.use_nodes=True
    shader=m.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value=(*((tuple((int(c[j:j+2],16)/255)**2.2 for j in [1,3,5])) if c.startswith('#') else rgb[c]),1)
    shader.inputs['Roughness'].default_value=.46 if c!='metal' else .25
    shader.inputs['Metallic'].default_value=.85 if c=='metal' else 0.
    mats[c]=m
    return m
mats={};moving=[]
items,ph=json.load(open('tmp/studio.json'))
for verts,faces,c,moves in items:
    m=bpy.data.meshes.new(c);m.from_pydata(verts,[],faces);m.update()
    o=bpy.data.objects.new(c,m);s.collection.objects.link(o);o.scale=(.01,)*3
    o.data.materials.append(mat(c))
    if moves:moving.append(o)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-ph*.01))
bpy.context.object.data.materials.append(mat('bg'))
def point(o,target):
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,power,size in [((-3,-3,4),410,3),((3,2,4),340,2),((2,-3,1),90,2)]:
    bpy.ops.object.light_add(type='AREA',location=loc)
    light=bpy.context.object;light.data.energy=power;light.data.shape='DISK';light.data.size=size
    point(light,(0,0,0))
bpy.ops.object.camera_add()
s.camera=bpy.context.object;s.camera.data.type='ORTHO'
for name,a,loc,target,scale in [('open',130,(2,-5,4.4),(0,-.04,.045),2.65),('closed',0,(3,-5,2.4),(0,.18,.11),2.46)]:
    for o in moving:o.rotation_euler.x=math.radians(a);o.location.z=-.00045
    s.camera.location=loc;point(s.camera,target);s.camera.data.ortho_scale=scale
    s.render.filepath='results/'+name+'.jpg'
    bpy.ops.render.render(write_still=True)
