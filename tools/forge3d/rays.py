"""Light baked by Blender (pip install bpy): real rays instead of a guess from nearby points.
near : how much of the close neighbourhood is covered (contact shadows), 0 open .. 1 buried
sky  : what a bright sky over a darker ground leaves on the surface (the volume a painter would put in), 0 .. 1
Without bpy the forge falls back on its old estimate, so nobody has to install Blender to bake a fighter."""
import os,sys,math,tempfile,numpy as np
def ready():
    if os.environ.get('FORGE_NOBPY'): return False
    try: import bpy
    except ImportError: return False
    return True
def _mesh(bpy,name,V,F,UV):
    me=bpy.data.meshes.new(name);n=len(F);me.vertices.add(len(V));me.vertices.foreach_set('co',np.asarray(V,'f4').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel().astype('i4'));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,F.size,F.shape[1],dtype='i4'));me.polygons.foreach_set('loop_total',np.full(n,F.shape[1],'i4'))
    if UV is not None: u=me.uv_layers.new(name='u');q=np.asarray(UV,'f4')[F.ravel()];q[:,1]=1-q[:,1];u.data.foreach_set('uv',q.ravel())
    me.update();me.validate();me.shade_smooth();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o
def _grid(p,off):
    J,I=p['P'].shape[:2];a=np.arange(J*I).reshape(J,I);F=np.stack([a[:-1,:-1],a[:-1,1:],a[1:,1:],a[1:,:-1]],-1).reshape(-1,4);P=p['P'].reshape(-1,3);N=p['N'].reshape(-1,3);q=P[F];g=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]);area=np.linalg.norm(g,axis=1);F=F[area>1e-12];g=g[area>1e-12]
    if len(F) and (g*N[F].mean(1)).sum()<0: F=F[:,::-1]
    return P,F+off
def bake(s,size=1024,samples=40):
    """traces once; FORGE_RAYS=<folder> keeps the result, so that repainting a fighter does not need the rays again"""
    keep=os.environ.get('FORGE_RAYS')
    if keep:
        import hashlib;h=hashlib.sha1(f'{size} {samples}'.encode())
        for p in s.parts: h.update(np.round(p['P'],4).astype('f4').tobytes());h.update(s.atlas(p['cid'],p['uv']).astype('f4').tobytes())
        f=os.path.join(keep,h.hexdigest()[:20]+'.npz')
        if os.path.exists(f): d=np.load(f);return {k:d[k].astype('f4') for k in ('near','sky')}
    R=_trace(s,size,samples)
    if keep: os.makedirs(keep,exist_ok=True);np.savez_compressed(f,**{k:v.astype('f2') for k,v in R.items()})
    return {k:np.asarray(v,'f4').copy() for k,v in R.items()}
def _trace(s,size,samples):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.preferences.addon_enable(module='cycles');sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=samples;sc.cycles.use_denoising=False;sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('FORGE_THREADS','4'));sc.cycles.max_bounces=1;sc.cycles.diffuse_bounces=0
    seen=set();T=[[],[],[],0];O=[[],[],[],0]
    for p in s.parts:
        own=p['cid'] not in seen and not p['name'].endswith('/rim');D=T if own else O
        if not own and 'off' in p and not p['name'].endswith('/rim'): continue # the second drum lies exactly on the first
        if own: seen.add(p['cid'])
        P,F=_grid(p,D[3]);D[0].append(P);D[1].append(F);D[2].append(np.clip(s.atlas(p['cid'],p['uv']),0,1).reshape(-1,2));D[3]+=len(P)
    a=_mesh(bpy,'target',np.vstack(T[0]),np.vstack(T[1]),np.vstack(T[2]));tg=[a]
    if O[1]: _mesh(bpy,'others',np.vstack(O[0]),np.vstack(O[1]),None)
    v=getattr(s,'visage',None)
    if v is not None and getattr(v,'raw',None): # the face is a mesh of its own
        Vv,Un,Nn,Ff=v.raw[:4];h=s.fig.hs*np.array([v.o['slim'],1,1.]);tg.append(_mesh(bpy,'face',np.vstack(Vv)*h+s.fig.hc,np.vstack(Ff),np.clip(np.vstack([s.atlas(ci,u) for ci,u in Un]),0,1)))
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;geo=n.new('ShaderNodeTexCoord');sep=n.new('ShaderNodeSeparateXYZ');mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;mr.inputs['From Max'].default_value=1;mr.inputs['To Min'].default_value=.22;mr.inputs['To Max'].default_value=1.3;l.new(geo.outputs['Generated'],sep.inputs[0]);l.new(sep.outputs['Y'],mr.inputs['Value']);l.new(mr.outputs[0],n['Background'].inputs['Strength']);n['Background'].inputs['Color'].default_value=(1,1,1,1)
    im=bpy.data.images.new('b',size,size,float_buffer=True,is_data=True);m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree.nodes;L=m.node_tree.links;tex=t.new('ShaderNodeTexImage');tex.image=im;ao=t.new('ShaderNodeAmbientOcclusion');ao.samples=12;ao.inputs['Distance'].default_value=.055;em=t.new('ShaderNodeEmission');dif=t.new('ShaderNodeBsdfDiffuse');dif.inputs['Color'].default_value=(1,1,1,1);out=t['Material Output'] if 'Material Output' in t else t.new('ShaderNodeOutputMaterial');L.new(ao.outputs['AO'],em.inputs['Color']);t.active=tex
    for o in tg: o.data.materials.append(m);o.select_set(True)
    bpy.context.view_layer.objects.active=a;R={};margin=max(2,size//256)
    for k in ('near','sky'):
        L.new((em if k=='near' else dif).outputs[0],out.inputs['Surface'])
        for i,o in enumerate(tg):
            for q in tg: q.select_set(q is o)
            bpy.context.view_layer.objects.active=o
            if k=='near': sc.cycles.samples=max(4,samples//8);bpy.ops.object.bake(type='EMIT',margin=margin,use_clear=i==0)
            else: sc.cycles.samples=samples;bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT'},margin=margin,use_clear=i==0)
        x=np.empty(size*size*4,'f4');im.pixels.foreach_get(x);R[k]=x.reshape(size,size,4)[::-1,:,0].copy()
    R['near']=1-np.clip(R['near'],0,1);R['sky']=np.clip(R['sky'],0,1.3)/1.3;return R
