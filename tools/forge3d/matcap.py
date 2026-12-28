"""python3 matcap.py [out.webp] : three balls rendered by Blender (Cycles), packed in one small picture the figure shader looks up by normal.
r = hammered metal under a bright sky with a dark ground, g = worn leather and lacquer, b = hair (a brushed, stretched shine)."""
import bpy,math,sys,os,numpy as np,cv2
def ball(kind,size=192):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.preferences.addon_enable(module='cycles');sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=96;sc.cycles.use_denoising=False;sc.render.resolution_x=sc.render.resolution_y=size;sc.render.film_transparent=True;sc.view_settings.view_transform='Raw';sc.render.image_settings.file_format='OPEN_EXR';sc.render.threads_mode='FIXED';sc.render.threads=4
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=1);o=bpy.context.object;bpy.ops.object.shade_smooth();o.rotation_euler=(math.radians(90),0,0) if kind!='hair' else (0,0,0)
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=2.0;q=bpy.data.objects.new('c',c);q.location=(0,-6,0);q.rotation_euler=(math.radians(90),0,0);sc.collection.objects.link(q);sc.camera=q
    m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree.nodes;L=m.node_tree.links;t.clear();out=t.new('ShaderNodeOutputMaterial');g=t.new('ShaderNodeBsdfAnisotropic');g.inputs['Color'].default_value=(1,1,1,1);g.inputs['Roughness'].default_value=dict(metal=.20,leather=.46,hair=.40)[kind];g.inputs['Anisotropy'].default_value=.86 if kind=='hair' else 0.
    if kind=='hair': g.inputs['Rotation'].default_value=.25;tn=t.new('ShaderNodeTangent');tn.direction_type='RADIAL';tn.axis='Z';L.new(tn.outputs[0],g.inputs['Tangent'])
    L.new(g.outputs[0],out.inputs[0]);o.data.materials.append(m)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sp.inputs[0]);r=n.new('ShaderNodeValToRGB');mp=n.new('ShaderNodeMapRange');mp.inputs['From Min'].default_value=-1;mp.inputs['From Max'].default_value=1;l.new(sp.outputs['Z'],mp.inputs['Value']);l.new(mp.outputs[0],r.inputs[0]);l.new(r.outputs[0],n['Background'].inputs['Color'])
    e=r.color_ramp.elements;S=dict(metal=[(0,.30),(.30,.20),(.46,.05),(.50,.10),(.53,.95),(.62,.62),(.80,.40),(1,.75)],leather=[(0,.10),(.45,.06),(.55,.30),(.8,.36),(1,.5)],hair=[(0,.02),(.55,.04),(.72,.16),(1,.30)])[kind]
    while len(e)<len(S): e.new(.5)
    for x,(p,v) in zip(e,S): x.position=p;x.color=(v,v,v,1)
    for loc,rot,size_,pw in (((-3.2,-3.4,4.2) if kind!='hair' else (-1.6,-4.4,3.7),None,1.7 if kind!='hair' else 3.4,dict(metal=70,leather=60,hair=190)[kind]),((4,2.4,2.),None,1.2,dict(metal=42,leather=26,hair=30)[kind])):
        a=bpy.data.lights.new('a','AREA');a.size=size_;a.energy=pw;b=bpy.data.objects.new('a',a);b.location=loc;import mathutils;b.rotation_euler=(-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(b)
    f=os.path.join(bpy.app.tempdir,'ball.exr');sc.render.filepath=f;bpy.ops.render.render(write_still=True);im=bpy.data.images.load(f);x=np.empty(size*size*4,'f4');im.pixels.foreach_get(x);x=x.reshape(size,size,4)[::-1];a=np.maximum(x[...,3],1e-3);v=x[...,:3].mean(-1)/a
    # beyond the ball's edge the last colour goes on, so a grazing normal never reads black
    yy,xx=np.mgrid[0:size,0:size];dx=(xx+.5)/size*2-1;dy=(yy+.5)/size*2-1;rr=np.maximum(np.hypot(dx,dy),1e-6);k=np.minimum(1,.955/rr);v=v/(1+.35*v);return cv2.remap(v.astype('f4'),(((dx*k+1)*size-1)/2).astype('f4'),(((dy*k+1)*size-1)/2).astype('f4'),cv2.INTER_LINEAR)
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/maps/matcap.webp');A=[ball(k) for k in ('metal','leather','hair')]
    for k,a in zip(('metal','leather','hair'),A): print(k,[round(float(np.percentile(a,q)),3) for q in (5,50,90,99)])
    A=[np.clip(cv2.GaussianBlur(a,(0,0),1.0)/s,0,1) for a,s in zip(A,[float(np.percentile(a,99.2)) for a in A])];cv2.imwrite(out,(np.stack(A[::-1],-1)*255+.5).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92]);cv2.imwrite(sys.argv[2],(np.hstack(A)*255).astype(np.uint8)) if len(sys.argv)>2 else None;print(os.path.getsize(out),'bytes')
