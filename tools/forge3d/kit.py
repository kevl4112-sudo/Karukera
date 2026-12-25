"""KARUKERA forge 3D: carves a fighter or a spirit out of distance fields, paints it like inked anime art and rigs it.
Axes: +x is the fighter's A side, +y up, the face looks to -z. Units match the game (a fighter is about 2.1 tall)."""
import sys,os,json,base64,math
sys.path.insert(0,os.environ.get('FORGE_PY',os.path.join(os.environ.get('FORGE_WORK','work'),'py')))
import numpy as np,numba as nb,cv2,xatlas,fast_simplification
from skimage.measure import marching_cubes
from scipy import ndimage as nd
from scipy.spatial import cKDTree
F=np.float32
V=lambda *a:np.array(a,float)
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def rgb(h): return np.array([(h>>16&255)/255,(h>>8&255)/255,(h&255)/255])
def rot(rx=0,ry=0,rz=0):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
# ------------------------------------------------------------------ distance kernels
@nb.njit(parallel=True,fastmath=True,cache=True)
def _prims(P,T,D,K):
    n=P.shape[0];m=T.shape[0];out=np.empty(n,np.float32)
    for i in nb.prange(n):
        x=P[i,0];y=P[i,1];z=P[i,2];d=1e3
        for j in range(m):
            a=D[j]
            if T[j]==0: # round cone a->b
                bx=a[3]-a[0];by=a[4]-a[1];bz=a[5]-a[2];px=x-a[0];py=y-a[1];pz=z-a[2];l2=bx*bx+by*by+bz*bz+1e-12
                t=(px*bx+py*by+pz*bz)/l2;t=min(1.,max(0.,t));qx=px-bx*t;qy=py-by*t;qz=pz-bz*t;e=math.sqrt(qx*qx+qy*qy+qz*qz)-(a[6]+(a[7]-a[6])*t)
            else: # rotated ellipsoid: centre, radii, 3x3 (world->local)
                px=x-a[0];py=y-a[1];pz=z-a[2];u=a[6]*px+a[7]*py+a[8]*pz;v=a[9]*px+a[10]*py+a[11]*pz;w=a[12]*px+a[13]*py+a[14]*pz
                k0=math.sqrt((u/a[3])**2+(v/a[4])**2+(w/a[5])**2);k1=math.sqrt((u/a[3]**2)**2+(v/a[4]**2)**2+(w/a[5]**2)**2)+1e-9;e=k0*(k0-1.)/k1 if k0>.02 else -min(a[3],min(a[4],a[5]))
            k=K[j]
            if k<=0: d=min(d,e)
            else:
                h=max(k-abs(d-e),0.)/k;d=min(d,e)-h*h*k*.25
        out[i]=d
    return out
@nb.njit(parallel=True,fastmath=True,cache=True)
def _tubes(P,A,B,ra,rb,I,TA,TB,far):
    n=P.shape[0];m=A.shape[0];d1=np.empty(n,np.float32);d2=np.empty(n,np.float32);ii=np.empty(n,np.int32);tt=np.empty(n,np.float32)
    for i in nb.prange(n):
        b1=far;b2=far;bi=-1;bt=0.
        for j in range(m):
            bx=B[j,0]-A[j,0];by=B[j,1]-A[j,1];bz=B[j,2]-A[j,2];px=P[i,0]-A[j,0];py=P[i,1]-A[j,1];pz=P[i,2]-A[j,2]
            t=(px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz+1e-12);t=min(1.,max(0.,t));qx=px-bx*t;qy=py-by*t;qz=pz-bz*t;e=math.sqrt(qx*qx+qy*qy+qz*qz)-(ra[j]+(rb[j]-ra[j])*t)
            if e<b1:
                if I[j]!=bi: b2=b1
                b1=e;bi=I[j];bt=TA[j]+(TB[j]-TA[j])*t
            elif I[j]!=bi and e<b2: b2=e
        d1[i]=b1;d2[i]=b2;ii[i]=bi;tt[i]=bt
    return d1,d2,ii,tt
class Prims:
    """Smoothly fused cones and ellipsoids: flesh."""
    def __init__(s): s.T=[];s.D=[];s.K=[]
    def cone(s,a,b,ra,rb,k=.03):
        s.T.append(0);s.D.append(list(a)+list(b)+[ra,rb]+[0]*7);s.K.append(k);return s
    def ell(s,c,r,R=None,k=.03):
        R=np.eye(3) if R is None else R;s.T.append(1);s.D.append(list(c)+list(r)+list(R.T.reshape(-1)));s.K.append(k);return s
    def pair(s,f,*a,**k):
        for x in (-1,1): getattr(s,f)(*[(q[0]*x,q[1],q[2]) if isinstance(q,tuple) else q for q in a],**k)
        return s
    def __call__(s,P): return _prims(P.astype(F),np.array(s.T),np.array(s.D,float),np.array(s.K,float))
    def box(s,pad=.02):
        lo=[];hi=[]
        for t,d in zip(s.T,s.D):
            if t==0:
                r=max(d[6],d[7]);a=np.array(d[:3]);b=np.array(d[3:6]);lo.append(np.minimum(a,b)-r);hi.append(np.maximum(a,b)+r)
            else: r=max(d[3:6]);lo.append(np.array(d[:3])-r);hi.append(np.array(d[:3])+r)
        return np.min(lo,0)-pad,np.max(hi,0)+pad
def curve(pts,n=10):
    p=np.array(pts,float)
    if len(p)==2: return p[0]+(p[1]-p[0])*np.linspace(0,1,n+1)[:,None]
    q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);u=np.linspace(0,len(p)-1-1e-9,n+1);i=u.astype(int);t=(u-i)[:,None];a,b,c,d=q[i],q[i+1],q[i+2],q[i+3]
    return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3)
class Tubes:
    """Many separate strands with their own number, so ink can run between them: locs, ropes, fingers, coral, feathers."""
    def __init__(s): s.S=[]
    def add(s,pts,r,n=8,i=None):
        c=curve(pts,n);m=len(c);r=np.interp(np.linspace(0,1,m),np.linspace(0,1,len(r)),r) if np.ndim(r) else np.full(m,r);i=len(s.S) if i is None else i;s.S.append((c,r,i));return s
    def done(s):
        s.A=np.vstack([c[:-1] for c,r,i in s.S]).astype(F);s.B=np.vstack([c[1:] for c,r,i in s.S]).astype(F);s.ra=np.hstack([r[:-1] for c,r,i in s.S]).astype(F);s.rb=np.hstack([r[1:] for c,r,i in s.S]).astype(F)
        s.I=np.hstack([np.full(len(r)-1,i) for c,r,i in s.S]).astype(np.int32);s.TA=np.hstack([np.linspace(0,1,len(r))[:-1] for c,r,i in s.S]).astype(F);s.TB=np.hstack([np.linspace(0,1,len(r))[1:] for c,r,i in s.S]).astype(F);return s
    def full(s,P): return _tubes(P.astype(F),s.A,s.B,s.ra,s.rb,s.I,s.TA,s.TB,9.)
    def __call__(s,P): return s.full(P)[0]
    def box(s,pad=.02):
        r=max(s.ra.max(),s.rb.max())+pad;return np.minimum(s.A.min(0),s.B.min(0))-r,np.maximum(s.A.max(0),s.B.max(0))+r
def boxsdf(c,h,R=None,r=.008):
    R=np.eye(3) if R is None else R;c=np.array(c,float);h=np.array(h,float)
    def f(P):
        q=(P-c)@R;a=np.abs(q)-(h-r);return np.linalg.norm(np.maximum(a,0),axis=1)+np.minimum(a.max(1),0)-r
    e=np.abs(R)@h+.02;f.lo=c-e;f.hi=c+e;f.uv=lambda P:((P-c)@R)/h;return f
# ------------------------------------------------------------------ parts
class Part:
    def __init__(s,fn,lo,hi,paint,w,fine=False,uv=None,ink=1.,soft=True,name=''): s.fn=fn;s.lo=np.array(lo,float);s.hi=np.array(hi,float);s.paint=paint;s.w=w;s.fine=fine;s.uv=uv;s.ink=ink;s.soft=soft;s.name=name
class Model:
    def __init__(s,bones,joints): s.parts=[];s.bones=bones;s.joints=joints;s.ix={b:i for i,b in enumerate(bones)}
    def add(s,fn,paint,w,lo=None,hi=None,**k):
        if lo is None:
            if hasattr(fn,'box'): lo,hi=fn.box()
            else: lo,hi=fn.lo,fn.hi
        p=Part(fn,lo,hi,paint,w,**k);s.parts.append(p);return p
def grid(parts,h,pad=.03):
    lo=np.min([p.lo for p in parts],0)-pad;hi=np.max([p.hi for p in parts],0)+pad;n=np.ceil((hi-lo)/h).astype(int)+1;G=np.full(n,.08,F);ax=[lo[i]+h*np.arange(n[i]) for i in range(3)]
    for p in parts:
        a=np.clip(np.floor((p.lo-.012-lo)/h).astype(int),0,n);b=np.clip(np.ceil((p.hi+.012-lo)/h).astype(int)+1,0,n)
        if (b<=a).any(): continue
        X=np.stack(np.meshgrid(*[ax[i][a[i]:b[i]] for i in range(3)],indexing='ij'),-1).reshape(-1,3);d=np.empty(len(X),F)
        for i in range(0,len(X),1500000): d[i:i+1500000]=p.fn(X[i:i+1500000])
        s=np.s_[a[0]:b[0],a[1]:b[1],a[2]:b[2]];G[s]=np.minimum(G[s],d.reshape(b-a))
    return G,lo,h
def sample(g,P,cval=.08):
    G,lo,h=g;return nd.map_coordinates(G,((P-lo)/h).T,order=1,mode='constant',cval=cval)
def grad(g,P,e=None):
    e=e or g[2]*.9;N=np.stack([sample(g,P+V(*(e*(np.arange(3)==i))))-sample(g,P-V(*(e*(np.arange(3)==i)))) for i in range(3)],1);return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
def extract(parts,h,tris):
    g=grid(parts,h);v,f,_,_=marching_cubes(g[0],0.,spacing=(h,)*3);v=v+g[1];lab=None
    # drop crumbs that float free
    import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    e=np.vstack([f[:,:2],f[:,1:]]);k,l=cc(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(v),)*2),directed=False);c=np.bincount(l);keep=c[l]>60;f=f[keep[f[:,0]]]
    if len(f)>tris: v,f=fast_simplification.simplify(v.astype(F),f.astype(np.int32),target_count=int(tris),agg=4)
    u,inv=np.unique(f,return_inverse=True);v=v[u].astype(float);f=inv.reshape(-1,3)
    for _ in range(2):
        d=sample(g,v);N=grad(g,v);v-=N*np.clip(d,-h*.6,h*.6)[:,None]
    N=grad(g,v);fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);bad=(fn*N[f].mean(1)).sum(1).sum()<0
    if bad: f=f[:,::-1]
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);f=f[np.linalg.norm(fn,axis=1)>1e-9];return v,f,N,g
@nb.njit(cache=True)
def _raster(uv,F_,W,H):
    out=np.full((H,W),-1,np.int32);bc=np.zeros((H,W,3),np.float32)
    for t in range(F_.shape[0]):
        a=uv[F_[t,0]];b=uv[F_[t,1]];c=uv[F_[t,2]];den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(den)<1e-12: continue
        x0=max(0,int(min(a[0],b[0],c[0])-1));x1=min(W-1,int(max(a[0],b[0],c[0])+1));y0=max(0,int(min(a[1],b[1],c[1])-1));y1=min(H-1,int(max(a[1],b[1],c[1])+1))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                px=x+.5;py=y+.5;l0=((b[1]-c[1])*(px-c[0])+(c[0]-b[0])*(py-c[1]))/den;l1=((c[1]-a[1])*(px-c[0])+(a[0]-c[0])*(py-c[1]))/den;l2=1-l0-l1
                if l0>=-.02 and l1>=-.02 and l2>=-.02: out[y,x]=t;bc[y,x,0]=l0;bc[y,x,1]=l1;bc[y,x,2]=l2
    return out,bc
def nearest(parts,P):
    d1=np.full(len(P),9.,F);d2=np.full(len(P),9.,F);own=np.zeros(len(P),int)
    for i,p in enumerate(parts):
        m=np.where(((P>p.lo-.012)&(P<p.hi+.012)).all(1))[0]
        if not len(m): continue
        d=p.fn(P[m]).astype(F);a=d1[m];b=d2[m];w=d<a
        d2[m]=np.where(w,a,np.minimum(b,np.where(p.ink>0,d,9)));d1[m]=np.where(w,d,a);o=own[m];o[w]=i;own[m]=o
    return d1,d2,own
INK=np.array([.045,.035,.07])
def bake(model,size=1536,body=.0078,head=.0052,tris=(12500,8500),face=None,facebox=None):
    """-> dict with vertices, faces, uv, normals, weights and the painted texture."""
    big=[p for p in model.parts if not p.fine];fin=[p for p in model.parts if p.fine];M=[]
    for ps,h,t in ((big,body,tris[0]),(fin,head,tris[1])):
        if ps: M.append((ps,)+extract(ps,h,t))
    grids=[m[4] for m in M];blur=[(nd.gaussian_filter(g[0],.0125/g[2]),g[1],g[2]) for g in grids];wide=[(nd.gaussian_filter(g[0],.030/g[2]),g[1],g[2]) for g in grids]
    atlas=xatlas.Atlas();sc=[]
    for ps,v,f,N,g in M:
        s=np.ones(len(v))
        q=v.copy()
        if facebox is not None and ps is fin:
            lo,hi=facebox;m=((v>lo)&(v<hi)).all(1)&(N[:,2]<.35);fm=m[f].all(1);atlas.add_mesh((v*2.6).astype(F),f[fm].astype(np.uint32));sc.append((ps,v,f[fm],N,g));f=f[~fm]
        atlas.add_mesh(q.astype(F),f.astype(np.uint32));sc.append((ps,v,f,N,g))
    co=xatlas.ChartOptions();co.max_cost=9.;co.normal_deviation_weight=.9;co.roundness_weight=.004;co.straightness_weight=2.;co.max_iterations=2;po=xatlas.PackOptions();po.resolution=size;po.padding=2;po.bilinear=True;po.create_image=False
    # one page: lower the density until everything fits
    area=sum(np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1).sum()/2*(6.76 if (facebox is not None and i==len(sc)-2 and ps is fin) else 1) for i,(ps,v,f,N,g) in enumerate(sc));tpu=math.sqrt(size*size*.62/area)
    for _ in range(9):
        po.texels_per_unit=tpu;atlas.generate(co,po)
        if atlas.atlas_count==1 and atlas.width<=size and atlas.height<=size: break
        tpu*=.94
    W,H=atlas.width,atlas.height;Vs=[];Fs=[];Us=[];Ns=[];src=[];off=0
    for i,(ps,v,f,N,g) in enumerate(sc):
        vm,ix,uv=atlas[i];Vs.append(v[vm]);Ns.append(N[vm]);Us.append(np.clip(uv,0,1)*[W/size,H/size] if uv.max()<=1.001 else uv/[size,size]);Fs.append(ix.astype(int)+off);src+=[(0 if ps is M[0][0] else 1)]*len(ix);off+=len(vm)
    v=np.vstack(Vs);f=np.vstack(Fs);uv=np.vstack(Us);N=np.vstack(Ns);src=np.array(src)
    tri,bc=_raster((uv*size).astype(F),f.astype(np.int32),size,size);m=tri>=0;t=tri[m];b=bc[m][...,None];P=(v[f[t]]*b).sum(1);Nn=(N[f[t]]*b).sum(1);Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)+1e-9
    col=np.zeros((len(P),3));glow=np.zeros(len(P));keep_ink=np.ones(len(P))
    cav=np.zeros(len(P));cw=np.zeros(len(P));ao=np.zeros(len(P))
    for k,(ps,*_) in enumerate(M):
        s=np.where(src[t]==k)[0]
        if not len(s): continue
        d1,d2,own=nearest(ps,P[s]);cav[s]=(sample(blur[k],P[s])-sample(grids[k],P[s]))/.0125;cw[s]=(sample(wide[k],P[s])-sample(grids[k],P[s]))/.030
        for i,p in enumerate(ps):
            q=s[own==i]
            if not len(q): continue
            ctx=dict(P=P[q],N=Nn[q],cav=cav[q],wide=cw[q]);r=p.paint(ctx);c,gl=(r if isinstance(r,tuple) else (r,0));col[q]=c;glow[q]=gl;keep_ink[q]=p.ink
        line=np.clip(1-(d2-np.maximum(d1,0)-.0016)/.0022,0,1);w=line*keep_ink[s]*(1-np.clip(glow[s]*1.5,0,1));col[s]=col[s]*(1-w[:,None])+INK*w[:,None]
    for h,wt in ((.02,.35),(.05,.35),(.11,.3)):
        q=P+Nn*h;d=np.min([sample(g,q,h) for g in grids],0);ao+=wt*np.clip((h-d)/h,0,1)
    # painted light: a hard cel shadow in the creases, a thin light on the edges
    L=(1-glow)[:,None]*1.;sh=ss(.24,.34,ao+np.clip(-cw,0,1)*.55);deep=ss(.50,.62,ao);crease=ss(.10,.24,-cav);edge=ss(.13,.26,cav)*(1-sh)
    shade=np.array([.70,.63,.74]);dark=np.array([.48,.41,.54]);c=col*(1+(shade-1)*sh[:,None]*L);c=c*(1+(dark/shade-1)*deep[:,None]*L);c=c*(1-(crease[:,None]*L)*.62)+INK*(crease[:,None]*L)*.35
    c=c+(1-c)*(edge[:,None]*L)*.13;c*=1-.10*ss(.2,-.7,Nn[:,1])[:,None]*L
    img=np.zeros((size,size,4),F);img[m,:3]=np.clip(c,0,1);img[m,3]=1-.6*np.clip(glow,0,1);miss=~m
    ix=nd.distance_transform_edt(miss,return_distances=False,return_indices=True);img=img[ix[0],ix[1]]
    # weights
    Wt=np.zeros((len(v),len(model.bones)));vs=np.zeros(len(v),int);vs[f.reshape(-1)]=np.repeat(src,3)
    for k,(ps,*_) in enumerate(M):
        s=np.where(vs==k)[0];D=np.full((len(s),len(ps)),9.)
        for i,p in enumerate(ps):
            q=np.where(((v[s]>p.lo-.03)&(v[s]<p.hi+.03)).all(1))[0]
            if len(q): D[q,i]=p.fn(v[s][q])
        own=D.argmin(1);mn=D.min(1);soft=np.array([p.soft for p in ps]);B=np.exp(-(D-mn[:,None])/.010)*(D<.05)*soft[None];hard=~soft[own];B[hard]=0;B[hard,own[hard]]=1;B/=B.sum(1,keepdims=True)
        for i,p in enumerate(ps):
            q=np.where(B[:,i]>.01)[0]
            if len(q): Wt[s[q]]+=B[q,i][:,None]*p.w(v[s[q]])
    return dict(v=v,f=f,uv=uv,n=N,w=Wt,img=img)
# ------------------------------------------------------------------ preview
@nb.njit(cache=True)
def _view(P,F_,W,H):
    zb=np.full((H,W),1e9,np.float32);tr=np.full((H,W),-1,np.int32);bc=np.zeros((H,W,3),np.float32)
    for t in range(F_.shape[0]):
        a=P[F_[t,0]];b=P[F_[t,1]];c=P[F_[t,2]];den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(den)<1e-9: continue
        for y in range(max(0,int(min(a[1],b[1],c[1]))),min(H-1,int(max(a[1],b[1],c[1])+1))+1):
            for x in range(max(0,int(min(a[0],b[0],c[0]))),min(W-1,int(max(a[0],b[0],c[0])+1))+1):
                l0=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/den;l1=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/den;l2=1-l0-l1
                if l0>=0 and l1>=0 and l2>=0:
                    z=l0*a[2]+l1*b[2]+l2*c[2]
                    if z<zb[y,x]: zb[y,x]=z;tr[y,x]=t;bc[y,x,0]=l0;bc[y,x,1]=l1;bc[y,x,2]=l2
    return zb,tr,bc
def view(m,yaw=0,H=720,W=460,span=2.45,cy=1.12,pitch=.05,cx=0):
    R=rot(pitch,0,0)@rot(0,yaw,0);q=(m['v']-V(cx,0,0))@R.T;n=m['n']@R.T;s=H/span;p=np.stack([W/2-q[:,0]*s,H/2-(q[:,1]-cy)*s,q[:,2]],1);zb,tr,bc=_view(p.astype(F),m['f'].astype(np.int32),W,H);k=tr>=0;out=np.full((H,W,3),(.62,.70,.78));f=m['f'][tr[k]];b=bc[k][...,None]
    uv=(m['uv'][f]*b).sum(1);N=(n[f]*b).sum(1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;S=m['img'].shape[0];t=np.stack([nd.map_coordinates(m['img'][...,c],[uv[:,1]*S-.5,uv[:,0]*S-.5],order=1,mode='nearest') for c in range(4)],1);g=(1-t[:,3])/.6
    l=N@(V(-.45,.6,-.66));lit=.62+.38*ss(-.02,.10,l);c=t[:,:3]*lit[:,None];c=c*(1-g[:,None])+np.clip(t[:,:3]*1.25,0,1)*g[:,None];out[k]=c
    e=(nd.maximum_filter(zb,3)-zb)>.045;out[e]=INK;return (np.clip(out,0,1)*255).astype(np.uint8)
def shots(m,path,yaws=(0,.75,math.pi/2,math.pi,math.pi+.7),**k): cv2.imwrite(path,cv2.cvtColor(np.hstack([view(m,y,**k) for y in yaws]),cv2.COLOR_RGB2BGR),[1,88])
# ------------------------------------------------------------------ export
def pack(m,model,path,name,extra=None,q=82,scope='KarukeraModels'):
    v=m['v'];f=m['f'];W=m['w'];sc=float(np.abs(v).max()/32000);top=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,top,1);w/=w.sum(1,keepdims=True)+1e-12;wi=np.floor(w*255).astype(int);wi[:,0]+=255-wi.sum(1)
    assert len(v)<65536;uv=np.clip(m['uv'],0,1)
    raw=b''.join([np.round(v/sc).astype('<i2').tobytes(),np.round(uv*65535).astype('<u2').tobytes(),f.astype('<u2').tobytes(),np.round(np.clip(m['n'],-1,1)*127).astype('i1').tobytes(),top.astype('u1').tobytes(),wi.astype('u1').tobytes()])
    im=(np.clip(m['img'],0,1)*255+.5).astype(np.uint8);ok,b=cv2.imencode('.webp',cv2.cvtColor(im,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_WEBP_QUALITY,q])
    d=dict(v=2,nv=len(v),nt=len(f),scale=sc,bones=model.bones,joints={k:[round(float(x),4) for x in p] for k,p in model.joints.items()},height=round(float(v[:,1].max()),3));d.update(extra or {});d['data']=base64.b64encode(raw).decode();d['tex']='data:image/webp;base64,'+base64.b64encode(b.tobytes()).decode()
    open(path,'w').write(f'/* {name}: carved and painted by tools/forge3d. */\n(window.{scope}=window.{scope}||{{}}).{name}='+json.dumps(d,separators=(',',':'))+';\n');return os.path.getsize(path)
@nb.njit(parallel=True,fastmath=True,cache=True)
def _leaves(P,C_,R_,M_,far):
    n=P.shape[0];m=C_.shape[0];d1=np.empty(n,np.float32);d2=np.empty(n,np.float32);ii=np.empty(n,np.int32);uv=np.empty((n,2),np.float32)
    for i in nb.prange(n):
        b1=far;b2=far;bi=-1;bu=0.;bv=0.
        for j in range(m):
            x=P[i,0]-C_[j,0];y=P[i,1]-C_[j,1];z=P[i,2]-C_[j,2]
            if x*x+y*y+z*z>(max(R_[j,0],R_[j,1])*1.6+.03)**2: continue
            u=(M_[j,0]*x+M_[j,1]*y+M_[j,2]*z)/R_[j,0];v=(M_[j,3]*x+M_[j,4]*y+M_[j,5]*z)/R_[j,1];w=(M_[j,6]*x+M_[j,7]*y+M_[j,8]*z)/R_[j,2]
            # pointed at the far end (v=+1), round at the root
            s=1.-.72*max(0.,v)**1.5;u2=u/max(s,.12);k0=math.sqrt(u2*u2+v*v+w*w);k1=math.sqrt((u2/R_[j,0])**2+(v/R_[j,1])**2+(w/R_[j,2])**2)+1e-9;e=k0*(k0-1.)/k1 if k0>.05 else -R_[j,2]
            if e<b1: b2=b1;b1=e;bi=j;bu=u2;bv=v
            elif e<b2: b2=e
        d1[i]=b1;d2[i]=b2;ii[i]=bi;uv[i,0]=bu;uv[i,1]=bv
    return d1,d2,ii,uv
class Leaves:
    """Flat pointed ellipsoids, each with its own number and coordinates: feathers, leaves, scales, plates, crystals."""
    def __init__(s): s.C=[];s.R=[];s.M=[]
    def add(s,root,tip,w,t=.009,n=(0,0,-1)):
        a=np.array(root,float);b=np.array(tip,float);v=b-a;l=np.linalg.norm(v);v/=l;n=np.array(n,float);n=n-v*(n@v);n/=np.linalg.norm(n)+1e-9;u=np.cross(v,n);s.C.append((a+b)/2);s.R.append([w,l/2,t]);s.M.append(np.hstack([u,v,n]));return s
    def done(s): s.C=np.array(s.C,F);s.R=np.array(s.R,F);s.M=np.array(s.M,F);return s
    def full(s,P): return _leaves(P.astype(F),s.C,s.R,s.M,.4)
    def __call__(s,P): return s.full(P)[0]
    def box(s,pad=.02): e=np.abs(s.M[:,:3])*s.R[:,:1]+np.abs(s.M[:,3:6])*s.R[:,1:2]+np.abs(s.M[:,6:9])*s.R[:,2:3];return (s.C-e).min(0)-pad,(s.C+e).max(0)+pad
