"""The living head: one welded face with real eyelids, lips and nose, layered eyes, brows and lashes as their own strips, teeth and tongue,
and the morph targets the game blends into expressions. Everything is measured in head units (1 unit = head size) around the head centre."""
from mesh import *
from scipy.spatial import Delaunay
from scipy.interpolate import PchipInterpolator
class Path:
    def __init__(s,P): s.a=np.asarray(P,float);s.b=np.roll(s.a,-1,0)
    def contains_points(s,q):
        q=np.asarray(q,float);x,y=q[:,0][:,None],q[:,1][:,None];a,b=s.a[None],s.b[None];c=(a[...,1]>y)!=(b[...,1]>y);xx=a[...,0]+(y-a[...,1])*(b[...,0]-a[...,0])/np.where(b[...,1]==a[...,1],1e-12,b[...,1]-a[...,1]);return ((c&(x<xx)).sum(1)%2)==1
R0=.10;YA,YB=-.070,.060
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
DEF=dict(ex=.0425,ey=.0065,ew=.0215,eh=(.0088,.0072),tilt=.0045,inner=-.0040,peak=.40,iris=.0092,lash=.0032,wing=.0050,   # eyes
 brow=(.0150,.0125,.0440,.0335,.0690,.0265),browh=.0084,nose=(.0105,.0125),bridge=.0088,mouth=(-.0700,.0235),frown=.0022,lips=(.0016,.0024),jaw=.080,chin=.024,cheek=1.,slim=.93,fem=False)
EY0=DEF['ey'];HW=.0350 # the height the recipes were measured at; half the width of the eyeball's sheet
def style(o):
    """the drawn proportions of the cast: long, narrow, slanted eyes with a point at both corners, a short small nose, the mouth close under it. The recipes keep describing character, this keeps the family look"""
    o=dict(DEF,**o)
    if o.get('styled'): return o
    f=o['fem'];k=o['heavy']=0. if f else float(np.clip((o['jaw']-.0745)/.0115,0,1));m=lambda a,b:a+(b-a)*k;d=-.0118 if f else m(-.0106,-.0080);up,lo=o['eh'];b=o['brow'];r=.0058 if f else m(.0040,.0020);v=.0012 if f else m(.0020,.0012)
    ew=o['ew']*(1.20 if f else m(1.17,1.10));sock=(max(.0438,ew+.0172),ew,up*(1.60 if f else m(1.50,1.22))+.0006) # the hollow of the skull stays as wide as it was: the light traced on it stays good
    ew=o['ew']*(1.19 if f else m(1.25,1.22));up,lo=up*(1.00 if f else m(1.00,.98)),lo*(.86 if f else m(.80,.76));slant=.0062 if f else m(.0056,.0040)
    o.update(styled=True,ey=EY0+d,ew=ew,ex=max(.0422,ew+.0156),eh=(up,lo),sock=sock,tilt=o['tilt']+slant,inner=o['inner']-.0016,look=.0030 if f else m(.0028,.0022),iris=o['iris']*(1.42 if f else m(1.30,1.16)),lash=o['lash']*(1.55 if f else m(1.62,1.45)),wing=o['wing']*(1.55 if f else m(1.25,.90)),
     brow=(b[0],b[1]+d+r-v,b[2]+.002,b[3]+d+r+.0016,b[4]+.0035,b[5]+d+r+v),browh=o['browh']*(.92 if f else .94),nose=(o['nose'][0]*(.62 if f else m(.70,.90)),o['nose'][1]*(.66 if f else m(.74,.92))),bridge=o['bridge']*(.66 if f else m(.74,.90)),
     lips=(o['lips'][0]*(.45 if f else .30),o['lips'][1]*(.45 if f else .30)),mouth=(o['mouth'][0]+.0014,o['mouth'][1]*(.88 if f else m(.94,1.))))
    return o
class Visage:
    def __init__(s,**o):
        s.o=style(o);o=s.o;f=o['fem'];H=Prims();e=H.ell;k_=o['heavy'];m=lambda a,b:a+(b-a)*k_;dy=o['ey']-EY0;ch=o['chin']*(.56 if f else m(.60,.95))
        e((0,.035,.018),(.094,.103,.112),k=0);e((0,-.011 if f else -.018,-.034),(o['jaw']*(.87 if f else m(.90,.99)),.068 if f else m(.072,.092),.080),k=.026)
        cy,cr=(-.1025,.0122) if f else (m(-.1040,-.106),m(.0138,.0225));H.cone((-ch,cy,-.0755 if f else m(-.0735,-.070)),(ch,cy,-.0755 if f else m(-.0735,-.070)),cr,cr,k=.028 if f else m(.030,.050))
        for x in (-1,1):
            H.cone((x*(.064 if f else m(.0685,.0745)),-.024,.0),(x*(ch+(.001 if f else m(.003,.011))),-.090 if f else m(-.094,-.096),-.056),.015 if f else m(.016,.021),.0100 if f else m(.0118,.018),k=.028 if f else m(.029,.040));e((x*(.049 if f else .052),-.022+dy*.6,-.078),((.028,.026*o['cheek'],.023) if f else (.030,.024*o['cheek'],.024)),k=.034)
            H.cone((x*(.045 if f else m(.0475,.050)),-.036,-.064),(x*(.0150 if f else m(.0185,.030)),-.080,-.074),.0245 if f else m(.0205,.0235),.0130 if f else m(.0125,.019),k=.024) # the cheek runs down to the chin in one line
            H.cone((x*.018,.026+dy*.7,-.1010),(x*.058,.030+dy*.7,-.0830),.0105*(1 if not f else .9),.0085,k=.022) # brow ridge
        H.cone((0,.018+dy,m(-.1062,-.1080)),(0,-.0345,m(-.1212,-.1235)),o['bridge'],o['bridge']*1.14,k=.014);e((0,-.0395,m(-.1230,-.1245)),(o['nose'][0],m(.0072,.0082),m(.0096,.0105)),k=.010)
        for x in (-1,1): e((x*o['nose'][1],-.0425,-.1120),(m(.0060,.0072),m(.0056,.0066),.0095),k=.009)
        e((0,-.066,-.1005),(.027,.017,.0115),k=.020);e((0,cy-.002,-.0905),(.014,.0115,.0115) if f else (.019,.014,.0125),k=.018)
        S=Prims()
        for x in (-1,1): S.ell((x*o['sock'][0],o['ey']+.0022,-.1190),(o['sock'][1]+.0072,o['sock'][2]+.0078,.0232),k=0)
        s.H=H;s.sock=S;s.base=lambda P:smax(H(P),-S(P),.012);s.contours();s.solve()
    # ---- from the unrolled plane (X around the head, Y up) to the surface
    def ray(s,q):
        X,Y=q[...,0],q[...,1];t=X/R0;y0=np.clip(Y,YA,YB);el=(Y-y0)/R0;c=np.cos(el);return np.stack([0*X,y0,0*X],-1),np.stack([np.sin(t)*c,np.sin(el),-np.cos(t)*c],-1)
    def surf0(s,q): O,D=s.ray(np.asarray(q,float));return cast(s.base,O,D,.22,0.,.01)
    def normal0(s,P,e=.004):
        sh=P.shape;P=P.reshape(-1,3);N=np.stack([s.base(P+V(*(e*(np.arange(3)==i))))-s.base(P-V(*(e*(np.arange(3)==i)))) for i in range(3)],1);return norm(N).reshape(sh)
    def unroll(s,xy): # frontal drawing coordinates -> plane
        xy=np.asarray(xy,float);q=np.stack([R0*np.arcsin(np.clip(xy[...,0]/.115,-.99,.99)),xy[...,1]],-1)
        for _ in range(14): p=s.surf0(q);q=q+(xy-p[...,:2])*[1.05,1.]
        return q
    def contours(s):
        o=s.o;n=17;t=np.linspace(0,1,n);w=o['ew'];x=o['ex']-w+2*w*t;base=o['inner']+(o['tilt']-o['inner'])*t;pk=o['peak'];X_=lambda P:PchipInterpolator(*np.array(P).T)(t)
        # drawn with a ruler and only then softened: the lid climbs fast, runs almost straight and drops into the outer corner; below, one long line hangs from that corner
        k=pk-.40;up=base+(o['eh'][0]+.001)*X_([(0,0),(.09,.36),(.24+k,.80),(.42+k,1.),(.66+k*.5,.90),(.86,.56),(1,0)]);lo=base-(o['eh'][1]-.001)*X_([(0,0),(.10,.20),(.30,.62),(.52,.94),(.70,1.),(.87,.66),(1,0)]);y=o['ey']
        s.upl=np.stack([x,up+y],1);s.lol=np.stack([x,lo+y],1);s.eye=np.vstack([s.upl,s.lol[-2:0:-1]]);s.ne=n
        my,mw=o['mouth'];m=17;u=np.linspace(-1,1,m);s.ml=lambda a:my-o['frown']*(np.abs(a)/mw)**1.6+.0010*np.exp(-(a/.006)**2)*-1;s.gap=lambda a:.0034*np.clip(1-(a/mw)**2,0,1)**.6
        s.mu=np.stack([u*mw,s.ml(u*mw)+s.gap(u*mw)],1);s.md=np.stack([u*mw,s.ml(u*mw)-s.gap(u*mw)],1);s.mouth=np.vstack([s.mu,s.md[-2:0:-1]]);s.nm=m
    @staticmethod
    def rings(C,ds,squash=1.):
        out=[C]
        d=np.roll(C,-1,0)-np.roll(C,1,0);n=norm(np.stack([d[:,1],-d[:,0]],1));c=C.mean(0)
        if ((C-c)*n).sum()<0: n=-n
        for r in ds: q=C+n*r*[1,squash];out.append(q)
        return out
    def solve(s):
        """vertices of the skin on the plane, welded loops around eyes and mouth, a graded net between them"""
        E=s.rings(s.eye,(.0016,.0046,.0088,.0140));M=s.rings(s.mouth,(.0022,.0050,.0082,.0130));pts=[];tag=[]
        Eu=[s.unroll(r) for r in E];Mu=[s.unroll(r) for r in M]
        for k,r in enumerate(Eu): pts.append(r);tag+=[(1,k,i) for i in range(len(r))]
        for k,r in enumerate(Mu): pts.append(r[r[:,0]>=-1e-6]*[1,1]);tag+=[(2,k,i) for i in np.where(r[:,0]>=-1e-6)[0]]
        fixed=np.vstack(pts);fixed[np.abs(fixed[:,0])<1e-5,0]=0
        cand=[];rows=np.arange(-.165,.139,.0056)
        for j,y in enumerate(rows):
            st=.0062;xs=np.arange(0,.205,st)+(st/2 if j%2 else 0);cand+=[(x,y) for x in xs]
            if j%2: cand.append((0,y))
        cand=np.array(cand);x,y=cand.T;near=(x<.075)&(y>-.135)&(y<.050);nose=(x<.024)&(y>-.056)&(y<.02)
        r=np.where(nose,.0050,np.where(near,.0074,np.where(x<.12,.0125,.018)));order=np.argsort(np.where(nose,0,np.where(near,1,2))+x*.1);keep=[];tr=cKDTree(fixed);dfix=tr.query(cand)[0];ex=[];pe=Path(Eu[-1]);pm=Path(Mu[-1])
        inside=pe.contains_points(cand)|pm.contains_points(cand)
        for i in order:
            if inside[i] or dfix[i]<r[i]*.62: continue
            if ex and np.min(np.hypot(*(np.array(ex)-cand[i]).T))<r[i]*.93: continue
            ex.append(cand[i]);keep.append(i)
        half=np.vstack([fixed,cand[keep]]);htag=tag+[(0,0,0)]*len(keep);on=np.abs(half[:,0])<1e-9;s.nh=len(half);oth=np.where(~on)[0];Q=np.vstack([half,half[oth]*[-1,1]]);s.side=np.hstack([np.ones(len(half)),-np.ones(len(oth))]);s.tag=np.array(htag+[htag[i] for i in oth]);s.mir=np.arange(len(half));
        T=Delaunay(half).simplices;c=half[T].mean(1);bad=Path(Eu[0]).contains_points(c)|Path(Mu[0]).contains_points(c);T=T[~bad]
        # keep only sound triangles, then mirror them
        a=half[T];e1=a[:,1]-a[:,0];e2=a[:,2]-a[:,0];ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0];T=T[np.abs(ar)>1e-8];mp=np.arange(len(half));mp[oth]=len(half)+np.arange(len(oth));s.Q=Q;s.T=np.vstack([T,mp[T]]);s.mp=mp;s.Eu=Eu;s.Mu=Mu
        z=s.surf0(s.unroll(s.rings(s.eye,(.0016,))[1]));A=np.stack([np.ones(len(z)),z[:,0],z[:,1],z[:,0]**2],1);s.fit=np.linalg.lstsq(A,z[:,2],rcond=None)[0]
    def eyez(s,x,y): # the visible ball, just behind the lids
        x=np.abs(x);a=s.fit;c=s.o['ex'];return a[0]+a[1]*x+a[2]*y+a[3]*x*x+.0026-.0026*np.exp(-(((x-c)/.016)**2+((y-s.o['ey'])/.014)**2))
    # ---- expression fields. q on the plane, xy the drawing position, tag = (loop kind, loop, index)
    def pose(s,Q,tag,m=None,lift=0.,a=1.,push=None):
        """positions of points on the plane for one morph target (None = at rest); lift = height above the skin"""
        P0=s._rest(Q);x=np.abs(P0[:,0]);y=P0[:,1];sg=np.sign(P0[:,0]);o=s.o;d=np.zeros_like(P0);q=Q.copy();E=tag[:,0]==1;K=tag[:,1];I=tag[:,2];n=s.ne;ex,ey=o['ex'],o['ey'];my,mw=o['mouth']
        lid=np.zeros(len(Q))
        if m in('blink','squint','wide'):
            up=E&(I<n);t=np.where(I<n,I/(n-1),1-(I-n+1)/(n-1));xl=np.interp(t,np.linspace(0,1,n),s.upl[:,0]);yu=np.interp(t,np.linspace(0,1,n),s.upl[:,1]);yl=np.interp(t,np.linspace(0,1,n),s.lol[:,1]);f=np.where(E,np.array([1,.94,.62,.26,.07,0])[np.clip(K,0,5)],0)
            shut=yl+(yu-yl)*.16-.0012*np.sin(np.pi*t);tu,tl={'blink':(1.,.20),'squint':(.40,.34),'wide':(-.30,-.16)}[m];g=yu-yl
            dy=np.where(up,-(yu-shut)*tu,g*.9*tl)*f*(np.sin(np.pi*np.clip(t,.0,1.))>1e-6);q[:,1]+=dy;lid=f*(np.abs(dy)>1e-6)
            near=~E&(np.abs(x-ex)<.034)&(np.abs(y-ey-.017)<.014);q[near,1]+=-(tu if m!='wide' else tu*.7)*.0010
        if m in('brow_down','brow_up'):
            w=np.exp(-((x-.030)/.026)**2)*np.exp(-((y-ey-.018)/.0135)**2);inn=ss(.058,.012,x)
            if m=='brow_down': q[:,1]-=w*(.0062*inn+.0015);q[:,0]-=sg*w*inn*.0030;lid=lid+w*inn*.25
            else: q[:,1]+=w*(.0088*inn-.0016)
        P=s._rest(q) if m else P0
        if m in('jaw','grit','smile','sad'):
            ax=np.maximum(np.abs(P0[:,0])-mw,0);eps=.0004+.34*ax;line=s.ml(np.clip(P0[:,0],-mw,mw))+.62*ax;wj=ss(line+eps,line-eps,y);loop=tag[:,0]==2;nm=s.nm;top=loop&(I<nm);cor=np.exp(-((x-mw)/.011)**2-((y-(my-o['frown']))/.013)**2);cheek=np.exp(-((x-.046)/.022)**2-((y+.034)/.022)**2)
            wj=np.where(loop&(K<=2),np.where(top,0,1.)*(1-np.clip(np.abs(P0[:,0])/mw,0,1)**6)+.42*np.clip(np.abs(P0[:,0])/mw,0,1)**6,wj)*ss(.13,.085,x)
            near=np.exp(-((y-my)/.017)**2)*np.exp(-(x/(mw*1.05))**4)
            if m=='jaw':
                al=.235;c=V(0,-.022,.012);r=P0-c;ca,sa=math.cos(al),math.sin(al);R=np.stack([r[:,0]*(1-.05*wj),r[:,1]*ca+r[:,2]*sa,-r[:,1]*sa+r[:,2]*ca],1)+c;d+=(R-P0)*wj[:,None];d[:,0]-=sg*cor*.0035;d[:,1]+=near*(1-wj)*.0030;d[:,1]-=cheek*.002
            if m=='grit': d[:,0]+=sg*cor*.0062;d[:,1]+=near*(1-wj)*.0044+cor*.0010+cheek*.0030;d[:,1]-=near*wj*.0056;d[:,2]-=cheek*.0018
            if m=='smile': d[:,0]+=sg*cor*.0062;d[:,1]+=cor*.0088+cheek*.0036+near*(1-wj)*.0010;d[:,2]+=cor*.0022;d[:,2]-=cheek*.0026
            if m=='sad': d[:,1]-=cor*.0058;d[:,0]-=sg*cor*.0010;d[:,1]+=near*.0010
        P=P+d;N=s._nrm(P0 if m in(None,'jaw','grit','smile','sad') else P);L=np.broadcast_to(lift,(len(P),));P=P+N*(L+(0 if push is None else push))[:,None]
        # lids ride over the ball
        if lid.any() or E.any():
            w=np.where(E&(K<=2),np.array([1,1,.55])[np.clip(K,0,2)],0);z=s.eyez(P[:,0],P[:,1])-.0016-np.where(K==1,.0008,0)-L;P[:,2]=np.where(w>0,np.minimum(P[:,2],z*w+P[:,2]*(1-w)),P[:,2])
        return P
    def _rest(s,q):
        """the relaxed face: the lens cut for the mouth is pressed shut, the lips are given their volume"""
        xy=s.surf0(q);x,y=xy[:,0],xy[:,1];my,mw=s.o['mouth'];l=s.ml(np.clip(x,-mw,mw));g=s.gap(np.clip(x,-mw,mw));dy=y-l;w=np.where(np.abs(x)<mw*1.05,np.clip(1-(np.abs(dy)-g)/.012,0,1),0);w=np.where(np.abs(dy)<=g+1e-7,1,w);q2=q.copy();q2[:,1]-=np.sign(dy)*np.minimum(g,np.abs(dy))*w*1.
        P=s.surf0(q2);d2=P[:,1]-l;e=np.clip(1-(x/(mw*1.02))**2,0,1)**.7;up,lo=s.o['lips'];b=np.where(d2>=0,up*np.exp(-((d2-.0036)/.0026)**2)+.0004*np.exp(-((d2-.0072)/.0016)**2),lo*np.exp(-((-d2-.0044)/.0034)**2)-.0014*np.exp(-((-d2-.0125)/.0040)**2));tuck=-.0010*np.exp(-(d2/.0010)**2)*e;return P+s._nrm(P)*(b*e+tuck)[:,None]
    def _nrm(s,P): return s.normal0(P)
    MORPHS=('blink','squint','wide','brow_down','brow_up','jaw','grit','smile','sad')
    # ---- build
    def build(s,K,paint,hair=0x1b1518,teeth=0xf1e9dc,iris=0x7a4326,facedens=2.7):
        """adds the head to a Forge3 model; K.fig gives size and place"""
        h=K.fig.hs;c=K.fig.hc;at=K.place['head'][1] if 'head' in K.place else V(0,K.J['neck'][1]+.07,0);Vv=[];Un=[];Nn=[];Ff=[];Mm={m:[] for m in s.MORPHS};off=[0]
        X=np.linspace(-.205,.205,150);Y=np.linspace(-.168,.142,120);G=np.stack(np.meshgrid(X,Y),-1).reshape(-1,2);PG=s._rest(G);NG=s.normal0(PG,.006);sh=(120,150);s.pg=PG;my,mw=s.o['mouth'];mx=np.linspace(-mw*1.7,mw*1.7,400);myy=np.linspace(my-.020,my+.020,240);s.mg=(-mw*1.7,my-.020,s._rest(np.stack(np.meshgrid(mx,myy),-1).reshape(-1,2)).reshape(240,400,3))
        hv=V(h*s.o['slim'],h,h);cid=K.chart((PG*hv+c).reshape(sh+(3,)),NG.reshape(sh+(3,)),lambda q:paint(s,q),'skin',facedens,name='face',edge=False,ink=.35);ch_=K.charts[cid];ch_['su'],ch_['tv']=[np.linspace(0,ch_[k][-1],len(ch_[k])) for k in ('su','tv')];uv0=lambda Q:np.stack([(Q[:,0]+.205)/.41,(Q[:,1]+.168)/.31],1)
        def add(P,U,N,F,morph,ci):
            Vv.append(P);Un.append((ci,U));Nn.append(N);Ff.append(np.asarray(F)+off[0]);off[0]+=len(P)
            for m in s.MORPHS: q=morph(m);Mm[m].append(np.zeros_like(P) if q is None else q-P)
        def soft(P,k=.97 if s.o['fem'] else .94): # one clean shadow: the face is lit like a simple egg, the nose and jaw keep a little of their own shape
            g=s.normal0(P,.010);e=norm((P-V(0,-.010,.030))/np.array([.100,.150,.135])**2);e=norm(e*[1.,.62,1.]);k=k*ss(-.124,-.112,P[:,1]);return norm(e*k[:,None]+g*(1-k[:,None]))
        rest=s.pose(s.Q,s.tag);T=s.T.copy();a=rest[T];fl=(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])*s.normal0(a.mean(1))).sum(1)<0;T[fl]=T[fl][:,::-1];add(rest,uv0(s.Q),soft(rest),T,lambda m:s.pose(s.Q,s.tag,m),cid)
        # the inner edge of the lids
        n=len(s.eye)
        for sg in (1,-1):
            Q=s.Eu[0]*[sg,1];tg=np.array([(1,0,i) for i in range(n)]);A=lambda m:s.pose(Q,tg,m)
            def B(m,A=A): p=A(m);z=p.copy();z[:,2]=s.eyez(p[:,0],p[:,1])+.0012;return z
            R=lambda m:np.vstack([A(m),B(m)]);p=R(None);F_=[]
            for i in range(n): j=(i+1)%n;F_+=[(i,j,n+i),(j,n+j,n+i)] if sg>0 else [(j,i,n+i),(n+j,j,n+i)]
            up=np.array([(i,j) for i,j in enumerate([1]*s.ne+[0]*(n-s.ne))]);N_=np.repeat(V(0,0,-1)[None],2*n,0);U=uv0(np.vstack([Q,Q]));s._fix(p,F_,N_);add(p,U,N_,F_,lambda m:R(m),cid)
        # the ball: a shallow dish, its iris is drawn by the shader
        hw=HW;o_=s.o;nc=13;u=np.linspace(0,1,nc);r_=np.linspace(0,1,s.ne);X0=np.interp(u,r_,s.upl[:,0])-o_['ex'];X0=X0*(1+.0003/o_['ew']);yu=np.interp(u,r_,s.upl[:,1])-o_['ey'];yl=np.interp(u,r_,s.lol[:,1])-o_['ey'];sp=np.sin(np.pi*u)**.6;y1=yu+(o_['eh'][0]*.32+.0014)*sp;y0=yl-.0022*sp;v=np.linspace(0,1,7)[:,None]
        ec=K.chart(np.stack(list(np.meshgrid(np.linspace(0,.05*h*1.6,5),np.linspace(0,.05*h*1.6,5)))+[np.zeros((5,5))],-1),np.zeros((5,5,3))+V(0,0,-1),lambda q:dict(rgb=fill(len(q['P']),0xf2ece6),mat=np.full(len(q['P']),5),ink=0.),'glow',1.,name='eye',ink=0.)
        for sg in (1,-1):
            gx=np.broadcast_to(X0,(7,nc))/hw;gy=(y0+(y1-y0)*v)/hw;x=sg*(o_['ex']+gx*hw);y=o_['ey']+gy*hw;p=np.stack([x,y,s.eyez(x,y)+.0022*np.maximum(ss(0,.003,y-o_['ey']-yu),ss(0,.002,yl-y+o_['ey']))],-1).reshape(-1,3);U=np.stack([.5+sg*(gx+.0012/HW)*.5,.5+(gy-o_['look']/HW)*.5],-1).reshape(-1,2);F_=[f for j in range(6) for i in range(nc-1) for f in ((j*nc+i,j*nc+i+1,j*nc+nc+i),(j*nc+i+1,j*nc+nc+1+i,j*nc+nc+i))];F_=[f for f in F_ if np.linalg.norm(np.cross(p[f[1]]-p[f[0]],p[f[2]]-p[f[0]]))>2e-9];N_=np.repeat(V(0,0,-1)[None],len(p),0);s._fix(p,F_,N_);add(p,U,N_,F_,lambda m,p=p:p+V(0,0,{'blink':.0062,'squint':.0016}.get(m,0)),ec) # the ball sinks a little so a closed lid always covers it
        ink=K.chart(*s._swatch(.02),lambda q:dict(rgb=fill(len(q['P']),0x140d10),ink=0.),'hair',1.,name='lash',ink=0.)
        # lashes: one stroke of a brush over the upper lid, thin at the nose, heavy outside, drawn out into a point beyond both corners; below, a line that only grows towards the outer corner
        o=s.o;t=np.linspace(0,1,s.ne);wg=o['wing'];fem=o['fem']
        def tri(p,F_): F=np.array(F_);a=p[F];return [tuple(x) for x in F[np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)>2e-9]]
        def spot(sg,k,dx,dy,m,lift): q=s.Eu[0][k]+[dx,dy];return s.pose(np.array([[sg*q[0],q[1]]]),np.zeros((1,3),int),m,lift)[0]
        for sg in (1,-1):
            th_=o['lash']*(.30+.70*ss(0,.50,t))*(1+.40*ss(.45,.90,t))
            rim=np.array([(1,0,i) for i in range(s.ne)]);bare=np.zeros((s.ne,3),int);B0=s.pose(s.Eu[0][:s.ne]*[sg,1],rim,None,.0006);on=lambda dx,dy,l:s.pose((s.Eu[0][:s.ne]+np.stack([dx+0*t,dy+0*t],1))*[sg,1],bare,None,l);T0=on(wg*.30*ss(.78,1,t)**2,th_,.0012);M0=on(0*t,th_*.5,.0026);T0[:,2]=np.minimum(T0[:,2],B0[:,2]-.0010);M0[:,2]=np.minimum(M0[:,2],B0[:,2]-.0020)
            def L(m,sg=sg):
                base=s.pose(s.Eu[0][:s.ne]*[sg,1],np.array([(1,0,i) for i in range(s.ne)]),m,.0006);go=base-B0;e=base+V(0,-.0007,-.0004);tip=T0+go;midp=M0+go
                a=spot(sg,0,-.0030,-.0019,None,.0008);z=spot(sg,s.ne-1,wg*1.40,wg*.80,None,.0016);R=[np.vstack([a[None],q,z[None]]) for q in (e,midp,tip)]
                return np.vstack(R)
            p=L(None);m_=s.ne+2;F_=[(r*m_+i,r*m_+i+1,r*m_+m_+i) for r in range(2) for i in range(m_-1)]+[(r*m_+i+1,r*m_+m_+i+1,r*m_+m_+i) for r in range(2) for i in range(m_-1)];F_=tri(p,F_);N_=np.repeat(V(0,0,-1)[None],len(p),0);s._fix(p,F_,N_);add(p,np.full((len(p),2),.5),N_,F_,L,ink)
            def Lo(m,sg=sg):
                k=np.arange(3 if not fem else 5,s.ne);i=(len(s.eye)-k)%len(s.eye);i[k==s.ne-1]=s.ne-1;base=s.pose(s.Eu[0][i]*[sg,1],np.array([(1,0,j) for j in i]),m,.0005);u=np.linspace(0,1,len(i));w=((.0004+.0016*u**1.6) if fem else (.0006+.0021*u**1.4))[:,None];z=spot(sg,s.ne-1,wg*.70,wg*.10,None,.0010)[None];return np.vstack([base+V(0,.0003,0),z,base+w*V(0,-1,0)+V(0,0,-.0003),z])
            p=Lo(None);m_=len(p)//2;F_=tri(p,[(i,i+1,m_+i) for i in range(m_-1)]+[(i+1,m_+i+1,m_+i) for i in range(m_-1)]);N_=np.repeat(V(0,0,-1)[None],2*m_,0);s._fix(p,F_,N_);add(p,np.full((2*m_,2),.5),N_,F_,Lo,ink)
        # the line of the mouth is a pen stroke of its own; when the mouth opens it runs around it
        nm=s.nm
        for up in (1,0):
            i=np.arange(nm) if up else np.r_[0,np.arange(len(s.mouth)-1,nm-1,-1),nm-1];Q=s.Mu[0][i];tg=np.array([(2,0,j) for j in i]);u=np.linspace(-1,1,nm);w=(.00078+.00042*np.exp(-(u/.34)**2)+.00050*np.exp(-((np.abs(u)-.93)/.10)**2)) if up else np.full(nm,.00062)*np.clip(1.25-np.abs(u),.2,1)
            def Ml(m,Q=Q,tg=tg,w=w): b=s.pose(Q,tg,m,.0011);return np.vstack([b+w[:,None]*V(0,1,0),b-w[:,None]*V(0,1,0)])
            p=Ml(None);F_=[(j,j+1,nm+j) for j in range(nm-1)]+[(j+1,nm+j+1,nm+j) for j in range(nm-1)];N_=np.repeat(V(0,0,-1)[None],2*nm,0);s._fix(p,F_,N_);add(p,np.full((2*nm,2),.5),N_,F_,Ml,ink)
        # brows: thick, tapered, a little proud of the skin
        if o['browh']>0:
            b=o['brow'];cv=curve([(b[0],b[1],0),((b[0]+b[2])/2,(b[1]+b[3])/2+.0010,0),(b[2],b[3],0),(b[4],b[5],0)],11)[:,:2];hh=o['browh']*np.interp(np.linspace(0,1,12),[0,.10,.45,.75,1],[.50,1.,.94,.52,.02]);d=np.gradient(cv,axis=0);nn=norm(np.stack([-d[:,1],d[:,0]],1));rows=np.array([-.5,-.42,.0,.42,.5]);lift=np.array([-.0008,.0020,.0032,.0022,-.0008])
            def bp(q):
                P=q['P'];u,v=q['u'],q['v'];k=fill(len(P),hair);return dict(rgb=k,ink=0.)
            bc=K.chart(np.stack(list(np.meshgrid(np.linspace(0,.060*h,12),np.linspace(0,.010*h,5)))+[np.zeros((5,12))],-1),np.zeros((5,12,3))+V(0,0,-1),bp,'hair',1.6,name='brow',ink=0.)
            for sg in (1,-1):
                pts=(cv[None]+nn[None]*hh[None,:,None]*rows[:,None,None]).reshape(-1,2);Q=s.unroll(pts)*[sg,1];tg=np.zeros((len(Q),3),int);lf=np.repeat(lift,12)*np.tile(np.interp(np.linspace(0,1,12),[0,.1,.8,1],[.6,1,.8,.3]),5);Bp=lambda m,Q=Q:s.pose(Q,tg,m,lf);p=Bp(None);F_=[(r*12+i,r*12+i+1,r*12+12+i) for r in range(4) for i in range(11)]+[(r*12+i+1,r*12+13+i,r*12+12+i) for r in range(4) for i in range(11)];N_=soft(p,.9);s._fix(p,F_,N_);U=np.stack(np.meshgrid(np.linspace(0,1,12),np.linspace(0,1,5)),-1).reshape(-1,2);add(p,U,N_,F_,Bp,bc)
        # inside the mouth
        dark=K.chart(*s._swatch(.02),lambda q:dict(rgb=fill(len(q['P']),0x3a1216),ink=0.,bias=-.4),'leather',1.,name='mouth',ink=0.);n=len(s.mouth);tg=np.array([(2,0,i) for i in range(n)]);Q=s.Mu[0]
        def Bag(m): e=s.pose(Q,tg,m);c0=e.mean(0);q=e+(e-c0)*[.10,.25,0]+V(0,0,.010);z=np.vstack([e+V(0,0,.0001),q,(c0+V(0,0,.026))[None]]);return z
        p=Bag(None);F_=[]
        for i in range(n): j=(i+1)%n;F_+=[(i,j,n+i),(j,n+j,n+i),(n+i,n+j,2*n)]
        N_=np.repeat(V(0,0,-1)[None],len(p),0);s._fix(p,F_,N_);add(p,np.full((len(p),2),.5),N_,F_,Bag,dark)
        def tp(q): u=q['u'];o_=fill(len(u),teeth);return dict(rgb=o_,ink=0.)
        tc=K.chart(np.stack(list(np.meshgrid(np.linspace(0,.045*h,9),np.linspace(0,.009*h,2)))+[np.zeros((2,9))],-1),np.zeros((2,9,3))+V(0,0,-1),tp,'skin',1.4,name='teeth',ink=0.);my,mw=o['mouth'];zz=s.surf0(np.array([[0,my]]))[0,2]
        for up in (1,0):
            a=np.linspace(-1,1,9);x=a*mw*.92;y0=s.ml(0)+(.0036 if up else -.0034);y1=y0+(-.0088 if up else .0060);z=zz+.0072+.012*a*a
            def Te(m,up=up,x=x,y0=y0,y1=y1,z=z):
                p=np.vstack([np.stack([x,0*x+y0,z],1),np.stack([x,0*x+y1,z],1)])
                if m=='jaw' and not up: al=.235;c0=V(0,-.022,.012);r=p-c0;p=np.stack([r[:,0],r[:,1]*math.cos(al)+r[:,2]*math.sin(al),-r[:,1]*math.sin(al)+r[:,2]*math.cos(al)],1)+c0
                if m=='grit' and not up: p=p+V(0,-.0030,0)
                if m=='smile' and up: p=p+V(0,.0010,0)
                if m not in('jaw','grit','smile'): p=p+V(0,0,.0070) # behind closed lips the teeth step back
                return p
            p=Te(None);F_=[(i,i+1,9+i) for i in range(8)]+[(i+1,10+i,9+i) for i in range(8)];N_=np.repeat(V(0,.2,-1)[None],18,0);s._fix(p,F_,N_);U=np.stack(np.meshgrid(np.linspace(0,1,9),[0.,1.]),-1).reshape(-1,2);add(p,U,N_,F_,Te,tc)
        # tongue
        def Tg(m):
            a,b=np.meshgrid(np.linspace(-1,1,5),np.linspace(0,1,4));p=np.stack([a*.0125*(1-.35*b),-.0085+my-.0010*a*a+.004*np.sin(b*2.4),zz+.0105+.020*(1-b)],-1).reshape(-1,3)
            if m=='jaw': al=.235;c0=V(0,-.022,.012);r=p-c0;p=np.stack([r[:,0],r[:,1]*math.cos(al)+r[:,2]*math.sin(al),-r[:,1]*math.sin(al)+r[:,2]*math.cos(al)],1)+c0+V(0,.003,0)
            return p
        tgc=K.chart(*s._swatch(.012),lambda q:dict(rgb=fill(len(q['P']),0xa8494c),ink=0.),'skin',1.,name='tongue',ink=0.);p=Tg(None);F_=[(j*5+i,j*5+i+1,j*5+5+i) for j in range(3) for i in range(4)]+[(j*5+i+1,j*5+6+i,j*5+5+i) for j in range(3) for i in range(4)];N_=np.repeat(norm(V(0,.8,-.6))[None],20,0);s._fix(p,F_,N_);add(p,np.full((20,2),.5),N_,F_,Tg,tgc)
        s.K=K;s.raw=(Vv,Un,Nn,Ff,Mm,ec,iris);K.solid.append(PG[(np.abs(PG[:,0])<.09)]*hv+c);K.visage=s
    def finish(s):
        Vv,Un,Nn,Ff,Mm,ec,iris=s.raw;K=s.K;h=K.fig.hs*V(s.o['slim'],1,1);c=K.fig.hc;at=np.array(K.headat);v=np.vstack(Vv)*h+c-at;K.face=dict(v=v,uv=np.vstack([K.atlas(ci,u) for ci,u in Un]),n=np.vstack(Nn),f=np.vstack(Ff),morphs={m:np.vstack(x)*h for m,x in Mm.items()},eye=ec,at=at,iris=dict(c='#%06x'%iris,r=round(s.o['iris']/HW,4),dy=0))
    def _swatch(s,l): return np.stack(list(np.meshgrid(np.linspace(0,l,2),np.linspace(0,l,2)))+[np.zeros((2,2))],-1),np.zeros((2,2,3))+V(0,0,-1)
    @staticmethod
    def _fix(p,F_,N_): # wind the triangles to agree with the normals
        F=np.array(F_);a=p[F];b=(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])*N_[F].mean(1)).sum(1)<0;F[b]=F[b][:,::-1];F_[:]=[tuple(x) for x in F]
# ------------------------------------------------------------------ face paint, in head units
def stroke(x,y,pts,w0,w1=None,n=24):
    """distance to a drawn line whose width swells in the middle"""
    c=curve([(a,b,0) for a,b in pts],n)[:,:2];d=np.full(len(x),9.);w1=w0*.15 if w1 is None else w1
    near=(x>c[:,0].min()-.02)&(x<c[:,0].max()+.02)&(y>c[:,1].min()-.02)&(y<c[:,1].max()+.02);i=np.where(near)[0];xx,yy=x[i],y[i];e=np.full(len(i),9.)
    for k in range(n):
        a,b=c[k],c[k+1];v=b-a;t=np.clip(((xx-a[0])*v[0]+(yy-a[1])*v[1])/(v@v+1e-12),0,1);w=w1+(w0-w1)*math.sin(math.pi*min(1,max(0,(k+.5)/n)));e=np.minimum(e,np.hypot(xx-a[0]-v[0]*t,yy-a[1]-v[1]*t)-w)
    d[i]=e;return d
def poly_sd(x,y,pts,n=0):
    p=np.array(pts,float)
    if n: p=curve([(a,b,0) for a,b in np.vstack([p,p[:1]])],n)[:-1,:2]
    ins=Path(p).contains_points(np.stack([x,y],1));d=np.full(len(x),9.)
    for a,b in zip(p,np.roll(p,-1,0)): v=b-a;t=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1])/(v@v+1e-12),0,1);d=np.minimum(d,np.hypot(x-a[0]-v[0]*t,y-a[1]-v[1]*t))
    return np.where(ins,-d,d)
def face_paint(o,hair,beard=(),scars=(),lip=None,blush=(.62,.27,.22),stubble=0.,wrinkle=1.,marks=None,line=.30):
    """o: the Visage options. An animation cel: one flat skin tone, a few clean lines, one shape of shadow under nose and lip. The light is added by the game."""
    o=style(o);dy=o['ey']-EY0;big=o['heavy'];fem=o['fem']
    def f(vis,q):
        h=vis.K0.fig.hs;c=vis.K0.fig.hc;L=(q['P']-c)/(h*V(o['slim'],1,1));XY=np.stack([-.205+.41*q['u'],-.168+.31*q['v']],1);my_,mw_=o['mouth'];nm=np.where((np.abs(XY[:,0])<mw_*1.7)&(np.abs(XY[:,1]-my_)<.020))[0]
        if len(nm): L=L.copy();g=np.stack([(XY[nm,1]-vis.mg[1])/.040*239,(XY[nm,0]-vis.mg[0])/(-2*vis.mg[0])*399]);L[nm]=np.stack([nd.map_coordinates(vis.mg[2][...,k],g,order=1,mode='nearest') for k in range(3)],1)
        x,y,z=L.T;ax=np.abs(x);sk=C(vis.K0.skin);n=len(x);col=fill(n,sk);px=dict(px=q['px']*h);fr=z<.02;my,mw=o['mouth'];A=lambda d,k=1.:aaw(d,px,k)*fr
        S=sk*V(.70,.52,.55);D=sk*V(.26,.16,.19)                                     # the shadow of the cel, the colour of its lines
        ln=lambda col,d,a,k=0.:mix(col,D+(sk-D)*k,A(d)*a)
        if stubble: s_=ss(.004,-.004,poly_sd(ax,y,[(-.01,-.076),(.030,-.074),(.052,-.052),(.090,-.030),(.090,-.14),(-.01,-.14)],24))*stubble*fr*.8;col=mix(col,sk*.55+C(hair)*.25+V(.0,.02,.05),s_)
        up=[(a,b) for a,b in zip(vis.upl[:,0],vis.upl[:,1])];lo=[(a,b) for a,b in zip(vis.lol[:,0],vis.lol[:,1])]
        cr=o['lash']*1.40+.0020
        for sg in (1,-1):
            X=x*sg
            # the fold above the lid: one thin line that runs out towards the temple
            col=ln(col,stroke(X,y,[(up[4][0],up[4][1]+cr),(up[8][0],up[8][1]+cr+.0004),(up[-3][0],up[-3][1]+cr+.0006),(up[-1][0]+.0060,up[-1][1]+cr+.0010)],.00085,.0002),.85,.10)
            col=mix(col,S,A(poly_sd(X,y,up+[(a,b+.0030) for a,b in up[::-1]][1:-1]))*.55)
            if wrinkle>.7: col=ln(col,stroke(X,y,[(lo[2][0],lo[2][1]-.0052),(lo[6][0],lo[6][1]-.0066),(lo[9][0],lo[9][1]-.0066)],.0007,.0001),.70*wrinkle,.25)
            if big>.05: # a hard face: the brow throws a shadow beside the nose, the cheek falls in
                col=mix(col,S,A(poly_sd(X,y-dy,[(.0070,.014),(.0125,.0200),(.0215,.0205),(.0160,.0080),(.0105,-.006)],24))*min(1.,.45+.55*big))
                col=mix(col,S,A(poly_sd(X,y,[(.0520,-.0360),(.0720,-.0230),(.0840,-.0200),(.0760,-.0480),(.0600,-.0720),(.0560,-.0560)],24))*.75*big)
            if wrinkle>.55: col=ln(col,stroke(X,y,[(.0205,-.0450),(.0275,-.0560),(.0300,-.0650)],.0007,.0001),.70*wrinkle,.20)
            if wrinkle>.8: col=ln(col,stroke(X,y-dy,[(.0050,.0265),(.0036,.0200),(.0054,.0130)],.0008,.0002),.80,.15)
            if fem and blush is not None: # three quick strokes of colour on the cheek
                for i in range(3): col=mix(col,sk*V(1.06,.66,.62),A(stroke(X,y,[(.0500+.0062*i,-.0345),(.0535+.0062*i,-.0270)],.0009,.0002))*.75)
        # nose: the shadow under the tip, a tick on one side, a spot of light
        w=.0072+.0030*big;col=mix(col,S,A(poly_sd(x,y,[(-w,-.0462),(0,-.0480),(w,-.0462),(w*.45,-.0535),(-w*.45,-.0535)]))*.95)
        col=ln(col,stroke(x,y,[(w*.95+.0010,-.0405),(w+.0022,-.0438),(w*.70,-.0466)],.0010+.0003*big,.0002),.92,.05);col=ln(col,stroke(-x,y,[(w+.0010,-.0445),(w*.62,-.0466)],.0008+.0003*big,.0002),.80,.10)
        if big>.25: col=ln(col,stroke(x,y-dy,[(.0072,.0080),(.0078,-.0060),(.0098,-.0200)],.0008,.0001),.75*big,.15)
        col=mix(col,np.clip(sk*V(1.26,1.24,1.20)+.01,0,1),A(stroke(x,y,[(-.0018,-.0215),(-.0022,-.0300),(-.0020,-.0372)],.0013,.0004))*.75)
        # mouth: one line, thicker in the middle and at the corners; the lower lip is only its shadow
        l=vis.ml(np.clip(x,-mw,mw));u=np.clip(1-(x/mw)**2,0,1)
        if lip is not None:
            lc=C(lip)*.55+sk*V(1.0,.62,.62)*.45;top=l+.0046*u**.6-.0012*np.exp(-(x/.0036)**2);bot=l-.0066*u**.62
            col=mix(col,lc*.80,A(np.maximum(y-top,l-y-.0008))*(ax<mw)*.95);col=mix(col,lc*1.10,A(np.maximum(bot-y,y-l))*(ax<mw)*(XY[:,1]-my>-.0088)*.95);col=mix(col,np.clip(lc*1.5+.16,0,1),A(stroke(x,y,[(-.0066,my-.0036),(-.0005,my-.0040)],.0010,.0004))*.85)
        col=mix(col,S,A(stroke(x,y,[(-.0085,my-.0108),(0,my-.0122),(.0085,my-.0108)],.0014,.0002))*.95)
        for m in beard: col=m(vis,x,y,z,ax,col,A,C(hair),sk)
        ym=y-dy*.85*ss(-.062,-.036,y)*ss(.062,.036,y) # marks were drawn round the old eye line
        for (pts,wd,tone) in scars: d=stroke(x,ym,pts,wd,wd*.25);col=mix(col,sk*V(.48,.32,.34),A(d-.0008)*.9);col=mix(col,np.clip(sk*tone,0,1),A(d))
        if marks: col=marks(x,ym,z,col,A)
        b=np.zeros(n);b-=.60*ss(-.112,-.120,y)*ss(-.10,-.07,z)                        # under the chin it is always dark
        ey=o['ey'];calm=1-ss(.090,.080,ax)*ss(ey-.028,ey-.018,y)*ss(ey+.046,ey+.036,y)*(z<.02) # round the eyes only the pen draws
        return dict(rgb=np.clip(col,0,1),bias=b,ink=.35+0*b,ao=calm)
    return f
def goatee(top=1.):
    """moustache drawn in two strokes, a soul patch and a squared chin"""
    def f(vis,x,y,z,ax,col,A,hr,sk):
        my,mw=vis.o['mouth'];jag=.0011*np.sin(x*2100+3*np.sin(y*700))+.0008*np.sin(x*3900);fall=np.minimum(0,0)
        chin=poly_sd(ax,y,[(-.004,-.0880),(.0060,-.0885),(.0095,-.0915),(.0140,-.0930),(.0195,-.0905),(.0245,-.0845),(.0285,-.0745),(.0322,-.0740),(.0345,-.0860),(.0335,-.1050),(.0290,-.1210),(.0200,-.1310),(-.004,-.1360)]);col=mix(col,hr*1.35,A(chin+jag-.0004)*(z<.0));col=mix(col,hr*2.0,A(chin+jag+.0028)*((np.sin(x*1500+y*500)>.90))*.5)
        patch=poly_sd(ax,y,[(-.004,-.0812),(.0082,-.0806),(.0064,-.0850),(.0050,-.0915),(-.004,-.0915)]);col=mix(col,hr*1.3,A(patch+jag*.6))
        if top:
            for d in (stroke(ax,y,[(.0035,my+.0092),(.0130,my+.0090),(.0235,my+.0045),(.0290,my-.0030),(.0305,my-.0110)],.0017,.0008),): col=mix(col,hr*1.3,A(d+jag*.45))
        return col
    return f
