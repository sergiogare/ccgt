import bpy,numpy as np,json,math
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene;cam=sc.camera
P=Path(__file__).resolve().parent.parent
obs=[(o,np.array([v.co[:] for v in o.data.vertices],np.float32)) for o in sc.objects if o.type=='MESH' and o.parent and o.parent.parent]
from collections import defaultdict
cache=defaultdict(list)
for o,v in obs:
    if not len(v):continue
    cache[o.parent].append((o,v))
# envolvente por extremos en 62 direcciones y por subobjeto
reduced={}
d=np.array([[i,j,k] for i in range(-2,3) for j in range(-2,3) for k in range(-2,3) if i or j or k],dtype=np.float32)
for rig,l in cache.items():
    rows=[]
    for o,vs in l:
        ids=np.unique(np.argmax(vs@d.T,axis=0)) if len(vs)>60 else np.arange(len(vs))
        rows.append(vs[ids]+np.array(o.location))
    reduced[rig]=(l[0][0],np.concatenate(rows))
mins={};at={};mx=0;frames=[];start=0;min_height=100;minimum_name=''
for f in range(1,481):
    sc.frame_set(f)
    xyz=[];which=[]
    for r,(o,vs) in reduced.items():
        if o.hide_render or o.color[3]<.09:continue
        a=np.asarray(r.matrix_world)
        xyz.append(vs@a[:3,:3].T+a[:3,3]);which.append((r.name,len(vs)))
    if not xyz:continue
    if not start:start=f
    w=np.concatenate(xyz);cam_inv=np.asarray(cam.matrix_world.inverted())
    p=w@cam_inv[:3,:3].T+cam_inv[:3,3];xy=p[:,:2]*[-cam.data.lens/36,-cam.data.lens/36*16/9]/p[:,2:]+.5
    lr=np.concatenate((xy,1-xy),axis=1)
    for k in range(4):
        i=int(lr[:,k].argmin());margin=lr[i,k]
        ix=int(np.searchsorted(np.cumsum([n for name,n in which]),i,side='right'))
        name=which[ix][0];key=(k,name)
        if margin<mins.get(key,2):mins[key]=float(margin);at[key]=f
    m=w[:,2].min()
    if m<min_height:
        min_height=m;minimum_name=which[int(np.searchsorted(np.cumsum([n for name,n in which]),w[:,2].argmin(),side='right'))][0]+' / '+str(f)
    frames.append([f,*lr.min(0).round(4).tolist()])
print('MARGINS',[(k,round(m,4),at[k]) for k,m in sorted(mins.items(),key=lambda z:z[1])[:18]])
print('FLOOR',min_height,minimum_name,'APPEAR',start)
print('END',frames[-1])
print('IMAGES',[(im.name,bool(im.packed_file)) for im in bpy.data.images if im.users])
(P/'trabajo/encuadre.json').write_text(json.dumps(frames))
