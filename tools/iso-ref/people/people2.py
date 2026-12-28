# 2단계(bpy): 조각마다 가볍게 줄이고 한 사람씩 펼친다 → pp/men.npz
import bpy,numpy as np,sys
O=__import__('os').environ['PP'] + '/'; K=['c0','c1','c2','c3','e0','e1','e2','k0']; TG=dict(jk=2600,leg=1500,cuff=320,col=520,neck=140,head=1300,hair=1500,hl=700,hr=700,sh0=300,sh1=300,so0=130,so1=130,band=420,cups=420,boom=160,tool=200); out={}
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
for t,k in enumerate(K):
    z=np.load(O+k+'.npz'); V=[];F=[];PT=[];b=0; names=sorted({x[:-2] for x in z.files})
    for pi,p in enumerate(names):
        me=bpy.data.meshes.new(p); me.from_pydata(z[p+'_v'].tolist(),[],z[p+'_f'].tolist()); o=bpy.data.objects.new(p,me); sc.collection.objects.link(o); d=o.modifiers.new('d','DECIMATE'); d.ratio=min(1,TG[p]/len(z[p+'_f'])); d.use_collapse_triangulate=True
        bpy.context.view_layer.update(); e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); v=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',v); f=np.array([tuple(q.vertices) for q in m.polygons],np.int32); V.append(v.reshape(-1,3)); F.append(f+b); PT+= [pi]*len(f); b+=len(m.vertices); e.to_mesh_clear(); bpy.data.objects.remove(o)
    V=np.concatenate(V); F=np.concatenate(F); PT=np.array(PT); w=np.ones(len(V),np.float32); hd=[i for i,n in enumerate(names) if n in('head','band','cups','boom')]; hh=[i for i,n in enumerate(names) if n in('hl','hr','hair')]; lo=[i for i,n in enumerate(names) if n[:2] in('le','sh','so')]
    w[F[np.isin(PT,hd)]]=1.45; w[F[np.isin(PT,hh)]]=1.15; w[F[np.isin(PT,lo)]]=.72
    me=bpy.data.meshes.new(k); me.from_pydata((V*w[:,None]).tolist(),[],F.tolist()); o=bpy.data.objects.new(k,me); sc.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.25,island_margin=.003,area_weight=.3,scale_to_bounds=False); bpy.ops.uv.pack_islands(rotate=True,margin=.003); bpy.ops.object.mode_set(mode='OBJECT')
    u=np.empty(len(me.loops)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',u); u=u.reshape(-1,2); f2=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',f2); o.select_set(False); bpy.data.objects.remove(o)
    a=u.reshape(-1,3,2); e1,e2=a[:,1]-a[:,0],a[:,2]-a[:,0]; ar=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]).sum()/2; print(k,len(V),len(F),'채움 %.2f'%ar,flush=True); out.update({k+'_v':V,k+'_f':f2.reshape(-1,3),k+'_u':u.reshape(-1,3,2),k+'_p':PT,k+'_n':np.array(names)})
np.savez(O+'men.npz',**out)
