"""KARUKERA forge 3D, second generation: fighters built from structured surfaces.
Every piece is a grid with clean loops, its own rectangle in the texture (no projection) and, for cloth and metal, real thickness
with a rolled edge. The loader rebuilds the triangles of all three detail levels from the grids, so files stay small.
Axes and units as in kit.py: +x is side A, the face looks to -z, a fighter is about 2.1 tall."""
from paint import *
import body as _b
BONES=_b.BONES+[n+q for q in 'AB' for n in ('tha','thb','ixa','ixb','fgb','tw','tail','cord','ear')]+['sash1','hair3','gear0','gear1','gear2','gear3']
IX={b:i for i,b in enumerate(BONES)};_b.BONES=BONES;_b.IX=IX  # the anatomy's weight functions now write the longer list
MAT=dict(skin=0,cloth=1,leather=2,metal=3,hair=4,glow=5)
norm=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-9)
def th(P): return np.arctan2(P[...,0],-P[...,2])
def swapw(W):
    o=W.copy()
    for b,i in IX.items():
        if b[-1] in 'AB' and b!='rig': o[:,i]=W[:,IX[b[:-1]+('B' if b[-1]=='A' else 'A')]]
    return o
def cast(sdf,O,D,r,off=0.,inner=0.,it=46):
    """walk each ray inwards from distance r until the body is `off` away"""
    sh=np.broadcast(O[...,0],D[...,0]).shape;O=np.broadcast_to(O,sh+(3,)).reshape(-1,3);D=np.broadcast_to(D,sh+(3,)).reshape(-1,3);t=np.full(len(O),float(r)) if np.ndim(r)==0 else np.array(r,float).reshape(-1);off=np.broadcast_to(off,sh).reshape(-1)
    for _ in range(it): t=np.maximum(t-(sdf(O+D*t[:,None])-off)*.85,inner)
    return (O+D*t[:,None]).reshape(sh+(3,))
def gnormal(P,wrap=False,wrapv=False):
    """normals of a grid P[row,column,3]; columns run along u, rows along v"""
    if wrap: Q=np.concatenate([P[:,-2:-1],P,P[:,1:2]],1);du=Q[:,2:]-Q[:,:-2]
    else: du=np.gradient(P,axis=1)
    if wrapv: Q=np.concatenate([P[-2:-1],P,P[1:2]],0);dv=Q[2:]-Q[:-2]
    else: dv=np.gradient(P,axis=0)
    n=np.cross(du,dv);l=np.linalg.norm(n,axis=-1);bad=l<1e-10
    n=norm(n)
    if bad.any(): # a pole: take the mean of the neighbouring ring
        for j in np.where(bad.mean(1)>.5)[0]:
            k=j+1 if j==0 else j-1;n[j]=norm(n[k].mean(0))
    return n
def aaw(d,q,k=1.): return np.clip(.5-d*q['px']*k,0,1)     # 1 inside, one texel soft
def pal(*c): return [C(x) for x in c]
def seg(x,y,a,b):
    a=np.array(a,float);b=np.array(b,float);d=b-a;t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d+1e-12),0,1);return np.hypot(x-a[0]-d[0]*t,y-a[1]-d[1]*t)
def noise(P,s,seed=0): p=P*s+seed*3.1;return (np.sin(p[:,0]*1.9+2.1*np.sin(p[:,1]*1.3+seed))*np.sin(p[:,1]*2.3+1.7*np.sin(p[:,2]*1.7))+np.sin(p[:,2]*2.9+1.3*np.sin(p[:,0]*1.1+p[:,1])))*.5
_job=None
def _run(i): return _job(i)
def _spread(fn,items):
    """the charts are painted side by side in forked workers"""
    global _job;import multiprocessing as mp;_job=fn;cv2.setNumThreads(1)
    with mp.get_context('fork').Pool(int(os.environ.get('FORGE_JOBS',4))) as p: yield from p.imap_unordered(_run,items,1)
def supple(C,r):
    """the same number of rows, but a rounder path and more of them where it turns: a lock bends, it does not break"""
    from scipy.interpolate import PchipInterpolator,CubicSpline
    m=len(C);l=np.linalg.norm(np.diff(C,axis=0),axis=1)
    if l.min()<1e-5: return C,r
    a=np.r_[0,np.cumsum(l)];n=24*m;u=np.linspace(0,a[-1],n);Q=CubicSpline(a,C)(u);w=max(r.max()*1.1,a[-1]/m*.55)/(a[-1]/n);e=2*C[0]-C[1];pad=int(3*w)+1;X=np.vstack([2*Q[0]-Q[1:pad+1][::-1],Q,2*Q[-1]-Q[-pad-1:-1][::-1]]);Q=nd.gaussian_filter1d(X,w,axis=0)[pad:-pad] if pad<n else Q
    d=np.linalg.norm(np.diff(Q,axis=0),axis=1);T=np.diff(Q,axis=0)/(d[:,None]+1e-12);turn=np.r_[0,np.arccos(np.clip((T[1:]*T[:-1]).sum(1),-1,1))];turn=nd.gaussian_filter1d(turn,n/m*.5);k=np.r_[0,np.cumsum(d/d.sum()+1.4*turn/max(turn.sum(),1.2))];k/=k[-1];at=np.interp(np.linspace(0,1,m),k,np.arange(n))
    return np.stack([np.interp(at,np.arange(n),Q[:,i]) for i in range(3)],1),PchipInterpolator(a,r)(u[np.clip(np.round(at).astype(int),0,n-1)])
def _unbury(s,R,f):
    """a spot that lies inside another part has seen no light at all; it takes the light of its surroundings, or it would show as a black stain when the limb moves"""
    near,sky=R['near'],R['sky']
    for c in s.charts:
        x,y,w,h,t=c['rect'];w,h=(h,w) if t else (w,h);S=(slice(max(0,(y-2)//f),(y+h+2)//f+1),slice(max(0,(x-2)//f),(x+w+2)//f+1));n,k=near[S],sky[S];bad=cv2.dilate((n>.93).astype(np.uint8),np.ones((3,3),np.uint8))>0
        if not bad.any(): continue
        if bad.mean()>.7: n[bad]=.18;k[bad]=.5;continue # teeth behind closed lips, a leg under a robe: when it does show, it shows in the open
        left=bad.copy();g=(~bad).astype(F);N_,K_=n*g,k*g
        for sg in (1.5,3,6,12,24,48):
            m=cv2.GaussianBlur(g,(0,0),sg);q=left&(m>.04)
            if q.any(): n[q]=np.minimum(.62,(cv2.GaussianBlur(N_,(0,0),sg)/np.maximum(m,1e-4))[q]);k[q]=(cv2.GaussianBlur(K_,(0,0),sg)/np.maximum(m,1e-4))[q];left&=~q
            if not left.any(): break
        n[left]=.6;k[left]=.25
def _calm(p,mat):
    """normals of the big form: creases stay in the outline and in the paint, the light sees a simple body and leaves one clean shape of shadow"""
    N=p['N'];J,I=N.shape[:2]
    if mat in(3,5) or p['name'].endswith('/rim') or J<4 or I<4: return N
    wrap=np.abs(p['P'][:,0]-p['P'][:,-1]).max()<1e-6;a,b=(1.1,.0) if mat==4 else (1.0,1.0) if mat==0 else (1.9,1.7);M=nd.gaussian_filter1d(N,min(a,J*.16),axis=0,mode='nearest')
    if b:
        if wrap: M=nd.gaussian_filter1d(M[:,:-1],min(b,I*.10),axis=1,mode='wrap');M=np.concatenate([M,M[:,:1]],1)
        else: M=nd.gaussian_filter1d(M,min(b,I*.12),axis=1,mode='nearest')
    l=np.linalg.norm(M,axis=-1,keepdims=True);return np.where(l>.35,M/(l+1e-9),N)
class Forge3:
    def __init__(s,fig):
        s.fig=fig;s.J=fig.J;s.charts=[];s.parts=[];s.place={};s.face=None;s.meta={};s.solid=[]
    # ---- one surface
    def chart(s,P,N,paint,mat,dens=1.,su=None,tv=None,name='',ink=1.,edge=True):
        if su is None: d=np.linalg.norm(np.diff(P,axis=1),axis=2).mean(0);su=np.hstack([0,np.cumsum(np.maximum(d,1e-5))])
        if tv is None: d=np.linalg.norm(np.diff(P,axis=0),axis=2).mean(1);tv=np.hstack([0,np.cumsum(np.maximum(d,1e-5))])
        w=np.linalg.norm(np.diff(P,axis=1),axis=2).sum(1);s.charts.append(dict(P=P,N=N,paint=paint,mat=MAT[mat],dens=dens,su=su,tv=tv,name=name,ink=ink,wid=w,edge=edge));return len(s.charts)-1
    def surf(s,P,paint,W,out=None,mat='cloth',dens=1.,name='',wrap=False,wrapv=False,ink=1.,low=3,N=None,cid=None,uv=None,side=None,edge=None):
        """P[row,col,3]. `out` is a field of outward directions, or a point the surface looks away from."""
        P=np.asarray(P,float);N=gnormal(P,wrap,wrapv) if N is None else N
        if out is not None:
            o=(P-np.asarray(out,float)) if np.ndim(out)<3 else out
            if (N*o).sum()<0: N=-N
        g=np.cross(P[1:,:-1]-P[:-1,:-1],P[:-1,1:]-P[:-1,:-1]);flip=bool((g*N[:-1,:-1]).sum()>0)
        if cid is None: cid=s.chart(P,N,paint,mat,dens,name=name,ink=ink,edge=(not wrap) if edge is None else edge)
        c=s.charts[cid]
        if uv is None: u=c['su']/c['su'][-1];v=c['tv']/c['tv'][-1];uv=np.stack(np.meshgrid(np.interp(np.linspace(0,1,P.shape[1]),np.linspace(0,1,len(u)),u),np.interp(np.linspace(0,1,P.shape[0]),np.linspace(0,1,len(v)),v)),-1)
        w=W(P.reshape(-1,3)) if callable(W) else np.repeat(W[None],P.shape[0]*P.shape[1],0) if np.ndim(W)==1 else W
        s.parts.append(dict(P=P,N=N,W=w,uv=uv,cid=cid,flip=flip,low=low,name=name));return s.parts[-1]
    # ---- cloth and metal: outside, inside and a rolled edge between them
    def sheet(s,P,thick,paint,W,out,mat='cloth',lining=None,lmat=None,dens=1.,ldens=.45,name='',wrap=False,low=3,ink=1.,roll=1.,seam=0.,inner=True,fine=False):
        P=np.asarray(P,float);N=gnormal(P,wrap);o=(P-np.asarray(out,float)) if np.ndim(out)<3 else out
        if (N*o).sum()<0: N=-N
        t=np.broadcast_to(np.asarray(thick,float),P.shape[:2])[...,None]*.5;w=W(P.reshape(-1,3)) if callable(W) else W
        if np.ndim(w)==1: w=np.repeat(w[None],P.shape[0]*P.shape[1],0)
        a=s.surf(P+N*t,paint,w,N,mat,dens,name,wrap,ink=ink,low=low,N=N)
        if inner: # the hidden side makes do with every second row and column
            J,I=P.shape[:2];half=lambda n:np.arange(n) if fine else np.unique(np.round(np.linspace(0,n-1,max(2,(n-1+1)//2+1))).astype(int));jj,ii=half(J),half(I);Q=(P-N*t*1.45)[jj][:,ii];wq=w.reshape(J,I,-1)[jj][:,ii].reshape(len(jj)*len(ii),-1);s.surf(Q,lining or paint,wq,-N[jj][:,ii],lmat or mat,ldens,name+'/in',wrap,ink=ink,low=low,N=-N[jj][:,ii])
        J,I=P.shape[:2];w=w.reshape(J,I,-1);uv=a['uv'];edges=[]
        if wrap: edges=[[(0,i) for i in range(I)],[(J-1,i) for i in range(I-1,-1,-1)]]
        else: edges=[[(0,i) for i in range(I)]+[(j,I-1) for j in range(1,J)]+[(J-1,i) for i in range(I-2,-1,-1)]+[(j,0) for j in range(J-2,-1,-1)]]
        for E in edges:
            j=np.array([e[0] for e in E]);i=np.array([e[1] for e in E]);bv=np.where(j==0,-1,np.where(j==J-1,1,0));bu=np.where(i==0,-1,np.where(i==I-1,1,0))*(0 if wrap else 1)
            pv=P[np.clip(j+(bv<0)*0-(bv>0)*1,0,J-1),i]-P[np.clip(j+(bv<0)*1,0,J-1),i];pu=P[j,np.clip(i-(bu>0)*1,0,I-1)]-P[j,np.clip(i+(bu<0)*1,0,I-1)]
            dv=norm(P[np.clip(j,0,J-1),i]-P[np.clip(j-bv,0,J-1),i])*np.abs(bv)[:,None];du=norm(P[j,i]-P[j,np.clip(i-bu,0,I-1)])*np.abs(bu)[:,None];b=norm(dv+du);n=N[j,i];p=P[j,i];h=t[j,i] if t.shape[1]>1 else t[j,0]
            R=np.stack([p+n*h,p+n*h*.55+b*h*roll,p-n*h*.55+b*h*roll,p-n*h]);RN=np.stack([norm(n+b*.8),norm(b+n*.45),norm(b-n*.45),norm(-n+b*.8)])
            m=4 if inner else 3;R=R[:m];RN=RN[:m];uu=np.repeat(np.clip(uv[j,i],.004,.996)[None],m,0);s.surf(R,None,np.repeat(w[j,i][None],m,0).reshape(-1,len(BONES)),RN,mat,name=name+'/rim',N=RN,cid=a['cid'],uv=uu,low=low)
        return a
    # ---- both sides of the body share one painted rectangle
    def sym(s,fn,*a,**k):
        n=len(s.parts);r=fn(*a,**k);M=np.array([-1.,1,1])
        for p in s.parts[n:]: s.parts.append(dict(p,P=p['P']*M,N=p['N']*M,W=swapw(p['W']),flip=not p['flip'],name=p['name']+'~'))
        return r
    # ---- shapes
    def frames(s,C,up=(0,0,-1)):
        T=norm(np.gradient(C,axis=0));U=np.array(up,float);e=[];x=U-T[0]*(U@T[0]);x=norm(x)
        for t in T: x=norm(x-t*(x@t));e.append(x.copy())
        E1=np.array(e);return E1,np.cross(T,E1),T
    def tube(s,C,r,paint,W,nu=8,mat='cloth',flat=1.,up=(0,0,-1),caps=(0,0),shape=None,twist=0.,**k):
        """a tube along the points C; r per row, `flat` squeezes it, caps close the ends with a dome"""
        C=np.asarray(C,float);m=len(C);r=np.broadcast_to(np.asarray(r,float),(m,)).copy();C,r=supple(C,r) if mat=='hair' and m>4 else (C,r);nu=8 if mat=='hair' and nu in(6,7) else nu;E1,E2,T=s.frames(C,up)
        if caps[0]: C=np.vstack([C[0]-T[0]*r[0]*caps[0],C[0]-T[0]*r[0]*caps[0]*.72,C]);r=np.hstack([r[0]*.02,r[0]*.70,r]);E1=np.vstack([E1[:1],E1[:1],E1]);E2=np.vstack([E2[:1],E2[:1],E2])
        if caps[1]: C=np.vstack([C,C[-1]+T[-1]*r[-1]*caps[1]*.72,C[-1]+T[-1]*r[-1]*caps[1]]);r=np.hstack([r,r[-1]*.70,r[-1]*.02]);E1=np.vstack([E1,E1[-1:],E1[-1:]]);E2=np.vstack([E2,E2[-1:],E2[-1:]])
        a=np.linspace(0,2*np.pi,nu+1);M=len(C);R=r[:,None]*np.ones(nu+1)
        if shape is not None: R=R*shape(np.linspace(0,1,M)[:,None],a[None]+twist*np.linspace(0,1,M)[:,None])
        P=C[:,None]+E1[:,None]*(np.cos(a)[None]*R)[...,None]+E2[:,None]*(np.sin(a)[None]*R*flat)[...,None];P[:,-1]=P[:,0];D=P-C[:,None];return s.surf(P,paint,W,D,mat,wrap=True,**k)
    def dome(s,c,n,r,h,paint,W,mat='metal',nu=8,nv=2,**k):
        """a rivet or a boss"""
        n=norm(np.array(n,float));e=norm(np.cross(n,V(0,1,0) if abs(n[1])<.9 else V(1,0,0)));f=np.cross(n,e);a=np.linspace(0,2*np.pi,nu+1);q=np.linspace(0,np.pi/2,nv+1);P=np.array([[c+(e*math.cos(x)+f*math.sin(x))*r*math.cos(y)+n*h*math.sin(y) for x in a] for y in q]);P[:,-1]=P[:,0];return s.surf(P,paint,W,P*0+n+norm(P-c),mat,wrap=True,low=k.pop('low',1),**k)
    def solid_box(s,c,h,R,paint,W,mat='metal',bev=.25,**k):
        """a bevelled block, one strip around and two lids"""
        c=np.array(c,float);h=np.array(h,float);q=np.array([[1,1-bev],[1,-1+bev],[1-bev,-1],[-1+bev,-1],[-1,-1+bev],[-1,1-bev],[-1+bev,1],[1-bev,1],[1,1-bev]]);Z=[(-1,.0),(-1,1-bev),(-1+bev*.7,1),(1-bev*.7,1),(1,1-bev),(1,.0)];P=np.array([[(c+R@(np.array([x*m*h[0],y*m*h[1],z*h[2]]))) for x,y in q] for z,m in Z]);return s.surf(P,paint,W,c,mat,wrap=True,**k)
    # ---- weights
    def w1(s,**b):
        o=np.zeros(len(BONES))
        for k,v in b.items(): o[IX[k]]=v
        return o
    def hang(s,parent,bone,y0,y1,also=None):
        def f(P):
            t=ss(y0,y1,P[:,1]);o=np.zeros((len(P),len(BONES)));o[:,IX[parent]]=1-t
            if also: b2,ya,yb=also;q=ss(ya,yb,P[:,1]);o[:,IX[bone]]+=t*(1-q);o[:,IX[b2]]+=t*q
            else: o[:,IX[bone]]+=t
            return o
        return f
    # ---- texture
    def layout(s,size,pad=3):
        """a skyline packer; returns the scale in texels per metre"""
        C=s.charts;dim=np.array([[c['su'][-1]*c['dens'],c['tv'][-1]*c['dens']] for c in C]);area=dim.prod(1).sum();k=math.sqrt(size*size*.90/area)
        while True:
            wh=np.maximum(np.ceil(dim*k).astype(int),4)+2*pad;turn=wh[:,1]>wh[:,0]*1.0;WH=np.where(turn[:,None],wh[:,::-1],wh);o=np.argsort(-WH[:,1]*10000-WH[:,0]);sky=[(0,0,size)];pos=np.zeros((len(C),2),int);ok=WH.max()<=size
            for i in o:
                if not ok: break
                w,h=WH[i];best=None
                for a in range(len(sky)):
                    x=sky[a][0]
                    if x+w>size: break
                    y=0;b=a;left=w
                    while left>0: y=max(y,sky[b][1]);left-=sky[b][2] if b>a or True else 0;b+=1
                    if y+h<=size and (best is None or (y+h,x)<best[:2]): best=(y+h,x,y)
                if best is None: ok=False;break
                top,x,y=best;pos[i]=(x,y);new=[]
                for (sx,sy,sw) in sky:
                    e=sx+sw
                    if e<=x or sx>=x+w: new.append((sx,sy,sw));continue
                    if sx<x: new.append((sx,sy,x-sx))
                    if e>x+w: new.append((x+w,sy,e-x-w))
                new.append((x,top,w));new.sort();sky=[]
                for q in new:
                    if sky and sky[-1][1]==q[1]: sky[-1]=(sky[-1][0],q[1],sky[-1][2]+q[2])
                    else: sky.append(q)
            if ok: break
            k*=.975
        for i,c in enumerate(C): c['rect']=(pos[i][0]+pad,pos[i][1]+pad,wh[i][0]-2*pad,wh[i][1]-2*pad,bool(turn[i]))
        s.k=k;s.size=size;return k
    def texels(s,c,r0=0,r1=None):
        x,y,w,h,t=c['rect'];r1=h+6 if r1 is None else r1;u=np.clip((np.arange(-3,w+3)+.5)/w,0,1);v=np.clip((np.arange(-3,h+3)[r0:r1]+.5)/h,0,1);su=c['su']/c['su'][-1];tv=c['tv']/c['tv'][-1];gi=np.interp(u,su,np.arange(len(su)));gj=np.interp(v,tv,np.arange(len(tv)));G=np.stack(np.meshgrid(gj,gi,indexing='ij'));S=lambda A:np.stack([nd.map_coordinates(A[...,k],G,order=1,mode='nearest') for k in range(3)],-1).reshape(-1,3)
        U,Vv=np.meshgrid(u,v);wid=np.interp(gj,np.arange(len(c['wid'])),c['wid'])[:,None]*np.ones(len(u));Lv=c['tv'][-1];e=np.minimum(np.minimum(U,1-U)*wid,np.minimum(Vv,1-Vv)*Lv) if c['edge'] else np.minimum(Vv,1-Vv)*Lv
        return dict(P=S(c['P']),N=norm(S(c['N'])),u=U.ravel(),v=Vv.ravel(),s=(U*c['su'][-1]).ravel(),t=(Vv*Lv).ravel(),x=((U-.5)*wid).ravel(),e=e.ravel(),wid=wid.ravel(),Lu=c['su'][-1],Lv=Lv,shape=(r1-r0,w+6),px=s.k*c['dens'],fig=s.fig)
    def paint(s,size=2048,msize=1024):
        if os.environ.get('FAST'): size,msize=1024,512
        k=s.layout(size);pts=[];rs=np.random.RandomState(1)
        for p in s.parts:
            P=p['P'];pts.append(P.reshape(-1,3))
            for a,b in ((.5,.5),(.25,.75),(.75,.25)): Q=P[:-1]*(1-a)+P[1:]*a;pts.append((Q[:,:-1]*(1-b)+Q[:,1:]*b).reshape(-1,3))
        pts+=s.solid;tree=cKDTree(np.vstack(pts));img=np.zeros((size,size,3),F);msk=np.zeros((size,size,4),F);msk[...,0]=.5;msk[...,3]=1
        import rays;R=rays.bake(s,size//2) if rays.ready() else None # clean contact shadows and a painted volume, traced by Blender
        if R: _unbury(s,R,size//(size//2))
        if R: near,sky=[cv2.resize(cv2.GaussianBlur(R[n],(0,0),b),(size,size),interpolation=cv2.INTER_LINEAR) for n,b in (('near',1.4),('sky',3.0))]
        def lit(i,a_,H,W): # the traced light under the rows of one chart
            x,y,w,h,t=s.charts[i]['rect'];c=lambda A:(A[y-3:y-3+W,x-3+a_:x-3+a_+H].T if t else A[y-3+a_:y-3+a_+H,x-3:x-3+W]);return c(near).ravel(),c(sky).ravel()
        def one(job):
            i,a0,b0=job;c=s.charts[i];x,y,w,h,turn=c['rect'];a_=max(0,a0-8);b_=min(h+6,b0+8);q=s.texels(c,a_,b_);H,W=q['shape'];st=2 if min(H,W)>16 else 1;sub=np.zeros((H,W),bool);sub[::st,::st]=1;ix=np.where(sub.ravel())[0];P=q['P'][ix];N=q['N'][ix];ao=np.zeros(len(ix))
            for r,wt in () if R else ((.018,.40),(.045,.35),(.10,.25)): d,_=tree.query(P+N*r,workers=1,distance_upper_bound=r);ao+=wt*np.clip((r-np.minimum(d,r))/r,0,1)
            ao=cv2.GaussianBlur(ao.reshape(sub[::st,::st].shape).astype(F),(0,0),1.2);ao=cv2.resize(ao,(W,H),interpolation=cv2.INTER_LINEAR).ravel() if st>1 else ao.ravel()
            if R: ao,sk_=lit(i,a_,H,W);ao=.05+.80*ss(.22,1.,ao);q['sky']=sk_
            q['ao']=ao
            r=c['paint'](q) if c['paint'] else fill(H*W,0x808080);r=r if isinstance(r,dict) else dict(rgb=r);col=r['rgb'];gl=(r.get('mat',np.full(H*W,c['mat']))==5)
            ao=ao*r.get('ao',1.)
            # contact shadows are shapes with an edge, one tone, a second one only in the deepest folds
            sk=(r.get('mat',np.full(H*W,c['mat']))==0);tint=np.where(sk[:,None],[.72,.53,.56],[.66,.64,.82]);deep=np.where(sk[:,None],[.52,.34,.38],[.42,.40,.60]);a1=ss(.27,.33,ao)*(~gl);a2=ss(.58,.66,ao)*(~gl);col=col*(1+(tint-1)*a1[:,None]);col=col*(1+(deep/tint-1)*a2[:,None])
            if R and c['name']!='face': # what the open sky leaves, laid down in two flat tones: a cel, not an airbrush
                mt=np.broadcast_to(r.get('mat',np.full(H*W,c['mat'])),(H*W,));g=np.where(sk,ss(.16,.84,sk_),ss(.05,.74,sk_));lo=np.select([sk[:,None],(mt==4)[:,None],(mt==3)[:,None]],[np.array([[.84,.70,.70]]),np.array([[.78,.76,.88]]),np.array([[.78,.78,.90]])],np.array([[.80,.79,.92]]));hi=np.where(sk[:,None],[1.06,1.04,1.02],[1.07,1.06,1.04]);k=(.22*g+.78*ss(.36,.42,g))[:,None];col=np.where(gl[:,None],col,col*(lo+(hi-lo)*k))
            M=np.stack([np.clip(.5+np.broadcast_to(r.get('bias',0.),(H*W,))-.25*ss(.3,.8,ao),0,1),np.broadcast_to(r.get('spec',0.),(H*W,)),r.get('mat',np.full(H*W,c['mat']))/5.,.30+.70*np.broadcast_to(r.get('ink',c['ink']),(H*W,))],1)
            I=np.clip(col,0,1).reshape(H,W,3).astype(F)[a0-a_:b0-a_];M=M.reshape(H,W,4).astype(F)[a0-a_:b0-a_]
            if turn: I=I.transpose(1,0,2);M=M.transpose(1,0,2)
            return job,(I*255+.5).astype(np.uint8),(M*255+.5).astype(np.uint8)
        jobs=[]
        for i,c in enumerate(s.charts): x,y,w,h,t=c['rect'];n=max(1,round((w+6)*(h+6)/220000));e=np.linspace(0,h+6,n+1).astype(int);jobs+=[(i,int(p),int(q)) for p,q in zip(e[:-1],e[1:])]
        jobs.sort(key=lambda j:-(j[2]-j[1])*s.charts[j[0]]['rect'][2])
        for (i,a0,b0),I,M in _spread(one,jobs):
            x,y,w,h,t=s.charts[i]['rect'];hh,ww=I.shape[:2];xx,yy=(x-3+a0,y-3) if t else (x-3,y-3+a0);img[yy:yy+hh,xx:xx+ww]=I/255.;msk[yy:yy+hh,xx:xx+ww]=M/255.
        s.img=img;f=size//msize;s.msk=cv2.resize(msk,(msize,msize),interpolation=cv2.INTER_AREA);s.msk[...,2]=msk[f//2::f,f//2::f,2]
    def atlas(s,cid,uv):
        x,y,w,h,t=s.charts[cid]['rect'];a=uv[...,0]*w;b=uv[...,1]*h
        if t: a,b=b,a
        return np.stack([(x+a)/s.size,(y+b)/s.size],-1)
    # ---- file
    def save(s,path,name,q=84):
        Vs=[];Us=[];Ns=[];Ws=[];G=[];o=0
        for p in s.parts: J,I=p['P'].shape[:2];Vs.append(p['P'].reshape(-1,3)-V(p.get('off',0.),0,0));Ns.append(_calm(p,s.charts[p['cid']]['mat']).reshape(-1,3));Us.append(s.atlas(p['cid'],p['uv']).reshape(-1,2));Ws.append(p['W']);G.append([I,J,int(p['flip']),p['low']]);o+=I*J
        v=np.vstack(Vs);n=np.vstack(Ns);uv=np.vstack(Us);W=np.vstack(Ws);assert len(v)<65536,len(v);sc=float(np.abs(v).max()/32000);top=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,top,1);w/=w.sum(1,keepdims=True)+1e-12;wi=np.floor(w*255).astype(int);wi[:,0]+=255-wi.sum(1);top[wi==0]=0
        raw=[np.round(v/sc).astype('<i2').tobytes(),np.round(np.clip(uv,0,1)*65535).astype('<u2').tobytes(),np.round(np.clip(n,-1,1)*127).astype('i1').tobytes(),top.astype('u1').tobytes(),wi.astype('u1').tobytes()];tr=sum((g[0]-1)*(g[1]-1)*2 for g in G)
        d=dict(v=3,nv=len(v),scale=sc,bones=BONES,joints={k:[round(float(x),4) for x in p] for k,p in s.J.items()},place={k:[p[0],[round(float(x),4) for x in p[1]],round(float(p[2]),4) if len(p)>2 else 0] for k,p in s.place.items()},grids=G,height=round(float(v[:,1].max()),3));d.update(s.meta)
        if s.face:
            f=s.face;fs=float(np.abs(f['v']).max()/32000);ms=max(float(np.abs(m).max()) for m in f['morphs'].values())/127;d['face']=dict(nv=len(f['v']),nt=len(f['f']),scale=fs,mscale=ms,at=[round(float(x),4) for x in f['at']],morphs=list(f['morphs']),eye=[round(float(x),5) for x in np.hstack([s.atlas(f['eye'],np.array([[.5,.5]]))[0],np.array(s.charts[f['eye']]['rect'][2:4])/2/s.size])],iris=f['iris'])
            raw+=[np.round(f['v']/fs).astype('<i2').tobytes(),np.round(np.clip(f['uv'],0,1)*65535).astype('<u2').tobytes(),np.round(f['n']*127).astype('i1').tobytes(),f['f'].astype('<u2').tobytes()]+[np.round(m/ms).astype('i1').tobytes() for m in f['morphs'].values()];tr+=len(f['f'])
        b=b''.join(raw);d['data']=base64.b64encode(b).decode();e=lambda im,o:'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',im,o)[1].tobytes()).decode()
        im=(np.clip(s.img,0,1)*255+.5).astype(np.uint8);mk=(np.clip(s.msk,0,1)*255+.5).astype(np.uint8);mk[...,0]&=0xF8;mk[...,1]&=0xF8;mk[...,3]=mk[...,3]&0xF0|8;d['tex']=e(im[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,q]);d['mask']=e(cv2.cvtColor(mk,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_WEBP_QUALITY,101])
        open(path,'w').write(f'/* {name}: modelled and painted by tools/forge3d (format 3). */\n(window.KarukeraModels=window.KarukeraModels||{{}}).{name}='+json.dumps(d,separators=(',',':'))+';\n');return dict(vertices=len(v)+(len(s.face['v']) if s.face else 0),triangles=tr,kb=os.path.getsize(path)//1024,geo=len(b)*4//3//1024,tex=len(d['tex'])//1024,mask=len(d['mask'])//1024,charts=len(s.charts),px=round(s.k))
