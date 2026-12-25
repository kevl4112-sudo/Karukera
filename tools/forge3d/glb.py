"""Blender bridge. A fighter leaves the game as a rigged .glb, an artist sculpts it further, it comes back as a model file.
   python3 glb.py export <id> <folder>                       -> <id>.glb and <id>_mask.png
   python3 glb.py import <file.glb> <id> [--mask file.png] [--like id] [--out file.js]
   python3 glb.py check <id>                                 there and back again, nothing may move
Needs numpy and opencv only. The rules a model must follow are in Docs/fighter-modelling-spec.md."""
import base64,json,math,os,struct,sys
import cv2,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));MODELS=os.path.join(HERE,'../../dist/art/models')
MAT=['skin','cloth','leather','metal','hair','glow'];MORPHS=['blink','squint','wide','brow_down','brow_up','jaw','grit','smile','sad']
LIMIT=dict(near=52000,mid=15000,far=5000)
def load(id_):
    s=open(os.path.join(MODELS,id_+'.js'),encoding='utf8').read();return json.loads(s[s.index('={"v"')+1:].rstrip().rstrip(';'))
def picture(uri): return cv2.imdecode(np.frombuffer(base64.b64decode(uri.split(',')[-1]),np.uint8),-1)
# ---- the resting skeleton, the same rules as makeSculpted in dist/art/sculpted.js: every bone has a place and a turn about z
def skeleton(m):
    J={k:np.array(v,float) for k,v in m['joints'].items()};own=m.get('place') or {};O={}
    at=lambda x,y,z=0.:np.array([x,y,z],float);d=lambda a,b:math.atan2(b[0]-a[0],-(b[1]-a[1]))
    def put(n,p,a,r=0.): O[n]=(p,np.asarray(a,float),r)
    n,w=J['neck'],J['waist'];put('rig',None,at(0,0));put('hips','rig',at(0,(J['hipA'][1]+J['hipB'][1])/2));put('spine','hips',w);put('chest','spine',at(0,w[1]+.2));put('neck','chest',n);put('head','neck',at(n[0],n[1]+.07))
    for s in 'BA':
        sh,el,wr,kn,hi,ke,an=[J[k+s] for k in ('shoulder','elbow','wrist','knuck','hip','knee','ankle')];u,f,h,t,c=d(sh,el),d(el,wr),d(wr,kn),d(hi,ke),d(ke,an)
        for b,p,a,r in (('clav','chest',at(sh[0]*.28,sh[1]-.03),0),('shM_','clav'+s,sh,u/2),('arm','clav'+s,sh,u),('elM_','arm'+s,el,(u+f)/2),('elbow','arm'+s,el,f),('hand','elbow'+s,wr,h),('fing','hand'+s,kn,h),('hiM_','hips',hi,t/2),('leg','hips',hi,t),('knM_','leg'+s,ke,(t+c)/2),('knee','leg'+s,ke,c),('foot','knee'+s,an,0),('toe','foot'+s,at(an[0],.03,-.13),0)): put(b+s,p,a,r)
        put('flap'+s,'hips',own['flap'+s][1] if 'flap'+s in own else at(hi[0]*1.4,hi[1]-.1,.02))
    put('sash','hips',at(0,w[1]-.02,-.17));put('hair0','head',at(0,n[1]+.16,.1));put('hair1','hair0',at(0,n[1]-.14,.14));put('hair2','head',at(0,n[1]+.3,.04));put('cape0','chest',at(0,1.70,.15));put('cape1','cape0',at(0,1.08,.20))
    for k,v in own.items():
        if k!='head' and not k.startswith('flap'): put(k,v[0],v[1],v[2])
    for b in m['bones']:
        if b not in O: put(b,'rig',at(0,0))
    return {b:O[b] for b in m['bones']}
def turn(p,a): c,s=math.cos(a),math.sin(a);M=np.eye(4);M[:2,:2]=[[c,-s],[s,c]];M[:3,3]=p;return M
def weave(grids,level):
    out=[];o=0
    def pick(n,s,least): m=n-1;s=max(1,min(s,m//least));return np.array(list(range(0,m,s))+[m])
    for I,J,flag,low in grids:
        if low>level:
            c=pick(I,1<<level,(4 if level>1 else 5) if flag&2 else 1);r=pick(J,1<<level,1);C,R=np.meshgrid(np.arange(len(c)-1),np.arange(len(r)-1));p,q,u,v=[(o+r[R+i]*I+c[C+k]).ravel() for i,k in ((0,0),(0,1),(1,0),(1,1))]
            out.append(np.stack([p,u,q,q,u,v] if flag&1 else [p,q,u,q,v,u],1).reshape(-1,3))
        o+=I*J
    return np.vstack(out)
class Reader:
    def __init__(s,b): s.b=b;s.o=0
    def __call__(s,t,n,k=1): z=np.dtype(t).itemsize;a=np.frombuffer(s.b,t,n*k,s.o);s.o+=n*k*z;return a.reshape(-1,k) if k>1 else a
def unpack(m):
    r=Reader(base64.b64decode(m['data']));n=m['nv'];d=dict(P=r('<i2',n,3)*m['scale'],UV=r('<u2',n,2)/65535,N=r('i1',n,3)/127,SI=r('u1',n,4),SW=r('u1',n,4))
    d['tris']=[r('<u2',k,3).astype(int) for k in m['tris']] if 'tris' in m else [weave(m['grids'],k) for k in range(3)]
    f=m.get('face')
    if f: d['face']=dict(P=r('<i2',f['nv'],3)*f['scale'],UV=r('<u2',f['nv'],2)/65535,N=r('i1',f['nv'],3)/127,F=r('<u2',f['nt'],3).astype(int),M={k:r('i1',f['nv'],3)*f['mscale'] for k in f['morphs']})
    return d
# ---- glb
def export(id_,folder):
    m=load(id_);d=unpack(m);O=skeleton(m);bones=m['bones'];world={b:turn(O[b][1],O[b][2]) for b in bones};blob=bytearray();V,A,imgs=[],[],[]
    def view(b,target=None):
        while len(blob)%4: blob.append(0)
        V.append(dict(buffer=0,byteOffset=len(blob),byteLength=len(b),**({'target':target} if target else {})));blob.extend(b);return len(V)-1
    def acc(a,ct,ty,target=34962,**k): a=np.ascontiguousarray(a);A.append(dict(bufferView=view(a.tobytes(),target),componentType=ct,count=len(a),type=ty,**k));return len(A)-1
    F=lambda a,ty,target=34962:acc(np.asarray(a,'<f4'),5126,ty,target,**({'min':np.asarray(a,'<f4').min(0).tolist(),'max':np.asarray(a,'<f4').max(0).tolist()} if ty=='VEC3' else {}))
    unit=lambda n:n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);tri=lambda t:acc(t.astype('<u4').reshape(-1),5125,'SCALAR',34963)
    tex=view(cv2.imencode('.png',picture(m['tex'])[...,:3])[1].tobytes());at=dict(POSITION=F(d['P'],'VEC3'),NORMAL=F(unit(d['N']),'VEC3'),TEXCOORD_0=F(d['UV'],'VEC2'),JOINTS_0=acc(d['SI'],5121,'VEC4'),WEIGHTS_0=F(d['SW']/255,'VEC4'))
    nodes=[dict(name=b,**({'children':[]})) for b in bones];ix={b:i for i,b in enumerate(bones)};top=[]
    for b in bones:
        p=O[b][0];L=world[b] if p is None else np.linalg.inv(world[p])@world[b];a=math.atan2(L[1,0],L[0,0]);nodes[ix[b]].update(translation=L[:3,3].tolist(),rotation=[0,0,math.sin(a/2),math.cos(a/2)]);(nodes[ix[p]]['children'] if p else top).append(ix[b])
    meshes=[dict(name='body' if k==0 else f'body_LOD{k}',primitives=[dict(attributes=at,indices=tri(t),material=0)]) for k,t in enumerate(d['tris'])];sk=[]
    for k,q in enumerate(meshes): nodes.append(dict(name=q['name'],mesh=k,skin=0));sk.append(len(nodes)-1)
    f=d.get('face')
    if f:
        meshes.append(dict(name='face',primitives=[dict(attributes=dict(POSITION=F(f['P'],'VEC3'),NORMAL=F(unit(f['N']),'VEC3'),TEXCOORD_0=F(f['UV'],'VEC2')),indices=tri(f['F']),material=0,targets=[dict(POSITION=F(x,'VEC3')) for x in f['M'].values()])],weights=[0.]*len(f['M']),extras=dict(targetNames=list(f['M']))))
        nodes.append(dict(name='face',mesh=len(meshes)-1));nodes[ix['head']]['children'].append(len(nodes)-1)
    for q in nodes:
        if 'children' in q and not q['children']: del q['children']
    ibm=F(np.stack([np.linalg.inv(world[b]).T.reshape(-1) for b in bones]),'MAT4',None);root=len(nodes);nodes.append(dict(name=id_,children=top+sk))
    j=dict(asset=dict(version='2.0',generator='KARUKERA forge3d'),scene=0,scenes=[dict(nodes=[root])],nodes=nodes,meshes=meshes,skins=[dict(joints=list(range(len(bones))),inverseBindMatrices=ibm,skeleton=ix['rig'])],materials=[dict(name='fighter',pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=1))],textures=[dict(source=0)],images=[dict(name=id_+'_colour',bufferView=tex,mimeType='image/png')],accessors=A,bufferViews=V,buffers=[dict(byteLength=len(blob))])
    h=json.dumps(j,separators=(',',':')).encode();h+=b' '*(-len(h)%4);blob+=b'\0'*(-len(blob)%4);os.makedirs(folder,exist_ok=True);out=os.path.join(folder,id_+'.glb')
    with open(out,'wb') as o: o.write(struct.pack('<III',0x46546C67,2,28+len(h)+len(blob))+struct.pack('<II',len(h),0x4E4F534A)+h+struct.pack('<II',len(blob),0x004E4942)+bytes(blob))
    cv2.imwrite(os.path.join(folder,id_+'_mask.png'),picture(m['mask']));print(out,os.path.getsize(out)//1024,'KB,',len(bones),'bones,',[len(t) for t in d['tris']],'triangles + face',len(f['F']) if f else 0)
class Glb:
    def __init__(s,path):
        b=open(path,'rb').read();assert b[:4]==b'glTF','not a .glb file';n=struct.unpack('<I',b[12:16])[0];s.j=json.loads(b[20:20+n]);s.b=b[28+n:];s.w={}
        def walk(i,M):
            q=s.j['nodes'][i];L=np.eye(4)
            if 'matrix' in q: L=np.array(q['matrix'],float).reshape(4,4).T
            else: x,y,z,w=q.get('rotation',(0,0,0,1));R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);L[:3,:3]=R*np.array(q.get('scale',(1,1,1)));L[:3,3]=q.get('translation',(0,0,0))
            s.w[i]=M@L;[walk(c,s.w[i]) for c in q.get('children',())]
        [walk(i,np.eye(4)) for i in s.j['scenes'][s.j.get('scene',0)]['nodes']]
    def acc(s,i):
        a=s.j['accessors'][i];k=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)[a['type']];t={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];z=np.dtype(t).itemsize
        def raw(v,off,n,k_,t_): v=s.j['bufferViews'][v];q=np.dtype(t_).itemsize*k_;st=v.get('byteStride',q);o=v.get('byteOffset',0)+off;return np.stack([np.frombuffer(s.b,t_,n,o+c*np.dtype(t_).itemsize) if st==np.dtype(t_).itemsize else np.ndarray((n,),t_,s.b,o+c*np.dtype(t_).itemsize,(st,)) for c in range(k_)],1)
        r=raw(a['bufferView'],a.get('byteOffset',0),a['count'],k,t).astype(float) if 'bufferView' in a else np.zeros((a['count'],k))
        if 'sparse' in a: q=a['sparse'];I=raw(q['indices']['bufferView'],q['indices'].get('byteOffset',0),q['count'],1,{5121:'u1',5123:'<u2',5125:'<u4'}[q['indices']['componentType']])[:,0].astype(int);r[I]=raw(q['values']['bufferView'],q['values'].get('byteOffset',0),q['count'],k,t)
        if a.get('normalized'): r/=np.iinfo(np.dtype(t)).max
        return r
    def image(s,i): v=s.j['bufferViews'][s.j['images'][i]['bufferView']];o=v.get('byteOffset',0);return cv2.imdecode(np.frombuffer(s.b[o:o+v['byteLength']],np.uint8),cv2.IMREAD_UNCHANGED)
def bring(path,id_,mask=None,like=None,out=None):
    g=Glb(path);j=g.j;m0=load(like or id_);O=skeleton(m0);nodes=j['nodes'];name={i:q.get('name','') for i,q in enumerate(nodes)};bad=[]
    if not j.get('skins'): sys.exit('No skin in the file: export with the armature and "Skinning" on.')
    sk=j['skins'][0];jn=[name[i] for i in sk['joints']];lost=[b for b in jn if b not in m0['bones']]
    if lost: sys.exit(f'Bones the game does not know: {lost}. Keep the names of the exported skeleton.')
    B=[b for b in m0['bones'] if b in jn];need=[b for b in ('rig','hips','spine','chest','neck','head','armA','armB','elbowA','elbowB','handA','handB','legA','legB','kneeA','kneeB','footA','footB') if b not in jn]
    if need: sys.exit(f'Missing bones: {need}')
    rest={b:np.linalg.inv(x.reshape(4,4).T) for b,x in zip(jn,g.acc(sk['inverseBindMatrices']))};find=lambda n:next((i for i in nodes_ if name[i].split('.')[0]==n),None);nodes_=[i for i,q in enumerate(nodes) if 'mesh' in q]
    # the armature may stand in a turned or scaled object: measure everything from the root bone, which rests at the origin
    base=np.linalg.inv(rest['rig'])
    def part(i,skinned=True):
        P_,N_,U_,I_,W_,T_,M_=[],[],[],[],[],[],[];o=0;q=j['meshes'][nodes[i]['mesh']];names=q.get('extras',{}).get('targetNames',[])
        for p in q['primitives']:
            a=p['attributes'];P=g.acc(a['POSITION']);n=len(P);t=g.acc(p['indices']).astype(int).reshape(-1,3) if 'indices' in p else np.arange(n).reshape(-1,3)
            P_.append(P);N_.append(g.acc(a['NORMAL']));U_.append(g.acc(a['TEXCOORD_0']) if 'TEXCOORD_0' in a else np.zeros((n,2)));T_.append(t+o);o+=n;mat=j['materials'][p['material']].get('name','') if 'material' in p else '';M_+=[mat]*len(t)
            if skinned: I_.append(g.acc(a['JOINTS_0']).astype(int));w=g.acc(a['WEIGHTS_0']);W_.append(w/np.maximum(w.sum(1,keepdims=True),1e-9))
        mo={}
        for k,nm in enumerate(names): mo[nm]=np.vstack([g.acc(p['targets'][k]['POSITION']) for p in q['primitives']])
        return dict(P=np.vstack(P_),N=np.vstack(N_),U=np.vstack(U_),T=np.vstack(T_),I=np.vstack(I_) if skinned else None,W=np.vstack(W_) if skinned else None,mats=M_,morphs=mo)
    move=lambda M,P:P@M[:3,:3].T+M[:3,3];unit=lambda n:n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    b0=find('body')
    if b0 is None: sys.exit('No mesh called "body".')
    lods=[part(b0)]+[part(find(f'body_LOD{k}')) if find(f'body_LOD{k}') is not None else None for k in (1,2)]
    for k,n in ((1,'mid'),(2,'far')):
        if lods[k] is None: bad.append(f'no body_LOD{k}: the {n} distance will draw the full model')
    share=[];parts=[];off=0
    for q in lods:
        if q is None: share.append(share[-1]);continue
        same=next((r for r in parts if len(r[0]['P'])==len(q['P']) and np.array_equal(r[0]['P'],q['P'])),None)
        if same is None: parts.append((q,off));share.append(q['T']+off);off+=len(q['P'])
        else: share.append(q['T']+same[1])
    P=move(base,np.vstack([q['P'] for q,_ in parts]));N=unit(np.vstack([q['N'] for q,_ in parts])@base[:3,:3].T);U=np.vstack([q['U'] for q,_ in parts]);W=np.vstack([q['W'] for q,_ in parts]);I=np.array([B.index(b) for b in jn])[np.vstack([q['I'] for q,_ in parts])]
    if off>65535: sys.exit(f'{off} vertices with the distance models: 65,535 is the limit.')
    for k,n in enumerate(('near','mid','far')):
        if len(share[k])>LIMIT[n]: bad.append(f'{n}: {len(share[k])} triangles, the budget is {LIMIT[n]}')
    y=P[~np.array([b.startswith('gear') for b in B])[I[np.arange(len(I)),W.argmax(1)]],1] # carried things rest at the origin
    if y.min()<-.05 or not 1.5<y.max()<3.6: bad.append(f'height runs from {y.min():.2f} to {y.max():.2f}: feet belong at 0, metres')
    w=np.rint(W*255).astype(int);w[np.arange(len(w)),W.argmax(1)]+=255-w.sum(1);I=np.where(w==0,0,I)
    # joints that the artist moved
    J=dict(m0['joints']);pos=lambda b:[round(float(x),4) for x in (base@rest[b])[:3,3]]
    for k,b in dict(neck='neck',waist='spine',**{a+s:c+s for s in 'AB' for a,c in dict(shoulder='arm',elbow='elbow',wrist='hand',knuck='fing',hip='leg',knee='knee',ankle='foot').items()}).items():
        if b in rest: J[k]=pos(b)
    place={k:[v[0],pos(k) if k in rest and k!='head' else v[1],v[2]] for k,v in (m0.get('place') or {}).items()}
    sc=float(np.abs(P).max()/32000);raw=[np.round(P/sc).astype('<i2'),np.round(np.clip(U,0,1)*65535).astype('<u2'),np.round(N*127).astype('i1'),I.astype('u1'),w.astype('u1')]+[t.astype('<u2') for t in share]
    d=dict(v=3,nv=len(P),scale=sc,bones=B,joints=J,place=place,tris=[len(t) for t in share],height=round(float(P[:,1].max()),3));d.update({k:m0[k] for k in ('gear','cls') if k in m0},look=id_)
    f0=find('face')
    if f0 is not None:
        f=part(f0,False);miss=[k for k in MORPHS if k not in f['morphs']];at=np.array(pos('head'));H=np.eye(4);H[:3,3]=-at
        if miss: bad.append(f'the face lacks the shapes {miss}: they will not move')
        # hung on the head bone, or skinned to it
        hb=next(i for i,q in enumerate(nodes) if name[i]=='head');M=H@base if 'skin' in nodes[f0] else H@base@rest['head']@np.linalg.inv(g.w[hb])@g.w[f0]
        v=move(M,f['P']);fs=float(np.abs(v).max()/32000);mo={k:f['morphs'].get(k,np.zeros_like(v))@M[:3,:3].T for k in MORPHS};ms=max(1e-6,max(float(np.abs(x).max()) for x in mo.values()))/127
        d['face']=dict(m0['face'],nv=len(v),nt=len(f['T']),scale=fs,mscale=ms,at=at.tolist(),morphs=MORPHS);raw+=[np.round(v/fs).astype('<i2'),np.round(np.clip(f['U'],0,1)*65535).astype('<u2'),np.round(unit(f['N']@M[:3,:3].T)*127).astype('i1'),f['T'].astype('<u2')]+[np.round(x/ms).astype('i1') for x in mo.values()]
    else: bad.append('no mesh called "face": the head will not blink or speak')
    col=next((g.image(j['textures'][t['index']]['source']) for q in j.get('materials',()) for t in [q.get('pbrMetallicRoughness',{}).get('baseColorTexture')] if t),None)
    if col is None: col=picture(m0['tex']);bad.append('no colour texture in the file: the old one stays')
    if mask: mk=cv2.imread(mask,cv2.IMREAD_UNCHANGED)
    elif set(lods[0]['mats'])<={'fighter',''}: mk=picture(m0['mask'])
    else: # one flat material per name; bias, strands and ink stay neutral
        z=1024;mk=np.zeros((z,z,4),np.uint8);mk[...]=(51,0,128,255)
        for k,n in enumerate(MAT):
            t=lods[0]['T'][[x.lower().startswith(n) for x in lods[0]['mats']]]
            if len(t): cv2.fillPoly(mk,list(np.round(lods[0]['U'][t]*z).astype(np.int32)),(round(k*51),0,128,255));cv2.polylines(mk,list(np.round(lods[0]['U'][t]*z).astype(np.int32)),True,(round(k*51),0,128,255),3)
    if max(col.shape[:2])>2048: col=cv2.resize(col,(2048,2048),interpolation=cv2.INTER_AREA)
    e=lambda im,q:'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes()).decode();d.update(data=base64.b64encode(b''.join(x.tobytes() for x in raw)).decode(),tex=e(col[...,:3],84),mask=e(mk,101))
    out=out or os.path.join(MODELS,id_+'.js');open(out,'w',encoding='utf8').write(f'/* {id_}: modelled by hand, brought in by tools/forge3d/glb.py (format 3). */\n(window.KarukeraModels=window.KarukeraModels||{{}}).{id_}='+json.dumps(d,separators=(',',':'))+';\n')
    kb=os.path.getsize(out)//1024
    if kb>1600: bad.append(f'{kb} KB: the budget is about 1,500')
    print(out,kb,'KB, triangles',[len(t) for t in share]);[print('  note:',x) for x in bad]
if __name__=='__main__':
    a=sys.argv[1:];opt={k[2:]:a[a.index(k)+1] for k in ('--mask','--like','--out') if k in a}
    if len(a)>2 and a[0]=='export': export(a[1],a[2])
    elif len(a)>2 and a[0]=='import': bring(a[1],a[2],**opt)
    elif len(a)>1 and a[0]=='check':
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            export(a[1],t);bring(os.path.join(t,a[1]+'.glb'),a[1],out=os.path.join(t,'x.js'));m=load(a[1]);s=open(os.path.join(t,'x.js'),encoding='utf8').read();n=json.loads(s[s.index('={"v"')+1:].rstrip().rstrip(';'));A_,B_=unpack(m),unpack(n)
        far=max(np.abs(A_['P']-B_['P']).max(),np.abs(A_['face']['P']-B_['face']['P']).max(),max(np.abs(A_['face']['M'][k]-B_['face']['M'][k]).max() for k in MORPHS));same=all(np.array_equal(x,y) for x,y in zip(A_['tris'],B_['tris'])) and np.array_equal(A_['SW'],B_['SW']);print(f'largest move {far*1000:.3f} mm, triangles and weights the same: {same}');sys.exit(0 if far<3e-4 and same else 1)
    else: print(__doc__)
