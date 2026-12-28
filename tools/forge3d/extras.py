"""Things several fighters share: head wraps, beards, fur, feathers, raised hoods, rock fists, sticks and tins for the belt, island prints."""
from garb import *
from visage import goatee
from paint import kente,flag,crest,zig,camo,waves,hibiscus,stamp,stars,madras,star
from scipy.spatial import cKDTree
uvp3=lambda paint:(lambda q:paint(q['u']*2-1,1-2*q['v'],q))
flipu=lambda paint:(lambda u,v,x=None:paint(-u,v,x))
mark=lambda kind,col,c=(0,1.50),r=.10,back=True,a=1.:(lambda q,o:crest(o,q,kind,col,c,r,back,a))       # a large emblem, for fab(over=…)
both_=lambda *f:(lambda q,o:__import__('functools').reduce(lambda a,h:h(q,a),f,o))
def kentem(sc=.055,**k): return lambda q:kente(q['s']/sc*.62,q['t']/sc*.30,**k)                          # kente woven in metres
def zigm(base,line,sc=.05): return lambda q:zig(base,line,1.,1.)(q['s']/sc,q['t']/sc)                     # zigzag and diamonds in metres
def border(paint,w,line=None,lw=.0022):
    """a printed band along the lower hem (v=1); goes in fab(over=…)"""
    def f(q,o):
        d=q['Lv']-q['t'];b=paint(dict(q,t=d));m=aaw(d-w,q);o=mix(o,np.array([0,0,0.]),0*m);o=o*(1-m[:,None])+b*m[:,None];return o if line is None else mix(o,line,aaw(np.abs(d-w)-lw,q))
    return f
def lavap(rock=0x2a2427,hot=0xff6a14,core=0xffc83c,s=26,w=.15,seed=1,fade=None,skin=None):
    """black rock with fire in the cracks: (colour, glow)"""
    rs=np.random.RandomState(seed);keep=cKDTree((rs.rand(9000,3)*4-[2,.5,2])*s/10)
    def f(q):
        P=q['P']+.007*np.sin(q['P'][:,[1,2,0]]*47);d,i=keep.query(P*s/10,k=2);e=(d[:,1]-d[:,0])/(d.mean(1)+1e-9);h=np.abs(np.sin(i[:,0]*127.1)*43758.5453)%1;o=fill(len(P),rock)*(.75+.55*h)[:,None];k=1. if fade is None else fade(q);a=aaw(-(e*.010-.0045),q);o=o*(.82+.30*ss(.1,.8,e))[:,None];g=np.clip(1-e/w,0,1)*k
        if skin is not None: o=mix(np.array([C(skin)]*len(P)),o,0) if 0 else o*np.clip(np.asarray(k)*1.6-.2,0,1)[:,None]+C(skin)*(1-np.clip(np.asarray(k)*1.6-.2,0,1))[:,None]
        o=mix(o,mul(hot,.62),g>.12);o=mix(o,mul(core,.62),g>.55);return o,(g>.12)*1.
    return f
def glowing(p,off=2): # turns (colour, glow) into a chart paint
    def f(q): o,g_=p(q);return dict(rgb=o,mat=np.where(g_>.25,5,off),spec=.35)
    return f
def ember(a=0xffd24a,b=0xf0541a): return lambda q:dict(rgb=lerpc(q,mul(b,.55),mul(a,.66),ss(.1,.8,q['v'])),mat=np.full(len(q['v']),5))
def featherp(root,mid,tip,at=(.35,.75)):
    def f(q):
        v,x=q['v'],np.abs(q['u']-.5)*2;o=lerpc(q,root,mid,ss(at[0]-.12,at[0]+.05,v+.10*x));t=ss(at[1]-.03,at[1]+.03,v+.12*x);o=o*(1-t[:,None])+C(tip)*t[:,None];o=mix(o,o*.62,(x<.09)&(v<.93));return mix(o,o*.74,(tri(v*7-x*.9)<.17)*(x>.12))
    return f
def fullbeard(up=0.,cheek=0.):
    """a full beard drawn on the face, under the modelled one"""
    def f(vis,x,y,z,ax,col,A,hr,sk):
        my,mw=vis.o['mouth'];jag=.0013*np.sin(ax*1500+3*np.sin(y*500))+.0009*np.sin(ax*3100);yb=np.interp(ax,[0,.010,.0225,.0290,.0350,.050,.064,.074,.080,.1],[my-.0125,my-.0118,my-.0075,my+.0040,my+.0090,my+.008+cheek,my+.022+cheek,.004,.012,.012]);col=mix(col,hr*1.25,A(y-yb+jag-up));col=mix(col,hr*2.0,A(y-yb+jag+.004)*((np.sin(ax*900+y*300)>.93))*.5)
        return mix(col,hr*1.25,A(stroke(ax,y,[(.0030,my+.0096),(.0130,my+.0098),(.0240,my+.0050),(.0305,my-.0040)],.0026,.0016)+jag*.4))
    return f
def cellmap(sz,seed=1,squash=1.):
    """a scattered lattice on the chart, in metres: distance to the nearest border, cell number"""
    rs=np.random.RandomState(seed);n=int(1.6/sz)+2;g=np.stack(np.meshgrid(np.arange(-n,n),np.arange(-4,n)),-1).reshape(-1,2).astype(float);g[:,0]+=.5*(g[:,1]%2);g=(g+rs.uniform(-.22,.22,g.shape))*[sz,sz*.88*squash];t=cKDTree(g)
    def f(q): X=np.stack([q.get('x',q['s']),q['t']],1);d,i=t.query(X,k=2);w=np.linalg.norm(g[i[:,0]]-g[i[:,1]],axis=1);return (d[:,1]**2-d[:,0]**2)/(2*w+1e-9),i[:,0],d[:,0]
    return f
def slabs(cols=(0x3a9a9e,0x2f878e,0x4aaeb0,0x2a7680),line=0x18363c,sz=.075,seed=1,fleck=0xd8a85a,lw=.0022):
    """weathered blue stone: cracked blocks, lit upper edges, flecks of gold sand. An art hook for steel() or fab(over=…)"""
    c=cellmap(sz,seed);p=np.array([C(x) for x in cols])
    def f(q,o):
        e,i,_=c(q);o=p[(hsh(i)*len(cols)).astype(int)]*(.94+.12*hsh(i,2))[:,None]*(1.06-.14*q['v'])[:,None];k=noise(q['P'],46,seed);o=mix(o,o*1.22,(k>.66)*.8);o=mix(o,o*.80,(k<.26)*.8);o=mix(o,o*1.35,aaw(e-lw*2.2,q)*.55);o=mix(o,line,aaw(e-lw,q));return mix(o,fleck,(noise(q['P'],210,seed+5)>.86)*.8) if fleck else o
    return f
def scute(cols=(0x3f6e3c,0x35602f,0x4c7e46),rim=0xc9bb84,sz=.075,seed=1,lw=.0030):
    """turtle shell: pale seams, growth rings that follow each scute, a light heart"""
    c=cellmap(sz,seed);p=np.array([C(x) for x in cols])
    def f(q,o):
        e,i,d=c(q);o=p[(hsh(i)*len(cols)).astype(int)]*(1.05-.12*q['v'])[:,None];r=e/(sz*.44);o=mix(o,o*.74,(tri(r*3.2)<.30)*(r<.9));o=mix(o,o*1.30,ss(.62,.80,r));o=mix(o,mul(cols[0],.42),aaw(e-lw*2.1,q));return mix(o,rim,aaw(e-lw,q))
    return f
def crystalp(col=0x22b87c,hi=0xc8ffe6,lo=0x0c5a44,glow=0.):
    """cut stone: every facet one flat tone, one bright edge"""
    def f(q):
        k=np.floor(q['u']*5+1e-4)%5;j=np.floor(q['v']*3+.12*k);z=hsh(k*3+j,4);o=lerpc(q,mul(lo,1.25),col,ss(.05,.55,z));o=mix(o,lerp(C(col),C(hi),.55),z>.78);b=np.abs((q['u']*5)%1-.5)*2;o=mix(o,hi,(b>.90)*.85);r=dict(rgb=o*(1. if not glow else .8),spec=.95);return dict(r,mat=np.full(len(b),5)) if glow else r
    return f
def blooms(pal=(0xc8323a,0x3a3a9a),heart=0xf0c050,leafc=0x3a3a9a,sz=.11,r=.042,seed=1,when=None):
    """flowers embroidered here and there, each with a pair of leaves; an over= hook"""
    rs=np.random.RandomState(seed);n=int(1.6/sz)+2;g=np.stack(np.meshgrid(np.arange(-n,n),np.arange(-3,n)),-1).reshape(-1,2).astype(float);g[:,0]+=.5*(g[:,1]%2);g=(g+rs.uniform(-.18,.18,g.shape))*sz;t=cKDTree(g);cs=np.array([C(c) for c in pal]);an=rs.rand(len(g))*6.28;kr=r*(.72+.45*rs.rand(len(g)))
    def f(q,o):
        X=np.stack([q['x'],q['t']],1);_,i=t.query(X);d=X-g[i];c,s=np.cos(an[i]),np.sin(an[i]);u=(d[:,0]*c+d[:,1]*s)/kr[i];v=(-d[:,0]*s+d[:,1]*c)/kr[i];w=1. if when is None else when(q)
        for sg in (1,-1): a=u*.75+v*sg*.66;b=np.abs(-u*sg*.66+v*.75)*1.;o=mix(o,leafc,aaw((np.abs(a*sg-1.18)/.42+b/.20-1)*kr[i]*.25,q)*w)
        p,h,l=hibiscus(u,v,1.);k=np.clip(p,0,1)*w;o=o*(1-k[:,None])+cs[(hsh(i,seed)*len(pal)).astype(int)]*k[:,None];return mix(o,heart,np.clip(np.maximum(h,l*.5),0,1)*w)
    return f
def sides(paint,w,line=None,lw=.0022,which=(1,1)):
    """a printed band down the two open edges (u=0 and u=1) of a cloth"""
    def f(q,o):
        for k,d in ((0,q['s']),(1,q['Lu']-q['s'])):
            if not which[k]: continue
            b=paint(dict(q,t=d,s=q['t'],x=q['t'],Lv=w));m=aaw(d-w,q);o=o*(1-m[:,None])+b*m[:,None]
            if line is not None: o=mix(o,line,aaw(np.abs(d-w)-lw,q))
        return o
    return f
def ripple(base,line,sz=.050,w=.0022):
    """rows of curling waves, in metres"""
    def f(q,o):
        x,y=q['s']/sz,(q['Lv']-q['t'])/sz;j=np.floor(y);x=x+.5*(j%2);dx=(x%1)-.5;dy=(y%1)-.30;r=np.hypot(dx,dy);t=np.arctan2(dy,dx)/(2*np.pi);d=np.where(r<.42,np.abs(((r/.16-t)%1)-.5)*.16,.2);return mix(o,line,aaw(d*sz-w,q))
    return f
def lacep(base=0xf0e9dd,hole=0x8c84a4,sz=.026):
    def f(q):
        x,y=(q['s']/sz)%1-.5,(q['t']/sz)%1-.5;r=np.hypot(x,y);a=np.arctan2(y,x);o=fill(len(x),base);o=mix(o,hole,(r<.12+.10*np.cos(a*4)**2)*.55);return mix(o,mul(base,.86),np.abs(np.abs(x)+np.abs(y)-.48)<.045)
    return f
class Armour:
    def tasset(s,a,w,y1,h,out,flare,paint,W=None,nu=6,nv=4,thick=.011,bw=.008,rise=.0035,name='tasset',mirror=False,cut=.0,wave=0.,**k):
        """a hip plate that hangs from the belt; it swings out with the thigh"""
        WT=W or s.flapw(1.22,.16)
        def at(U,Q,lift): d=(U-.5)*2;t=a+d*w;y=y1-h*(1-Q)*(1-cut*np.abs(d)**2);k_=(y1-y);r=out+flare*k_+lift+.010*(1-d*d);return s.E(t,r,y)
        return s.on('AB' if mirror else 'A',s.plate,at,2*w*.17,h,nu,nv,thick,paint,WT,np.zeros((nv+4,nu+4,3))+V(math.sin(a),0,-math.cos(a)),bw=bw,rise=rise,name=name,**k)
    def shard(s,p,d,l,r,paint,W,i=0,m=4,key='shard',nu=5,tw=0.,low=2):
        """one crystal: a waist, a shoulder, a cut point"""
        p=np.array(p,float);d=norm(np.array(d,float));u=norm(np.cross(d,V(math.sin(i*1.7+tw),.3,math.cos(i*1.7+tw))))
        return s.shared(key,i,m,lambda **k:s.tube([p-d*l*.12,p+d*l*.18,p+d*l*.62,p+d*l*.88,p+d*l],[r*.62,r*.95,r*1.0,r*.52,r*.03],paint,W,nu,'leather',flat=.72,up=u,name='shard',low=low,dens=.9,**k))
class Extras(Armour):
    # ---- head
    def kerchief(s,paint,y=.074,h=.021,tilt=.10,at=2.75,tails=(.26,.20),off=.020,bulge=.004,knot=True,lining=None):
        """a cloth tied around the brow, its knot and tails at the back"""
        s.band(paint,y,h,off,tilt,n=4,bulge=bulge,name='kerchief',dens=1.2)
        if not knot: return s
        d=V(math.sin(at),0,-math.cos(at));p=cast(s.vis.H,V(0,y-tilt*math.cos(at)*.10*1.,.012)[None],d[None],.24,off+.006,.002)[0]*s.hh+s.hc;W=s.hairw(.10,.26)
        s.tube([p+V(0,.018,0),p+V(0,.010,0)+d*.010,p-V(0,.010,0)+d*.010,p-V(0,.018,0)],[.005,.0145,.0145,.005],paint,s.w1(head=1),8,name='headknot',low=2)
        for i,l in enumerate(tails):
            e=norm(d+V((.35,-.35)[i%2],0,0));c=[p,p+e*.030+V(0,-.015,0),p+e*.060+V(0,-l*.45,.01),p+e*.065+V(0,-l*.85,.035),p+e*.080+V(0,-l,.055)];s.tube(curve(c,7),[.006,.013,.017,.018,.019,.020,.021,.004],paint,W,5,flat=.16,up=np.cross(V(0,1,0),e),name='headtail',low=2)
        return s
    def beard(s,col=None,n=44,l=.030,r=.0125,seed=2,low_=-.118,top=-.056,wide=1.25,curl=.4):
        """tufts on the jaw, longer at the chin"""
        rs=np.random.RandomState(seed);hp=s.hairp(col);pt=lambda q:dict(hp(q),spec=.04);W=s.w1(head=1)
        for i in range(n):
            a=rs.uniform(-wide,wide);k=math.cos(a);y=rs.uniform(low_+.030*(1-k),top+.030*(1-k)*1.2);d=V(math.sin(a),-.18,-math.cos(a));p=cast(s.vis.H,V(0,y,-.02)[None],norm(d)[None],.2,-.002,.002)[0]
            if abs(p[0])<.030 and p[1]>-.0835: continue
            L=l*(.55+.65*k*k+.3*rs.rand());q=s.hc+p*s.hh;e=norm(V(math.sin(a)*.55+rs.normal(0,.15),-1.,-.30*k+rs.normal(0,.10)));o=norm(V(math.sin(a),0,-math.cos(a)));s.clump([q-e*.006,q+e*L*.5+o*.005,q+e*L+o*.002*curl],r*(.8+.5*rs.rand()),pt,W,3,5,.6,up=o,key='beard',i=i,m=4,low=2 if i%3 else 3,prof=([0,.35,.7,1],[.8,1.05,.8,.10]))
        return s
    def hoodup(s,paint,lining,trim=None,W=None,rx=.152,ry=.176,back=.185,cy=.018,front=-.098,open_=2.35,peak=.0,nu=26,thick=.012,drop=.0,name='hoodup',low_=.0):
        """a hood over the head: arches from the edge around the face to the point at the back"""
        rows=[];prof=((0,.92,.93),(.03,1.0,1.0),(.16,1.03,1.03),(.40,1.03,1.03),(.62,.98,.99),(.80,.82,.86),(.93,.52,.60),(1.,.12,.20))
        for v,a,b in prof:
            t=np.linspace(-1,1,nu+1)*lerp(open_,np.pi,ss(.0,.55,v));z=front+(back-front)*v;c=np.cos(t);y=cy+c*ry*b*(1+peak*v)*np.where(c<0,1.05+low_,1.);x=np.sin(t)*rx*a*np.where(c<0,1-.10*np.abs(c),1.);zz=z+.026*np.clip(-c,0,1)*(1-v)*1.+.016*np.clip(c,0,1)*(v<.1)*-1;rows.append(np.stack([x,y-drop*v*v,zz],1))
        P=s.hc+np.array(rows)*s.hh
        if W is None: W=lambda P:(lambda k:(lambda o:o)(np.stack([s.w1(head=1)*a_+s.w1(neck=.4,chest=.6)*(1-a_) for a_ in k])))(ss(1.80,1.90,P[:,1]))
        r=s.sheet(P,thick,paint,W,P-s.hc-V(0,0,.02),name=name,lining=lining,ldens=.8);s.hoodP=P;return r
    # ---- edges
    def fur(s,E,out,col=0xe4d6b8,l=.030,step=.017,r=.0115,W=None,seed=0,m=4,low=3):
        """tufts along an edge"""
        E=np.asarray(E,float);L=np.linalg.norm(np.diff(E,axis=0),axis=1).sum();n=max(3,int(L/step));e=curve(E,n);T_=np.gradient(e,axis=0);rs=np.random.RandomState(seed);W=s.fig.torso if W is None else W
        pt=lambda q:dict(rgb=mix(lerpc(q,mul(col,.74),mul(col,1.10),ss(0,.6,q['v'])),mul(col,.70),(tri(q['u']*5+.1*np.sin(q['v']*9))<.18)*(q['v']>.1)),ao=.25)
        for i,p in enumerate(e):
            o=out(p) if callable(out) else np.array(out,float);o=norm(o);t=norm(T_[i]);d=norm(o+t*rs.uniform(-.55,.55)+V(0,-.25,0)+rs.normal(0,.12,3));k=l*(.75+.5*rs.rand());s.shared('fur%x'%col,i,m,lambda **c:s.tube([p-d*.008,p+d*k*.45,p+d*k],[r*1.05,r*1.15,r*.10],pt,W,5,flat=.7,up=np.cross(t,d),name='fur',low=low if i%2 else 2,dens=.9,**c))
        return s
    def edges(s,part,which): P=part['P'];return dict(top=P[0],bottom=P[-1],left=P[:,0],right=P[:,-1])[which]
    def last(s,name): return [p for p in s.parts if p['name']==name][-1]
    # ---- rock and feathers
    def rock(s,c,rad,W,paint,seed=0,R=None,nu=7,nv=4,key='rock',m=5,low=3):
        rs=np.random.RandomState(seed);la=np.linspace(-1.45,1.45,nv+1);lo=np.linspace(0,2*np.pi,nu+1);R=np.eye(3) if R is None else R;j=1+rs.uniform(-.17,.17,(nv+1,nu+1));j[:,-1]=j[:,0];P=np.array([[c+R@(V(math.cos(a)*math.cos(b),math.sin(a),math.cos(a)*math.sin(b))*np.array(rad)*j[y,x]) for x,b in enumerate(lo)] for y,a in enumerate(la)]);P[:,-1]=P[:,0]
        return s.shared(key,seed,m,lambda **k:s.surf(P,paint,W,np.array(c,float),'leather',wrap=True,name='rock',low=low,dens=.9,**k))
    def feather(s,root,tip,w,paint,W,n=(0,.2,-1),i=0,m=2,bend=.10,key='feather',low=2,nu=2,nv=5): return s.leaf(root,tip,w,paint,W,n=n,nu=nu,nv=nv,bend=bend,cup=.22,key=key,i=i,m=m,shape=(.35,.80,1.,.80,.05),low=low)
    # ---- the belt
    def pegs(s,p,W,n=2,dx=.030,l=.075,col=0x8d889b,ax=(1,0,0),ring=True):
        """iron pegs in leather loops"""
        ax=np.array(ax,float)
        for i in range(n):
            q=np.array(p,float)+ax*dx*(i-(n-1)/2);st=steel(col,mul(col,1.45),.002,wear=0);s.tube([q+V(0,.030,0),q+V(0,.0,0),q-V(0,l*.55,0),q-V(0,l,0)],[.0045,.0065,.0125,.001],st,W,4,'metal',name='peg',low=2,up=ax);s.tube([q+V(0,.012,0),q-V(0,.016,0)],.0125,fab(0x3a2c24,folds=0,stitch=False,mat=2),W,7,'leather',name='loop',low=1)
            if ring: s.tube([q+V(0,.042,0)+(ax*math.cos(x)+V(0,math.sin(x),0))*.012 for x in np.linspace(0,2*np.pi,9)],.0030,st,W,5,'metal',name='pegring',low=1)
        return s
    def tins(s,p,W,n=2,dx=.034,h=.050,r=.0155,col=0x9a8a78,ax=(1,0,0),cap=0xb8b4b8):
        """capped tubes: remedies, powder, spices"""
        ax=np.array(ax,float);cp=steel(cap,mul(cap,1.3),.002,wear=0)
        for i in range(n):
            q=np.array(p,float)+ax*dx*(i-(n-1)/2);s.tube([q+V(0,y,0) for y in (h,h*.98,h*.55,h*.5)],[r*.8,r*1.12,r*1.12,r],cp,W,8,'metal',caps=(.5,0),name='tincap',low=2);s.tube([q+V(0,h*.5,0),q-V(0,h*.8,0),q-V(0,h,0)],[r,r,r*.55],fab(col,folds=0,stitch=False,mat=2,over=lambda q_,o:mix(o,mul(col,.5),np.abs(q_['v']-.45)<.07)),W,8,'leather',name='tin',low=2)
        return s
    def snugrope(s,col,y,r,off,wob=.004,W=None,n=48,turns=2):
        """a rope that lies on the waist itself, wound more than once"""
        for k in range(turns): a=np.linspace(-np.pi,np.pi,n+1);P=s.tor(a,y+k*r*1.8+wob*np.sin(a*2+k),off)[0];P[-1]=P[0];s.rope(P,r,col,s.hipw(y) if W is None else W,raw=True,name='ropebelt',nu=6)
        return s
    def flagcloth(s,name,a,w,y1=1.23,y0=.80,out=.02,flare=.05,fr=None,trim=None,flip=True,**k):
        f=flag(name);k.setdefault('lining',fab(0x3a3238,folds=.4));return s.panel(fab(uvp3(flipu(f) if flip else f),trim=trim,tw=.008,folds=.8,stitch=trim is not None,seed=int(a*10)+3),a,w,y1,y0,out,flare,fringe=fr,name='flag',**k)
    def ribbon(s,p,d,l,col,W,w=.012,i=0,sway=.02):
        """the loose end of a tied cloth"""
        p=np.array(p,float);d=norm(np.array(d,float));pt=col if callable(col) else fab(col,folds=.3,stitch=False);s.tube([p,p+d*l*.35+V(0,.006,0),p+d*l*.7+V(sway*.5,-l*.18,0),p+d*l+V(sway,-l*.45,0)],[w*.6,w,w*1.1,w*1.25],pt,W,5,flat=.18,up=np.cross(d,V(0,1,.01)),name='ribbon',low=1,caps=(0,.1));return s
    def plateb(s,a,y,w,h,paint,out=.040,W=None,**k): # a carved piece on the belt
        s.buckle(paint,w,h,y,a,out,W,**k);return s
    def legties(s,y,col,out=.05):
        def f(): c=s.legc(np.array([y]))[0];p=c+V(out+.02,0,-.02);[s.ribbon(p,V(.6,e,z),.075,col,s.w1(kneeA=1)) for e,z in ((-.7,-.4),(-.5,.5))];s.solid_box(p,(.010,.012,.010),rot(.3,.4,0),col if callable(col) else fab(col,folds=0,stitch=False),s.w1(kneeA=1),'cloth',low=1)
        s.on('AB',f);return s
CARVED=lambda kind='butterfly',base=0x8a5a34,line=0x3a2416,rim=0xc08a54:steel(base,rim,.006,wear=0,dark=.6,streak=.6,art=lambda q,o:carve(q,o,kind,line))
def carve(q,o,kind,line): # emblems in chart coordinates
    x=dict(P=np.stack([q['x'],-(q['t']-q['Lv']*.5),0*q['x']],1),N=np.zeros((len(q['x']),3))+V(0,0,1));return crest(o,x,kind,line,(0,0),min(q['Lu'],q['Lv'])*.36,True,1.)
