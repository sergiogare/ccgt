"""Coreografía original, cuerpos rígidos y cámara. Unidades en metros, tiempo en fotogramas."""
from bpy_extras.object_utils import world_to_camera_view
import csv
sc.frame_end=480
# Ciclorama totalmente blanco durante el prerroll y el primer destello de aparición.
for frame,ev in [(1,10.),(10,10.),(11,0.)]:
    sc.view_settings.exposure=ev
    sc.view_settings.keyframe_insert(data_path='exposure',frame=frame)
thick=O[29].modifiers.new('Espesor de la bandeja','SOLIDIFY');thick.thickness=.008;thick.offset=-1
# Encendido de las luces de cruce después del apoyo.
beam=lens.copy();beam.name='36 / Luz de cruce'
for i in [153,162]:O[i].data.materials[0]=beam
bs(beam).inputs['Emission Color'].default_value=(.695,.844,1,1)
for frame,power in [(1,.21),(445,.21),(452,5.8),(458,4.1),(480,4.1)]:
    socket=bs(beam).inputs['Emission Strength'];socket.default_value=power;socket.keyframe_insert(data_path='default_value',frame=frame)

sc.render.fps=24
sc.cycles.samples=32;sc.cycles.adaptive_threshold=.055;sc.cycles.adaptive_min_samples=8
sc.cycles.use_animated_seed=False
sc.render.resolution_percentage=100
sc.render.use_file_extension=True
sc.render.image_settings.compression=22
sc.render.filepath='//../trabajo/fotogramas/'
sections={a:coll(a+'   •   '+b) for a,b in [('00','Movimiento general'),('01','Monocasco y bastidores'),('02','V8 y transmisión'),('03','Suspensión y frenos'),('04','Puesto de conducción'),('05','Carrocería'),('06','Cristales y ópticas'),('07','Aerodinámica'),('08','Ruedas y fijaciones')]}
def parent(n,c):
    o=bpy.data.objects.new(n,None);c.objects.link(o);o.empty_display_type='PLAIN_AXES';o.empty_display_size=.08;return o
master=parent('CCGT   |   Elevación y apoyo',sections['00'])
# Ajuste de asiento del chasis. Ambos ejes son tangentes al suelo al final del recorrido.
front=min(v.co.z for v in O[234].data.vertices);rear=min(v.co.z for v in O[232].data.vertices)
tilt=math.atan2(front-rear,2*1.3386)
master.rotation_euler.x=tilt
landing=-min((master.rotation_euler.to_matrix()@v.co).z for i in range(232,236) for v in O[i].data.vertices)-.00045
def smooth(t):
    t=min(1.,max(t,0.));return t*t*t*(10+t*(-15+6*t))
def track(o,p,f):o.keyframe_insert(data_path=p,frame=f)
for f in [1,396,*range(397,445),480]:
    master.location.z=landing+.278*(1-smooth((f-396)/47))
    track(master,'location',f)
# Cada pieza conserva su escala y su pivote. La opacidad únicamente afecta a la aparición.
for m in set(o.data.materials[0] for o in list(O.values())+sum(extra.values(),[]) if len(o.data.materials)):
    nt=m.node_tree;out=nt.nodes.get('Material Output');src=out.inputs[0].links[0].from_socket
    obinfo=node(m,'ObjectInfo',280,490);tr=node(m,'BsdfTransparent',300,250);sw=node(m,'MixShader',545,165);out.location=(795,165)
    join(m,obinfo.outputs['Alpha'],sw.inputs[0]);join(m,tr.outputs[0],sw.inputs[1]);join(m,src,sw.inputs[2]);join(m,sw.outputs[0],out.inputs[0])
    sw.label='Aparición en el aire'
# La luz sobre los vinilos debe quedar por delante del cristal y de la pintura.
for i in [20,30,38,139,242,276,277,278,282]:
    o=O[i];me=o.data
    for v in me.vertices:v.co+=v.normal*(.00085 if i==139 else .00036)
    me.update()
# La pieza de carbono del FBX comparte techo y difusor. Separarlos sin cortar caras.
def split(idx,tag,fn):
    obj=O[idx];part=obj.copy();part.data=obj.data.copy();aux.objects.link(part);part.name=tag
    for ob,side in [(obj,True),(part,False)]:
        bm=bmesh.new();bm.from_mesh(ob.data)
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if fn(v.co)==side],context='VERTS')
        bm.to_mesh(ob.data);bm.free();ob.data.update()
    extra[tag].append(part)
split(23,'difusor',lambda v:v.z<.46)
split(144,'cristalI',lambda v:v.x>0)
split(145,'pilotoI',lambda v:v.x>0)
for i in [212,213,214]:split(i,'estriboI',lambda v:v.x>0)
def seq(a,b):return list(range(a,b+1))
used=set();usedx=set();cue=[];rigs=[]
def piece(section,name,ids,ex,start,end,off,rot=(0,0,0),pivot=None,fade=8,arc=.035):
    ids=list(ids)
    assert not(set(ids)&used),(name,set(ids)&used)
    used.update(ids)
    if isinstance(ex,str):ex=[ex]
    assert not(set(ex)&usedx),(name,ex)
    usedx.update(ex)
    objects=[O[i] for i in ids]+sum([extra[x] for x in ex],[])
    assert objects,name
    bb=[Vector(p) for o in objects for p in o.bound_box]
    if pivot is None:pivot=tuple((min(v[i] for v in bb)+max(v[i] for v in bb))/2 for i in range(3))
    center=Vector(pivot);offset=Vector(off);ang=Vector(tuple(radians(a) for a in rot))
    num=len(rigs)+1;rig=parent('%02d   /   %s'%(num,name),sections[section]);rig.parent=master;rig['inicio']=start;rig['encaje']=end
    cue.append((start,end,section,name,len(objects)));rigs.append((rig,objects,start,end))
    for f in range(start,end+1):
        t=(f-start)/(end-start)
        # Entrada suave, giro completado antes del asiento y llegada tangente.
        u=1-smooth(t);v=1-smooth(min(1,t*1.21))
        rig.location=center+offset*u+Vector((0,0,arc*16*t*t*(1-t)*(1-t)))
        rig.rotation_euler=ang*v
        track(rig,'location',f);track(rig,'rotation_euler',f)
    first=objects[0]
    for o in objects:
        move(o,sections[section]);o.parent=rig;o.matrix_parent_inverse=Matrix.Identity(4);o.location=-center
        if o is first:
            for f,on in [(1,False),(start-1,False),(start,True)]:
                o.hide_render=not on;o.hide_viewport=not on
                track(o,'hide_render',f);track(o,'hide_viewport',f)
            for f,alpha in [(start,0.),(start+fade,1.)]:
                o.color=(1,1,1,alpha);o.keyframe_insert(data_path='color',index=3,frame=f)
            o.animation_data.action.name='Aparecer   /   '+name
        else:
            an=o.animation_data_create();an.action=first.animation_data.action;an.action_slot=first.animation_data.action_slot
    return rig
piece('01','Cubeta de carbono',[],'tub',11,50,(.12,-.09,.48),(6,-7,9),fade=14,arc=.016)
piece('01','Fondo plano',[29],[],25,62,(-.17,-.43,-.238),(-2,0,-5),arc=0)
piece('01','Cuna posterior',[],'rearframe',38,73,(0,.62,.34),(3,0,3))
piece('01','Cuna delantera',[],'frontframe',44,79,(0,-.73,.27),(-4,0,-6))
piece('04','Piso del habitáculo',[110,111,113,114,115,123,125],[],48,83,(0,-.04,.91),(-3,5,0))
piece('02','Bloque de ocho cilindros',[],'block',54,92,(0,.06,1.2),(3,0,-9))
piece('02','Caja secuencial y diferencial',[],'gear',64,102,(0,.815,.37),(3,0,0))
piece('02','Bancada derecha',[],'bank-1',73,107,(-.68,.08,.84),(-6,12,4))
piece('02','Bancada izquierda',[],'bank1',82,116,(.72,.08,.83),(6,-12,-4))
piece('02','Radiador delantero',[],'radiator',78,113,(0,-.65,.68),(-16,0,0))
for s,delay,letter in [(-1,0,'D'),(1,9,'I')]:
    piece('02','Colector y escape '+letter,seq(107,109) if s<0 else seq(104,106),'exhaust'+str(s),86+delay,122+delay,(s*.74,.205,.28),(0,s*9,-s*8))
piece('02','Plénum y alimentación',[],'intake',101,137,(0,.12,.93),(-7,0,6))
piece('04','Pedalera',seq(179,190),[],94,127,(.1,-.52,.72),(-12,0,0))
piece('04','Equipamiento interior',[112,116,117,118,119,121,122,124,126,127,128],[],109,143,(-.74,0,.66),(0,-9,0))
piece('04','Túnel y consola',seq(44,58),[],119,154,(0,-.18,.79),(9,0,0))
piece('04','Selector de marchas',seq(208,211),[],137,162,(0,0,.49),(0,-5,0))
piece('03','Tirantes y anclajes',[223],[],115,150,(0,0,-.28),arc=0)
for j in [3,1,0,2]:
    s=1 if j in (0,2) else -1;fr=j in (1,2);a='F' if fr else 'R'
    corner=['TI','DD','DI','TD'][j];ca=[3,6,0,9][j];rotor=[13,14,12,15][j]
    d=[12,6,18,0][j]
    piece('03','Suspensión '+corner,[],'sus'+a+str(s),112+d,149+d,(s*.91,0,.31),(0,s*12,s*4))
    piece('03','Disco '+corner,[rotor],'disc'+str(j),135+d,167+d,(s*.73,0,.035),(s*58,0,0),pivot=(.816*s,(-1 if fr else 1)*1.3386,.333 if fr else .352))
    piece('03','Pinza '+corner,seq(ca,ca+2),[],148+d,179+d,(s*.43,.25,.34),(0,-s*13,0))
piece('04','Baquet del piloto',seq(201,207),[],139,182,(.3,.05,1.06),(8,-12,-8))
piece('04','Arnés de competición',seq(195,200),[],159,192,(.39,-.15,.72),(0,-4,-9))
piece('04','Tablero y distribución de aire',seq(59,62)+[250,251],[],148,186,(0,-.55,.75),(-11,0,0))
piece('04','Instrumentación',seq(129,135),[],168,196,(0,-.01,.58),(0,-6,-3))
piece('04','Columna de dirección',seq(215,218),[],170,198,(.25,.3,.5),(15,0,0))
piece('04','Volante de competición',seq(219,222),[],181,207,(.28,.29,.35),(9,-45,7))
piece('04','Jaula y arco de seguridad',[120]+seq(191,194),[],173,217,(0,.06,.945),(2,-3,-4))
piece('01','Revestimiento delantero',[103],[],231,269,(0,0,.79),(0,0,0))
piece('01','Bastidor de los pasos de rueda',[24],[],190,231,(0,.16,.87),(3,0,3))
piece('07','Difusor trasero',[],'difusor',187,221,(0,.51,-.177),(-2,0,0),arc=0)
piece('05','Bisagras y guarniciones',seq(94,102),[],198,237,(0,0,.85),(0,0,-2))
piece('05','Célula exterior y techo',seq(18,23)+seq(25,28)+[93,236],[],208,253,(0,.015,1.005),(0,-3,2),arc=.012)
piece('05','Fascia posterior',[16,17]+seq(38,43),[],220,256,(0,.52,.17),(4,0,2))
piece('05','Cubierta del motor',seq(237,249),[],229,272,(0,.47,1.02),(12,0,-3))
piece('06','Piloto trasero D',[145]+seq(228,231),[],253,281,(-.1,.485,.18),(0,0,-7))
piece('06','Piloto trasero I',seq(224,227),'pilotoI',258,286,(.1,.485,.18),(0,0,7))
piece('07','Estribo derecho',seq(212,214),[],226,262,(-.76,0,-.097),(0,-8,0))
piece('07','Estribo izquierdo',[],'estriboI',235,271,(.705,0,-.067),(0,8,0))
piece('05','Parachoques delantero',[30,31,32]+seq(34,37),[],231,273,(0,-.525,.16),(-3,0,-3))
piece('07','Splitter de carbono',[33],[],249,283,(0,-.54,-.204),(-3,0,0),arc=0)
piece('05','Puerta derecha',seq(72,80)+[82,86,87,88,91,92],[],242,286,(-1.06,.04,.48),(1,-14,9))
piece('06','Ventanilla derecha',[147],[],269,303,(-.27,.03,.67),(0,-8,0))
piece('06','Parabrisas',[137,139,140,141],[],255,300,(0,-.4,.99),(-9,0,0))
piece('05','Puerta izquierda',seq(63,71)+[81,83,84,85,89,90],[],262,310,(1.08,.09,.47),(0,14,-9))
piece('05','Capó delantero y aletas',seq(168,174),[],275,321,(0,-.45,1.02),(-12,0,3))
piece('06','Cristal del piloto',[143],[],290,326,(.24,.04,.65),(0,7,0))
piece('06','Limpiaparabrisas',[290],[],302,331,(0,-.22,.45),(-8,0,0))
piece('05','Espejo derecho',[177,178]+seq(282,285),[],293,325,(-.69,0,.24),(0,8,8))
piece('05','Espejo izquierdo',[175,176]+seq(278,281),[],313,345,(.72,0,.32),(0,-12,-9))
piece('06','Faro derecho',seq(157,165),[],303,335,(-.25,-.47,.39),(-12,0,-6))
piece('06','Faro izquierdo',seq(148,156),[],310,342,(.25,-.47,.39),(-12,0,6))
piece('06','Cubierta óptica D',[144],[],321,349,(-.13,-.29,.41),(-9,0,0))
piece('06','Cubierta óptica I',[],'cristalI',327,355,(.13,-.29,.41),(-9,0,0))
piece('05','Escudo de la marca',[166,167],[],333,361,(0,-.29,.29),(-6,0,0))
piece('07','Soportes del alerón',[286,289],[],295,333,(0,.12,.84),(7,0,0))
piece('07','Perfil del alerón y derivas',[276,277,287,288],[],313,362,(0,.17,.959),(7,0,2))
for j in [3,1,0,2]:
    s=1 if j in (0,2) else -1;fr=j in (1,2);cy=(-1 if fr else 1)*1.3386;cz=.3326 if fr else .3516
    delay=[25,10,39,0][j];corner=['trasera izquierda','delantera derecha','delantera izquierda','trasera derecha'][j]
    piece('08','Rueda '+corner,[232+j]+[i+j for i in range(252,276,4)],'wheel'+str(j),321+delay,366+delay,(s*1.04,0,0),(s*79,0,0),pivot=(s*.84,cy,cz),arc=0)
    piece('08','Tuerca '+corner,[],'nut'+str(j),350+delay,378+delay,(s*.76,0,0),(s*280,0,0),pivot=(s*.99,cy,cz),fade=5,arc=0)
assert used==set(O),(used-set(O),set(O)-used)
assert usedx==set(extra),set(extra)-usedx
if not aux.objects:bpy.data.collections.remove(aux)

# Interpolación cúbica monótona para la órbita y el reencuadre, sin oscilaciones.
beats=[
 (1,148,31,5.76,.825,51,-.18),
 (49,139,29,8.23,.713,52,-.071),
 (92,126,26.3,8.44,.819,53,.109),
 (137,113,23.1,8.55,.834,54,.099),
 (198,93,19.3,9.12,.875,55,-.045),
 (250,76,16.6,9.54,.951,56,-.07),
 (315,61,14.3,9.85,.995,57,-.124),
 (365,52,12.1,9.73,.906,57,-.158),
 (401,46,10.9,9.05,.808,57,-.188),
 (444,39.5,9.6,8.15,.539,56,-.207),
 (480,36.5,9.2,8.04,.517,56,-.211)]
def interp(f,col):
    def slope(i):
        if i<=0 or i>=len(beats)-1:return 0
        a,b,c=beats[i-1:i+2];v1=(b[col]-a[col])/(b[0]-a[0]);v2=(c[col]-b[col])/(c[0]-b[0])
        return 0. if v1*v2<=0 else 2*v1*v2/(v1+v2)
    i=next((i for i in range(len(beats)-1) if f<=beats[i+1][0]),len(beats)-2)
    a,b=beats[i:i+2];h=b[0]-a[0];u=(f-a[0])/h
    return (1-u)**2*(1+2*u)*a[col]+u*u*(3-2*u)*b[col]+u*(1-u)*h*((1-u)*slope(i)-u*slope(i+1))
for f in range(1,sc.frame_end+1):
    pose(*[interp(f,j) for j in range(1,7)])
    track(cam,'location',f);track(cam,'rotation_euler',f);track(cam.data,'lens',f)
for f,name in [(1,'BLANCO'),(11,'01   MONOCASCO'),(54,'02   V8'),(112,'03   SUSPENSIÓN'),(139,'04   PILOTO'),(208,'05   CARROCERÍA'),(255,'06   CRISTALES'),(313,'07   ALERÓN'),(360,'08   RUEDAS'),(417,'09   CIERRE'),(444,'10   CCGT')]:sc.timeline_markers.new(name,frame=f)
with open(P/'escena'/'secuencia.csv','w',encoding='utf-8-sig',newline='') as f:
    wr=csv.writer(f);wr.writerow(['Entrada','Encaje','Colección','Pieza o conjunto','Objetos']);wr.writerows(sorted(cue))
# Comprobar el estado final con los vértices en coordenadas de mundo.
sc.frame_set(480);bpy.context.view_layer.update()
contacts=[round(min((O[i].matrix_world@v.co).z for v in O[i].data.vertices),6) for i in [232,233,234,235]]
print('APOYO EN METROS',contacts,flush=True)
assert max(map(abs,contacts))<.0014
print('MONTAJE',len(cue),len(used),len(usedx),'TOTAL',sum(c[-1] for c in cue),flush=True)
assert all(not o.hide_render and o.color[3]>.99 for rig,obs,a,b in rigs for o in obs)
sc.frame_set(1);assert all(o.hide_render for rig,obs,a,b in rigs for o in obs)
sc.frame_set(464)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.region_3d.view_camera_zoom=7
            space.overlay.show_overlays=False;space.shading.color_type='MATERIAL';space.shading.light='STUDIO'
            space.shading.show_cavity=True;space.shading.cavity_type='WORLD';space.clip_start=.01
bpy.ops.object.select_all(action='DESELECT')
sc['Obra']='CCGT    /    Koenigsegg GT1    •    2007'
sc['Atribución']='2007 Koenigsegg CCGT (GT1) • Ddiaz Design, basado en Forza Horizon 4. CC BY-NC-SA 4.0. Véanse los créditos del proyecto.'
sc['Fuente']='https://sketchfab.com/3d-models/2007-koenigsegg-ccgt-gt1-a930b9ad6d9b474595c93f1b8c4a3ed6'
sc['Alcance']='Visualización artística. Mecánica reconstruida y secuencia de montaje ilustrativa.'
for txt in ('estudio','mecanica','animacion','montaje','importar'):bpy.data.texts.load(str(D/(txt+'.py')),internal=True)
bpy.ops.file.pack_all()
sc.render.filepath='//../trabajo/fotogramas/'
bpy.ops.wm.save_as_mainfile(filepath=str(P/'escena/CCGT.blend'),compress=True,relative_remap=False)
if 'previa' in sys.argv:
    for f in (1,39,98,185,210,235,270,285,305,345,364,395,432,465,480):
        sc.frame_set(f);test('q%03d'%f,40 if f<480 else 80,16 if f<480 else 48)
