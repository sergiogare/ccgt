"""CCGT GT1 | Escena en metros y materiales de estudio. Ejecutar desde Blender 5.3."""
from pathlib import Path
import bpy,sys,os,math,json
from math import sin,cos,pi,radians,sqrt
from mathutils import Matrix,Vector,Euler
P=Path(__file__).resolve().parent.parent
T=P/'trabajo'
sys.path.insert(0,str(P/'scripts'))
bpy.ops.wm.open_mainfile(filepath=str(T/'importacion.blend'),load_ui=False)
sc=bpy.context.scene
sc.name='CCGT   /   Montaje en estudio'
sc.unit_settings.system='METRIC'
sc.render.engine='CYCLES'
prefs=bpy.context.preferences.addons['cycles'].preferences
try:
    prefs.compute_device_type='OPTIX'
    prefs.refresh_devices()
    for d in prefs.devices:d.use=d.type=='OPTIX'
    if any(d.use for d in prefs.devices):sc.cycles.device='GPU'
except Exception as e:print(e)
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sc.render.fps=24;sc.frame_start=1;sc.frame_end=456
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB';sc.render.image_settings.compression=16
sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPTIX';sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.07;sc.cycles.adaptive_min_samples=4
sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=3;sc.cycles.transmission_bounces=3;sc.cycles.transparent_max_bounces=14;sc.cycles.sample_clamp_indirect=4
sc.render.use_persistent_data=True;sc.render.film_transparent=False
sc.view_settings.view_transform='Khronos PBR Neutral'
sc.view_settings.exposure=0
sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.36
sc.render.filepath='//../trabajo/fotogramas/'
bpy.context.preferences.filepaths.save_version=0
def coll(n):
    c=bpy.data.collections.new(n);sc.collection.children.link(c);return c
studio=coll('90   •   Estudio y óptica')
def move(o,c):
    for old in list(o.users_collection):old.objects.unlink(o)
    c.objects.link(o)
def point(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def key(name,loc,target,size,width,power,color,spread=155):
    l=bpy.data.lights.new(name,'AREA');l.shape='RECTANGLE';l.size=size;l.size_y=width;l.energy=power;l.color=color;l.spread=radians(spread)
    o=bpy.data.objects.new(name,l);studio.objects.link(o);o.location=loc;point(o,target);return o
sc.world=bpy.data.worlds.new('Ciclorama | ambiente')
sc.world.use_nodes=True
bg=sc.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.23,.26,.31,1);bg.inputs[1].default_value=.62
key('01 | Seda cenital',(-1.9,-.3,5.6),(0,0,.2),4.8,3.1,460,(1,.974,.945))
key('02 | Tira longitudinal',(3.4,1.7,3.6),(0,.1,.6),1.05,5.8,240,(.90,.95,1))
key('03 | Ventana frontal',(-.7,-5.4,2.3),(0,-.7,.5),4.3,1.55,225,(.94,.97,1))
key('04 | Separación',(-3.4,3.9,2.55),(0,.4,.8),4.2,.72,360,(1,.96,.9))
key('05 | Recorte vertical',(5.5,-2.1,1.7),(0,0,.7),1.1,2.6,95,(1,.99,.97))
for obj in studio.objects:
    if obj.name.startswith(('01','02','03','04')):obj.visible_glossy=False
w=sc.world.node_tree
white=w.nodes.new('ShaderNodeBackground');white.inputs[0].default_value=(3,3,3,1)
lightpath=w.nodes.new('ShaderNodeLightPath');wm=w.nodes.new('ShaderNodeMixShader')
w.links.new(lightpath.outputs[0],wm.inputs[0]);w.links.new(bg.outputs[0],wm.inputs[1]);w.links.new(white.outputs[0],wm.inputs[2]);w.links.new(wm.outputs[0],w.nodes['World Output'].inputs[0])
cam=bpy.data.objects.new('CCGT  •  Cámara',bpy.data.cameras.new('Óptica de estudio'));studio.objects.link(cam);sc.camera=cam
cam.data.lens=56;cam.data.clip_start=.035;cam.data.clip_end=125
def pose(az,el,dist,h=.56,lens=56,y=-.075):
    az=radians(az);el=radians(el)
    tar=Vector((0,y,h))
    cam.location=tar+dist*Vector((sin(az)*cos(el),-cos(az)*cos(el),sin(el)));point(cam,tar);cam.data.lens=lens
pose(49,12.1,8.5,.54,56)
M={}
def material(name,col,metal=0,rough=.35,coat=0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    c=tuple(col) if isinstance(col,(list,tuple)) else (col,)*3
    m.diffuse_color=(*c,1);m.metallic=metal;m.roughness=rough
    n=m.node_tree.nodes;bs=n.get('Principled BSDF');bs.location=(0,100)
    bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough;bs.inputs['Coat Weight'].default_value=coat;bs.inputs['Coat Roughness'].default_value=.13
    M[name]=m
    return m
def bs(m):return m.node_tree.nodes.get('Principled BSDF')
def node(m,t,x,y):
    a=m.node_tree.nodes.new('ShaderNode'+t);a.location=(x,y);return a
def join(m,a,b):m.node_tree.links.new(a,b)
def bump(m,scale,strength,distance):
    tex=node(m,'TexNoise',-640,-200);tex.inputs['Scale'].default_value=scale;tex.inputs['Detail'].default_value=2.4
    t=node(m,'TexCoord',-885,-200)
    join(m,t.outputs['Object'],tex.inputs[0])
    b=node(m,'Bump',-260,-170);b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=distance
    join(m,tex.outputs['Fac'],b.inputs['Height']);join(m,b.outputs[0],bs(m).inputs['Normal'])
def texture(m,path,cutout=True):
    t=node(m,'TexImage',-455,120);t.image=bpy.data.images.load(str(next((P/'fuentes').glob(path))),check_existing=True)
    join(m,t.outputs[0],bs(m).inputs['Base Color'])
    if cutout:join(m,t.outputs[1],bs(m).inputs['Alpha'])
def glass(name,c,f):
    m=material(name,.02,0,.05)
    n=m.node_tree.nodes;n.remove(bs(m))
    clear=node(m,'BsdfTransparent',-375,70);clear.inputs[0].default_value=(*c,1)
    ref=node(m,'BsdfAnisotropic',-375,-115);ref.inputs['Roughness'].default_value=.045;ref.inputs['Color'].default_value=((.46,.5,.56,1) if name.startswith('19') else (.48,.525,.565,1))
    fr=node(m,'Fresnel',-610,300);fr.inputs[0].default_value=f
    mix=node(m,'MixShader',-100,110)
    for a,b in [(fr.outputs[0],mix.inputs[0]),(clear.outputs[0],mix.inputs[1]),(ref.outputs[0],mix.inputs[2]),(mix.outputs[0],n['Material Output'].inputs[0])]:join(m,a,b)
    return m
paint=material('01 / Blanco glaciar • poliuretano',(.478,.504,.534),.155,.24,.42)
carbon=material('02 / Laminado de carbono',(.021,.025,.031),.28,.33,.28)
rubber=material('03 / Slick • goma vulcanizada',(.014,.0155,.017),0,.545);bump(rubber,460,.23,.00017)
trim=material('04 / EPDM',.010,0,.47)
black=material('05 / Polímero grafito',(.018,.021,.026),.08,.37)
cavity=material('06 / Revestimiento interior',.006,.01,.67)
alloy=material('07 / Aluminio mecanizado',(.49,.517,.54),.89,.272)
dark=material('08 / Acero pavonado',(.075,.089,.104),.76,.33)
chrome=material('09 / Reflector',(.73,.775,.82),.955,.135)
wheel=material('10 / Magnesio satinado',(.48,.51,.545),.79,.245,.21)
brake=material('11 / Disco de carbono',(.145,.136,.124),.67,.37);bump(brake,420,.12,.00012)
caliper=material('12 / Pinza • aleación anodizada',(.46,.306,.135),.75,.32)
red=material('13 / Rubí',(.46,.004,.004),.32,.18,.4)
amber=material('14 / Ámbar',(.95,.265,.012),.16,.21,.42)
mirror=material('15 / Espejo',.9,1,.038)
suede=material('16 / Alcantara',.016,0,.78);bs(suede).inputs['Sheen Weight'].default_value=.21;bump(suede,350,.27,.00025)
strap=material('17 / Arnés',(.36,.008,.006),0,.55)
brass=material('18 / Latón',(.5,.285,.07),.78,.235)
glass1=glass('19 / Parabrisas laminado',(.48,.6,.67),1.48)
glass2=glass('20 / Policarbonato',(.91,.96,1),1.45)
glass3=glass('21 / Óptica',(.52,.62,.73),1.69)
decal=material('22 / Vinilos de competición',.5,.08,.33,.15);texture(decal,'*Livery*395b.png')
badge=material('23 / Escudos esmaltados',.5,.32,.24,.4);texture(badge,'koe_badge*.png')
labels=material('24 / Símbolos',.25,.05,.43);texture(labels,'*symbols*199.png')
mesh=material('25 / Malla negra',.014,.48,.41)
tex=node(mesh,'TexImage',-450,100);tex.image=bpy.data.images.load(str(P/'fuentes/grille.png'));join(mesh,tex.outputs[1],bs(mesh).inputs['Alpha'])
t=node(carbon,'TexImage',-650,-50);t.image=bpy.data.images.load(str(P/'fuentes/common_carbon05_norm.png'));t.image.colorspace_settings.name='Non-Color'
normal=node(carbon,'NormalMap',-265,-130);normal.inputs[0].default_value=.28;join(carbon,t.outputs[0],normal.inputs[1]);join(carbon,normal.outputs[0],bs(carbon).inputs['Normal'])
# Plano blanco de estudio con oclusión de contacto y rebote gris neutro.
floor=material('Suelo • seda blanca',(.24,.25,.265),0,.34)
lp=node(floor,'LightPath',-260,815)
lit=node(floor,'BsdfDiffuse',-30,450);lit.inputs[0].default_value=(1.02,1.02,1.02,1)
mix=node(floor,'MixShader',270,430);join(floor,lp.outputs[0],mix.inputs[0]);join(floor,bs(floor).outputs[0],mix.inputs[1]);join(floor,lit.outputs[0],mix.inputs[2]);join(floor,mix.outputs[0],floor.node_tree.nodes['Material Output'].inputs[0])
floor.node_tree.nodes['Material Output'].location=(495,350)
coord=node(floor,'TexCoord',-1140,680);rad=node(floor,'VectorMath',-925,680);rad.operation='LENGTH';join(floor,coord.outputs['Object'],rad.inputs[0])
rng=node(floor,'MapRange',-700,680);rng.interpolation_type='SMOOTHERSTEP';rng.inputs[1].default_value=2.15;rng.inputs[2].default_value=4.05;join(floor,rad.outputs[1],rng.inputs[0])
silk=node(floor,'Emission',-50,740);silk.inputs[0].default_value=(2.55,2.55,2.55,1)
edge=node(floor,'MixShader',205,690);join(floor,rng.outputs[0],edge.inputs[0]);join(floor,lit.outputs[0],edge.inputs[1]);join(floor,silk.outputs[0],edge.inputs[2]);join(floor,edge.outputs[0],mix.inputs[2])
bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,0));ground=bpy.context.object;ground.name='Infinito blanco';ground.data.materials.append(floor);move(ground,studio)
def choose(i,n,s):
    if i in (280,284):return mirror
    if i in [287,288]:return carbon
    if i<12 and i%3==0:return caliper
    if i in (149,158,153,154,162,163,224,229,260,261,262,263):return chrome
    if i in range(12,16):return brake
    if 232<=i<=235:return rubber
    if 252<=i<=259 or 272<=i<=275:return dark
    if 264<=i<=271:return wheel
    if i in (195,198,222):return strap
    if i in [141,143,147]:return glass1
    if i in [151,160]:return glass3
    if i in (216,):return brass
    if i in (120,191,116,119,180,182,184):return alloy
    if s=='Glass':return glass2
    if s=='Carpaint':return paint
    if s=='red':return red
    if s=='yellow':return amber
    if s=='carbonfiber':return carbon
    if s=='livery':return decal
    if s=='grille':return mesh
    if s=='label':return labels
    if s=='badge':return badge
    if s in ('carpet','alcantara'):return suede
    if 'chrome' in n:return chrome
    if s=='aluminium':return alloy
    if 'backfacing' in n or 'frame' in n or 'zeroblack' in n:return cavity
    if 'rubber' in n:return trim
    if 'metal' in n or i in (223,129):return dark
    return black
O={o['idx']:o for o in sc.objects if 'idx' in o}
for i,o in O.items():
    obmat=o.matrix_world.copy()
    o.data.transform(Matrix.Scale(100,4)@obmat);o.matrix_world=Matrix.Identity(4)
    n=o.name.split(':')[-1]
    s=o.material_slots[0].material.name[5:-1]
    o.data.materials.clear();o.data.materials.append(choose(i,n,s))
    o.name='%03d   %s'%(i,n.replace('_a_LODS0_',' · ').replace('_LODS0_',' · '))
z0=-min(v.co.z for i in range(232,236) for v in O[i].data.vertices)
for o in O.values():o.data.transform(Matrix.Translation((0,0,z0-.001)))
for i in [136,138,142,146]:
    bpy.data.objects.remove(O.pop(i),do_unlink=True)
for m in list(bpy.data.materials):
    if m.users==0:bpy.data.materials.remove(m)
for im in list(bpy.data.images):
    if im.users==0:bpy.data.images.remove(im)
print('Altura de piso',z0,flush=True)
def test(label,percent=55,samples=12):
    sc.render.resolution_percentage=percent;sc.cycles.samples=samples;sc.render.filepath=str(T/(label+'.png'))
    bpy.ops.render.render(write_still=True)
if '--' in sys.argv and 'estudio' in sys.argv:
    test('luz3',66,32)
    pose(34,8,8.15,.54,55);test('luz4',50,32)
