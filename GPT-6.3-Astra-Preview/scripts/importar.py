import bpy,os,mathutils,json
from pathlib import Path
P=Path(__file__).resolve().parent.parent
(P/'trabajo').mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(P/'fuentes/CCGT_FINAL_MODEL.fbx'),use_image_search=True)
bpy.context.view_layer.update()
out=[]
for i,o in enumerate(sorted([o for o in bpy.context.scene.objects if o.type=='MESH'],key=lambda o:o.name)):
    vs=[o.matrix_world@mathutils.Vector(v) for v in o.bound_box]
    lo=[min(v[j] for v in vs) for j in range(3)]
    hi=[max(v[j] for v in vs) for j in range(3)]
    o['idx']=i
    out.append([i,o.name,len(o.data.polygons),[round(x,4) for x in lo+hi],[s.material.name if s.material else '' for s in o.material_slots],list(o.data.uv_layers.keys())])
(P/'trabajo/partes.json').write_text(json.dumps(out,indent=1))
with open(P/'trabajo/mallas.txt','w') as f:
    for i,n,c,b,m,uv in out:print(i,n,c,' '.join('%g'%x for x in b),','.join(m),file=f)
with open(P/'trabajo/materiales.txt','w') as f:
    for m in bpy.data.materials:
        print(m.name,m.users, [round(x,3) for x in m.diffuse_color],[(n.image.name if n.image else '-',len(n.image.pixels) if n.image else '-') for n in m.node_tree.nodes if n.type=='TEX_IMAGE'] if m.node_tree else None,file=f)
print(len(out),len(bpy.data.materials),len(bpy.data.objects))
bpy.ops.wm.save_as_mainfile(filepath=str(P/'trabajo/importacion.blend'))
