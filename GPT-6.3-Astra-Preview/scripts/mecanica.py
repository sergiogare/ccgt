"""Elementos complementarios del vano motor, tren rodante y neumáticos.
Reconstrucción para visualización, sin pretensión de ser CAD de fábrica."""
import bmesh
from collections import defaultdict
from mathutils import Quaternion
extra=defaultdict(list)
aux=coll('80   •   Piezas en preparación')
def add(k,n,d,m):
    ob=bpy.data.objects.new(n,d);aux.objects.link(ob)
    ob.data.materials.append(m);extra[k].append(ob);return ob
def solid(k,n,bm,m,bev=0):
    if bev:
        bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bev,segments=3,affect='EDGES',profile=.5,clamp_overlap=True)
    bm.normal_update()
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free()
    return add(k,n,me,m)
def block(k,n,p,dim,m,r=.008,rot=(0,0,0)):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    mat=Matrix.Translation(p)@Euler(rot).to_matrix().to_4x4()@Matrix.Diagonal((*dim,1))
    bm.transform(mat);return solid(k,n,bm,m,r)
def rod(k,n,a,b,r,m,seg=20,r2=None,bevel=0):
    a=Vector(a);b=Vector(b);v=b-a
    bm=bmesh.new()
    mat=Matrix.Translation((a+b)*.5)@v.to_track_quat('Z','Y').to_matrix().to_4x4()
    bmesh.ops.create_cone(bm,cap_ends=True,cap_tris=False,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=v.length,matrix=mat)
    for f in bm.faces:f.smooth=(len(f.verts)==4 and seg>8)
    return solid(k,n,bm,m,bevel)
def tube(k,n,pts,r,m,smooth=True):
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.resolution_u=6;cu.bevel_depth=r;cu.bevel_resolution=3;cu.use_fill_caps=True
    if smooth:
        sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
        for v,p in zip(sp.bezier_points,pts):v.co=p;v.handle_left_type='AUTO';v.handle_right_type='AUTO'
    else:
        sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
        for v,p in zip(sp.points,pts):v.co=(*p,1)
    return add(k,n,cu,m)
def hoop(k,n,center,rad,minor,m,steps=80):
    x,y,z=center
    return tube(k,n,[(x,y+rad*sin(2*pi*j/steps),z+rad*cos(2*pi*j/steps)) for j in range(steps+1)],minor,m,False)
def bolt(k,p,v,m=alloy,r=.009):
    v=Vector(v).normalized();p=Vector(p)
    rod(k,'Arandela',p,p+v*.003,r*1.32,dark,20)
    rod(k,'Tornillo hexagonal',p+v*.003,p+v*.011,r,m,6,bevel=.0008)
iron=material('26 / Fundición',(.175,.181,.188),.7,.365)
mag=material('27 / Cárter de magnesio',(.32,.297,.255),.77,.34)
pipe=material('28 / Escape • titanio templado',(.32,.241,.172),.83,.288)
camcover=material('29 / Tapa de culata',(.033,.04,.053),.63,.248,.16)
spring=material('30 / Muelle',(.61,.26,.022),.56,.32,.21)
grommet=material('31 / Conector',(.032,.042,.058),.46,.34)
mould=material('32 / Relieve del neumático',.027,.0,.52)
ink=material('33 / Tinta del flanco',(.63,.576,.456),.02,.56)
ice=material('34 / Serigrafía',(.6,.626,.651),.18,.4)
# Subestructuras del monocasco.
block('tub','Bandeja del habitáculo',(0,-.283,.124),(1.33,1.55,.083),carbon,.035)
block('tub','Mamparo cortafuegos',(0,.419,.432),(1.2,.075,.616),carbon,.032,(radians(-6),0,0))
for s in (-1,1):
    block('tub','Larguero del monocasco',(.657*s,-.294,.209),(.158,1.464,.225),carbon,.038)
    block('tub','Refuerzo del umbral',(.661*s,-.28,.316),(.138,1.35,.039),dark,.014)
    for y in (-.89,-.594,-.27,.06,.32):bolt('tub',(.659*s,y,.335),(0,0,1),alloy,.007)
    for ii,(y,ny) in enumerate([(-1.02,-1.875),(.468,1.699)]):
        k=('frontframe','rearframe')[ii]
        for z in [.165,.435]:
            rod(k,'Larguero tubular',(.436*s,y,z),(.376*s,ny,z),.026,iron)
        for f in [0,.5,1]:
            yy=y+(ny-y)*f;xx=(.436-.06*f)*s
            rod(k,'Montante',(xx,yy,.165),(xx,yy,.435),.019,dark)
            if f<1:rod(k,'Triangulación',(xx,yy,.165),(xx-.03*s,yy+(ny-y)*.5,.435),.019,iron)
        for f in ([0,1] if s==1 else []):
            yy=y+(ny-y)*f;xx=.436-.06*f
            rod(k,'Travesaño',(-xx,yy,.165),(xx,yy,.165),.024,dark)
    rod('rearframe','Puntal',(.493*s,.454,.659),(.371*s,1.52,.422),.02,alloy)
block('radiator','Panel de refrigeración',(0,-1.756,.334),(.763,.082,.338),dark,.018,(radians(-24),0,0))
for s in (-1,1):
    block('radiator','Depósito lateral',(.379*s,-1.756,.334),(.056,.104,.358),alloy,.014,(radians(-24),0,0))
    tube('radiator','Circuito de agua',[(.381*s,-1.71,.401),(.437*s,-1.595,.408),(.462*s,-1.414,.244),(.476*s,-.927,.207)],.024,trim)
for j in range(29):
    block('radiator','Aleta del intercambiador',((j-14)*.024,-1.794,.351),(.004,.012,.311),iron,.001,(radians(-24),0,0))
# V8 atmosférico longitudinal a 90 grados. Se separan bloque, culatas, colectores y admisión.
block('block','Cárter seco',(0,.839,.208),(.342,.586,.112),mag,.026)
block('block','Bancada',(0,.839,.314),(.377,.569,.185),iron,.025)
for j in range(7):block('block','Nervadura inferior',(0,.588+.082*j,.263),(.4,.018,.14),mag,.007)
for s in (-1,1):
    k='bank'+str(s);e='exhaust'+str(s)
    block('block','Bloque de cilindros',(.134*s,.843,.411),(.24,.545,.263),iron,.018,(0,s*pi/4,0))
    block(k,'Culata DOHC',(.227*s,.843,.508),(.253,.566,.122),alloy,.016,(0,s*pi/4,0))
    block(k,'Junta',(.273*s,.843,.559),(.249,.559,.015),trim,.006,(0,s*pi/4,0))
    block(k,'Tapa de válvulas',(.299*s,.843,.586),(.244,.557,.077),camcover,.021,(0,s*pi/4,0))
    for q in (-1,1):
        xx=.332*s+.059*q;zz=.619-.059*q*s
        block(k,'Relieve de la tapa',(xx,.843,zz),(.029,.516,.015),alloy,.005,(0,s*pi/4,0))
        for y in [.61,.757,.922,1.075]:bolt(k,(xx,y,zz+.005),(.707*s,0,.707),alloy,.006)
    for j in range(4):
        y=.644+j*.132
        rod(k,'Bobina',(.321*s,y,.609),(.356*s,y,.642),.029,black,24,bevel=.003)
        tube(k,'Cableado de encendido',[(.359*s,y,.645),(.33*s,y-.029,.676),(.254*s,y-.022,.705),(.229*s,.562,.679)],.006,trim)
        tube(e,'Primario 4 en 1',[(.304*s,y,.43),((.413+.01*j)*s,y,.409),((.448+.018*j)*s,y+.073,.318),((.45+.015*j)*s,1.136,.244+.031*j),(.383*s,1.345,.259+.015*j)],.0235,pipe)
        tube('intake','Conducto de admisión',[(.184*s,y,.567),(.15*s,y,.684),(.102*s,y,.719),(.059*s,y,.717)],.044,alloy)
        rod('intake','Abrazadera',(.192*s,y,.589),(.175*s,y,.624),.048,dark,24)
    rod(e,'Colector',(.386*s,1.303,.274),(.382*s,1.478,.273),.063,pipe,32,.043,.003)
    rod(e,'Silenciador',(.382*s,1.476,.273),(.379*s,1.803,.273),.05,iron,32,.047,.003)
    for y in [1.483,1.703]:rod(e,'Unión',(.382*s,y,.273),(.382*s,y+.02,.273),.053,alloy)
    rod('intake','Rampa de inyección',(.157*s,.562,.671),(.157*s,1.114,.671),.015,brass)
    for j in range(4):
        rod('intake','Inyector',(.157*s,.64+j*.132,.662),(.182*s,.64+j*.132,.621),.01,grommet)
block('intake','Plénum de admisión',(0,.851,.728),(.245,.568,.132),carbon,.053)
block('intake','Tapa del plénum',(0,.854,.79),(.155,.453,.025),camcover,.012)
for j in range(5):block('intake','Estría de admisión',((j-2)*.025,.861,.803),(.011,.345,.008),iron,.003)
rod('intake','Mariposa',(0,1.09,.727),(0,1.197,.727),.084,alloy,36,.073,.005)
for y in (1.133,1.178):rod('intake','Abrazadera',(0,y,.727),(0,y+.014,.727),.083,dark,36)
rod('gear','Campana de embrague',(0,1.078,.334),(0,1.298,.334),.194,mag,36,.135,.006)
rod('gear','Cambio secuencial',(0,1.263,.334),(0,1.712,.334),.151,iron,12,.092,.006)
for j in range(7):
    y=1.288+j*.058
    rod('gear','Nervadura de caja',(0,y,.334),(0,y+.013,.334),.158-j*.008,mag,12,bevel=.003)
rod('gear','Diferencial',(-.239,1.339,.337),(.239,1.339,.337),.112,mag,28,bevel=.008)
for j in range(10):
    th=pi*.2*j
    bolt('gear',(.131*cos(th),1.291,.334+.131*sin(th)),(0,1,0),alloy,.008)
# Muelles helicoidales y triángulos superpuestos.
for s in (-1,1):
    for front in [False,True]:
        a='F' if front else 'R';k='sus'+a+str(s)
        y=-1.3386 if front else 1.3386;z=.3326 if front else .35161
        if not front:
            rod(k,'Semieje',(.168*s,y,z),(.763*s,y,z),.022,chrome)
            for x in [.241,.65]:
                for j in range(6):rod(k,'Fuelle de junta homocinética',((x+.013*j)*s,y,z),((x+.013*j+.009)*s,y,z),.049-j*.002,trim)
        for h in [-.093,.104]:
            for d in (-1,1):
                rod(k,'Brazo de suspensión',(.392*s,y+.183*d,z+h*.8),(.749*s,y,z+h),.0165,iron,16)
                rod(k,'Buje elástico',(.401*s,y+.176*d-.028,z+h*.8),(.401*s,y+.176*d+.028,z+h*.8),.028,trim)
            rod(k,'Rótula',(.73*s,y,z+h-.021),(.73*s,y,z+h+.021),.028,dark)
        rod(k,'Portamangueta',(.747*s,y,z-.121),(.747*s,y,z+.14),.037,iron)
        rod(k,'Buje',(.711*s,y,z),(.82*s,y,z),.076,alloy,32,bevel=.004)
        rod(k,'Varilla de empuje',(.725*s,y,z-.09),(.42*s,y+.018,z+.195),.012,chrome)
        A=Vector((.437*s,y,z+.17));B=Vector((.222*s,y+.102,z+.17));v=B-A
        rod(k,'Amortiguador',A,B,.018,brass)
        R=v.to_track_quat('Z','Y').to_matrix()
        tube(k,'Muelle helicoidal',[A+v*t+R@Vector((.031*cos(16*pi*t),.031*sin(16*pi*t),0)) for t in [j/144 for j in range(145)]],.005,spring,False)
        for p in [A,B]:rod(k,'Asiento del muelle',p-v*.035,p+v*.035,.039,dark)

# Letras curvadas sobre el perfil cónico de la goma. Geometría final editable.
ff=Path('C:/Windows/Fonts/arialbi.ttf')
font=bpy.data.fonts.load(str(ff)) if ff.exists() else bpy.data.fonts[0]
def tyre_text(k,word,side,cy,cz,rr,x,grad,angle,height,width,m):
    data=bpy.data.curves.new('Molde del fabricante','FONT');data.body=word;data.font=font;data.resolution_u=5
    dg=bpy.context.evaluated_depsgraph_get()
    temp=bpy.data.objects.new('Molde',data);aux.objects.link(temp);dg.update()
    out=bpy.data.meshes.new_from_object(temp.evaluated_get(dg),depsgraph=dg)
    bpy.data.objects.remove(temp,do_unlink=True);bpy.data.curves.remove(data)
    xx=[v.co.x for v in out.vertices];yy=[v.co.y for v in out.vertices]
    if not xx:return
    l,h=min(xx),max(xx);a,b=min(yy),max(yy)
    for v in out.vertices:
        t=angle+side*((v.co.x-l)/(h-l)-.5)*width/rr
        d=((v.co.y-a)/(b-a)-.5)*height;r=rr+d
        v.co=(side*(x-grad*d),cy+r*sin(t),cz+r*cos(t))
    out.update();add(k,word,out,m)
for j in range(4):
    fr=j in (1,2);s=1 if j in (0,2) else -1
    k='wheel'+str(j);cy=(-1 if fr else 1)*1.3386;cz=.3326 if fr else .3516
    x=.974 if fr else .993;rr=.282 if fr else .298
    tyre_text(k,'MICHELIN',s,cy,cz,rr,x+.0015,.29 if fr else .245,-.32*s,.024 if fr else .03,.213 if fr else .25,ink)
    tyre_text(k,'MICHELIN',s,cy,cz,rr,x+.0015,.29 if fr else .245,pi-.32*s,.021 if fr else .026,.20 if fr else .235,ink)
    tyre_text(k,'PILOT   •   SPORT',s,cy,cz,rr,x+.001,.285 if fr else .25,1.27*s,.0115,.17,mould)
    for r,ax in ([(.264,.979),(.268,.978),(.295,.9695)] if fr else [(.269,.998),(.274,.9975),(.317,.9878)]):
        hoop(k,'Nervio del flanco',(ax*s,cy,cz),r,.00115,mould,112)
    ax=.977 if fr else .994
    nut='nut'+str(j)
    rod(nut,'Aro del buje',((ax-.038)*s,cy,cz),((ax-.007)*s,cy,cz),.054,dark,48,bevel=.003)
    rod(nut,'Tuerca central',((ax-.017)*s,cy,cz),((ax+.005)*s,cy,cz),.041,mag,6,bevel=.002)
    rod(nut,'Núcleo',((ax+.004)*s,cy,cz),((ax+.008)*s,cy,cz),.026,dark,40,bevel=.001)
    hoop(nut,'Seguro',((ax+.009)*s,cy,cz),.021,.002,brass,36)
    rod(nut,'Centro',((ax+.004)*s,cy,cz),((ax+.009)*s,cy,cz),.011,iron,12)
    # Aro de fijación del rotor.
    rx=.812 if fr else .831
    for q in range(12):
        t=q*pi/6
        bolt('disc'+str(j),(s*rx,cy+.104*cos(t),cz+.104*sin(t)),(s,0,0),mag,.006)
# Ópticas de proyección. Reflejos suaves y aros internos visibles bajo el policarbonato.
lens=material('35 / Lente de proyector',(.105,.137,.175),.58,.16,.5)
bs(lens).inputs['Emission Color'].default_value=(.26,.345,.44,1);bs(lens).inputs['Emission Strength'].default_value=.48
for i in (153,154,162,163):O[i].data.materials[0]=lens
for i in (149,158):
    m=material('Óptica / bisel '+str(i),(.52,.555,.587),.72,.19,.32)
    bs(m).inputs['Emission Color'].default_value=(.22,.235,.26,1);bs(m).inputs['Emission Strength'].default_value=.56
    O[i].data.materials[0]=m
# Láminas suaves para los reflejos. No añaden luz ni se ven directamente en el encuadre.
def card(n,loc,dim,col,power,target):
    m=material(n,col);nt=m.node_tree
    em=node(m,'Emission',-75,400);em.inputs[0].default_value=(*col,1);em.inputs[1].default_value=power
    join(m,em.outputs[0],nt.nodes['Material Output'].inputs[0])
    m.cycles.emission_sampling='NONE'
    bpy.ops.mesh.primitive_plane_add(size=1,location=loc)
    o=bpy.context.object;o.name=n;move(o,studio);o.data.materials.append(m);point(o,target);o.scale=(*dim,1)
    o.visible_camera=False;o.visible_diffuse=False;o.visible_shadow=False;o.visible_transmission=False;o.visible_volume_scatter=False
card('Caja de luz   /   techo',(-3.1,1.6,5.7),(5.5,2.4),(.9,.947,1),2.1,(0,0,.5))
card('Caja de luz   /   banda',(4.5,.7,3.3),(6,.68),(.91,.964,1),2.9,(0,0,.5))
card('Caja de luz   /   frontal',(-1.8,-5.4,2.1),(3.75,.64),(.93,.97,1),1.85,(0,0,.46))
card('Caja de luz   /   perfil',(-4,-2.1,1.7),(.47,3.85),(1,.96,.93),2.2,(0,0,.6))
