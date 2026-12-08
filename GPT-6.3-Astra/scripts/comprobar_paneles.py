import bpy
from mathutils.bvhtree import BVHTree as BVH
from mathutils import Matrix
from itertools import combinations
from collections import defaultdict
sc=bpy.context.scene
O={o.get('idx'):o for o in sc.objects if o.type=='MESH' and o.get('idx') is not None and o.name[:3].isdigit()}
ids=[22,32,40,89,91,93,141,143,147,148,157,170,176,178,232,233,234,235,243,279,283,286,287,288,290,33,213,201,218,219,103,236]
M={i:([v.co.copy() for v in O[i].data.vertices],[list(p.vertices) for p in O[i].data.polygons]) for i in ids}
g=defaultdict(list);memo={};boxes={}
for f in [480]+list(range(176,418)):
    sc.frame_set(f);trees={};B={}
    for i in ids:
        o=O[i];r=o.parent
        if f<r['inicio']+3:continue
        a=r.parent.matrix_world.inverted()@o.matrix_world
        if f>=r['encaje'] and i in memo:trees[i],B[i]=memo[i];continue
        pts,faces=M[i];vs=[a@p for p in pts];trees[i]=BVH.FromPolygons(vs,faces,all_triangles=False)
        box=[a@__import__('mathutils').Vector(co) for co in o.bound_box]
        B[i]=[(min(p[j] for p in box),max(p[j] for p in box)) for j in range(3)]
        if f>=r['encaje']:memo[i]=(trees[i],B[i])
    for i,j in combinations(trees,2):
        if O[i].parent==O[j].parent:continue
        if f!=480 and f>=max(O[i].parent['encaje'],O[j].parent['encaje']):continue
        if any(a>y or x>b for (a,b),(x,y) in zip(B[i],B[j])):continue
        co=trees[i].overlap(trees[j])
        if co:g[i,j].append((f,len(co)))
for (i,j),a in g.items():
    final=sum(ct for f,ct in a if f==480)
    travel=[(f,ct) for f,ct in a if f!=480 and ct>final+8]
    if travel:print(i,j,'final',final,'rango',travel[0][0],travel[-1][0],'máximo',max(travel,key=lambda e:e[1]))
print('Revisión de proximidad completa. Mallas seleccionadas:',len(ids),' / Fotogramas 176 a 417')
