"""Wardrobe, hair and gear. Every method adds painted, weighted parts to a Fig."""
from body import *
FIB=lambda n:np.stack([(lambda y:np.sqrt(1-y*y))(1-2*(np.arange(n)+.5)/n)*np.cos(np.arange(n)*2.39996),1-2*(np.arange(n)+.5)/n,np.sqrt(1-(1-2*(np.arange(n)+.5)/n)**2)*np.sin(np.arange(n)*2.39996)],1)
th=lambda P:np.arctan2(P[:,0],-P[:,2]) # 0 in front, + towards A
def fold(a,y,n=7,s=0): return np.sin(a*n+s+2.3*np.sin(y*5+s)+1.3*np.sin(a*2+s*2))
def sharp(f): return 1-2*np.abs(f)**.7
def ellr(P,rx,rz,cz=0,cx=0): return (np.sqrt(((P[:,0]-cx)/rx)**2+((P[:,2]-cz)/rz)**2)-1)*np.minimum(rx,rz)
def tubepaint(t,col,band=None,every=0,ink=.0035,tip=None,stripe=None):
    """strands: ink between neighbours, cuffs of metal, coloured tips"""
    def f(x):
        P=x['P'];d1,d2,i,u=t.full(P);n=len(P);o=fill(n,col) if not callable(col) else col(i,u);l=1.+.13*(hsh(i,3)-.5);o=o*l[:,None]
        if stripe: o=mix(o,mul(col,.62) if stripe is True else stripe,(tri(u*13+hsh(i)*3)<.22))
        if tip is not None: o=mix(o,tip,ss(.45,.6,u))
        if band is not None:
            for k in range(every or 1): c=.25+.6*hsh(i,k+5);o=mix(o,band,((np.abs(u-c)<.035)&(hsh(i,k+9)<.42)));o=mix(o,INK,((np.abs(np.abs(u-c)-.040)<.008)&(hsh(i,k+9)<.42)))
        return mix(o,INK,np.clip(1-(d2-d1)/ink,0,1)*.85)
    return f
def leafpaint(L,cols,rib=True,tip=None,edge=None,glow=0):
    def f(x):
        d1,d2,i,uv=L.full(x['P']);C_=np.array([C(c) for c in cols]);o=C_[i%len(cols)]*(1+.12*(hsh(i,2)-.5))[:,None];v=uv[:,1];u=uv[:,0]
        if tip is not None: o=mix(o,tip,ss(.0,.7,v))
        if rib: o=mix(o,o*.55,(np.abs(u)<.09));o=mix(o,o*.72,(tri(v*5-np.abs(u)*1.3)<.16)*.8)
        if edge is not None: o=mix(o,edge,((np.abs(u)>.78)|(v>.86)))
        o=mix(o,INK,np.clip(1-(d2-d1)/.004,0,1)*(.85 if not glow else .15));return (o,np.full(len(o),glow)) if glow else o
    return f
def lava(rock=0x2b2529,hot=0xff7a18,core=0xffd84a,s=15,w=.13,seed=1,k=1.):
    rs=np.random.RandomState(seed);pts=rs.rand(9000,3)*4-[2,.5,2]
    keep=cKDTree(pts*s/10)
    def f(x):
        P=x['P']+.012*np.sin(x['P'][:,[1,2,0]]*31);d,i=keep.query(P*s/10,k=2);e=(d[:,1]-d[:,0])/(d.mean(1)+1e-9);o=fill(len(P),rock)*(.75+.5*hsh(i[:,0]))[:,None];g=np.clip(1-e/w,0,1)*k;o=mix(o,hot,(g>.12));o=mix(o,core,(g>.55));return o,np.clip(g*1.6,0,1)
    return f
def cells(cols,edge,s=13,w=.10,seed=3,fleck=None):
    rs=np.random.RandomState(seed);pts=rs.rand(6000,3)*[3,4,2]-[1.5,1,1];tr=cKDTree(pts*s/10)
    def f(x):
        d,i=tr.query(x['P']*s/10,k=2);e=(d[:,1]-d[:,0])/(d.mean(1)+1e-9);k=np.array([C(c) for c in cols]);o=k[i[:,0]%len(cols)]*(.92+.16*hsh(i[:,0]))[:,None]
        if fleck: o=mix(o,fleck,(np.sin(x['P'][:,0]*150+4*np.sin(x['P'][:,1]*90))*np.sin(x['P'][:,1]*130+x['P'][:,2]*110)>.80))
        return mix(o,edge,(e<w))
    return f
class Wear(Fig):
    # ---- legs
    def pants(s,col,y0=.42,loose=1.,paint=None,cuff=None,top=1.26,seed=0,stripe=None,share=1):
        s.puff=.012 if loose>1.05 else .0;P0=s.J;b=s.bulk;r0=(.112+.018*(s.lm-1))*(1+.25*(b-1));Ys=np.array([y0-.012,y0+.012,y0+.06,y0+.16,.80,1.02,1.14]);Rs=np.array([.060,.072,.098+.018*loose,.094+.034*loose,.092+.022*loose,.108+.006*loose,.115])*(1+.32*(b-1))
        def leg(q,sg):
            H,K,A=s.J['hip'+q],s.J['knee'+q],s.J['ankle'+q]
            def f(P):
                y=P[:,1];cx=np.interp(y,[A[1],K[1],1.13],[A[0],K[0],.090*(1+.3*(b-1))*sg]);cz=np.interp(y,[A[1],K[1],1.12],[A[2]+.004,.002,.004]);x=P[:,0]-cx;z=P[:,2]-cz;a=np.arctan2(x,-z);r=np.hypot(x,z);g=ss(y0+.30,y0+.03,y)
                w=.011*loose*(.45+g)*sharp(fold(a,y*1.6,5,seed+(q=='A')*2))+.010*loose*np.sin((y+.05*np.sin(a*2+seed))*34+a*1.0*sg)*ss(1.05,.9,y)*(1-g)*.8
                R=np.interp(y,Ys,Rs)+w;d=(r-R)*.80;return np.maximum(d,np.maximum(y0-.012-y,y-1.17))
            return f
        fA,fB=leg('A',1),leg('B',-1);hw=s.hw+.018;seat=Prims().ell((0,1.195,.008),(hw,.098,(.108+.016)*(1+.6*(b-1))),k=0).ell((.082,1.135,.052),(.096,.10,.094),k=.05).ell((-.082,1.135,.052),(.096,.10,.094),k=.05)
        def f(P):
            a=fA(P);c=fB(P);m=np.minimum(a,c);e=seat(P);k=.05;h=np.maximum(k-np.abs(m-e),0)/k;return np.maximum(np.minimum(m,e)-h*h*k*.25,P[:,1]-top)
        def pt(x):
            P=x['P'];o=(paint(x) if paint else cloth(col)(x));sg=np.sign(P[:,0]);a=np.arctan2(P[:,0]-np.interp(P[:,1],[.12,.6,1.13],[.15,.128,.09])*sg,-P[:,2])*sg
            if stripe is not None: o=mix(o,stripe,((np.abs(a-1.45)<.10)|(np.abs(a-1.80)<.10))*(P[:,1]<1.2))
            if cuff is not None: o=mix(o,INK,(P[:,1]<y0+.062));z=tri(P[:,1]*26+tri(a*4/np.pi)*.5);o=np.where((P[:,1]<y0+.054)[:,None],mix(mix(fill(len(P),cuff[0]),cuff[1],(z<.4)),cuff[2],(z>.8)),o)
            return o
        w=(.20+.03*loose)*(1+.35*(b-1));s.m.add(f,pt,s.legs2,V(-w-.05,y0-.03,-.20*b),V(w+.05,top+.01,.22*b),name='pants');return s
    def tight(s,col,y0=.72,paint=None,off=.007): # leggings and shorts
        for q in 'AB':
            L=s.leg[q];lo,hi=L.box();s.m.add(lambda P,L=L:np.maximum(L(P)-off,y0-P[:,1]),paint or cloth(col),s.legw(q),V(lo[0],y0-.02,lo[2]),hi)
        t=s.t_all;s.m.add(lambda P:np.maximum(t(P)-off,np.maximum(P[:,1]-1.25,1.0-P[:,1])),paint or cloth(col),s.torso,V(-.22*s.bulk,1.0,-.2*s.bulk),V(.22*s.bulk,1.27,.22*s.bulk));return s
    def wraps(s,col=0xe6dccb,y0=.135,y1=.44,cross=None,off=.008,line=.6):
        for q in 'AB':
            L=s.leg[q];A=s.J['ankle'+q]
            def f(P,L=L): return np.maximum(L(P)-off-.0022*np.sin(P[:,1]*150+P[:,0]*30*(1 if q=='A' else -1)),np.maximum(y0-P[:,1],P[:,1]-y1))
            def pt(x,A=A):
                P=x['P'];a=np.arctan2(P[:,0]-A[0],-P[:,2]+.01);k=P[:,1]*24+.45*np.sin(a+.6);o=fill(len(P),col)
                if cross is None: return mix(o,mul(col,line),((k%1)<.13))
                z=np.minimum(tri(P[:,1]*6+a/np.pi*.5),tri(P[:,1]*6-a/np.pi*.5));return mix(mix(fill(len(P),s.skin if cross is True else cross),INK,(z<.40)),col,(z<.32))
            lo,hi=L.box();s.m.add(f,pt,s.legw(q),V(lo[0],y0-.03,lo[2]),V(hi[0],y1+.02,hi[2]),name='wrap'+q)
        return s
    def greave(s,col,y0,y1,edge=0xe8c060,side='AB',off=.020,paint=None):
        for q in side:
            L=s.leg[q];lo,hi=L.box();K=s.J['knee'+q]
            def f(P,L=L,K=K): z=.010-.0;return np.maximum(L(P)-off+.010*ss(.0,.06,P[:,2]),np.maximum(np.maximum(y0+.35*np.abs(P[:,0]-K[0])-P[:,1],P[:,1]-y1+.5*np.abs(P[:,0]-K[0])),P[:,2]-.035))
            def pt(x,K=K):
                P=x['P'];o=fill(len(P),col) if paint is None else paint(x);h=np.abs(P[:,0]-K[0]);e=(P[:,1]<y0+.35*h+.016)|(P[:,1]>y1-.5*h-.016)|(P[:,2]>.018);o=mix(o,mul(col,1.25),(np.abs(P[:,0]-K[0]-.012)<.010)*.8) if paint is None else o;return mix(o,edge,e)
            s.m.add(f,pt,lambda P,q=q:s.rigid('knee'+q)(P) if y1<s.J['kneeA'][1]+.03 else s.legw(q)(P),V(lo[0],y0-.03,-.14),V(hi[0],y1+.02,.05),soft=False)
        return s
    # ---- torso
    def shell(s,off,region,paint,sleeve=0,wtop=None,pad=0,name='top',ink=1):
        t=s.t_all;arms=s.arm
        def f(P):
            d=t(P)-off
            if sleeve:
                for q,sg in (('A',1),('B',-1)): u=s.u*[sg,1,1];k=(P-s.J['shoulder'+q])@u;e=np.maximum(arms[q](P)-off,k-sleeve);h=np.maximum(.03-np.abs(d-e),0)/.03;d=np.minimum(d,e)-h*h*.0075
            return np.maximum(d,region(P))
        def w(P):
            if not sleeve: return s.torso(P)
            a=ss(s.sw*.62,s.sw*.98,np.abs(P[:,0]))[:,None];o=np.where((P[:,0]>0)[:,None],s.armw('A')(P),s.armw('B')(P));return s.torso(P)*(1-a)+o*a
        X=s.sw+.04+sleeve*.66+.05*s.bulk;s.m.add(f,paint,w,V(-X,1.0,-.26*s.bulk),V(X,1.88,.26*s.bulk),name=name,ink=ink);return s
    def vest(s,col,trim,off=.020,gap=.075,y0=1.14,y1=1.80,paint=None,vee=.35,fur=None,arm=.70):
        g=lambda y:gap+vee*np.maximum(0,y-1.50)+.10*np.maximum(0,1.4-y)
        def reg(P): x=np.abs(P[:,0]);return np.maximum.reduce([np.where(P[:,2]<.02,g(P[:,1])-x,-1.),y0-P[:,1]+.010*np.sin(P[:,0]*40),P[:,1]-y1,x-s.sw*(.86+.0*arm)-.02])
        def pt(x):
            P=x['P'];o=paint(x) if paint else cloth(col)(x);a=np.abs(P[:,0]);e=((P[:,2]<.02)&(a<g(P[:,1])+.022))|(P[:,1]<y0+.024)|((a>s.sw*.86-.004)&(P[:,1]>1.42));return mix(o,trim,e)
        s.shell(off,reg,pt)
        if fur:
            L=Leaves();r=np.random.RandomState(4);d0=lambda p:s.t_all(p[None].astype(F))[0]-off
            for sg in (-1,1):
                for k in range(34): # front edges
                    y=lerp(y0+.01,1.795,(k+.5)/34);x=sg*(g(np.array([y]))[0]+.006);p=V(x,y,-.45)
                    for _ in range(30): p[2]+=max(d0(p),.0005)*.9
                    L.add(p+V(sg*.012,.012,.004),p+V(-sg*.030+r.uniform(-.01,.01),-.034-.02*r.rand(),-.012),.020,.012,n=V(0,0,-1))
                S=s.J['shoulder'+('A' if sg>0 else 'B')];u=s.u*[sg,1,1];e1=np.cross(u,V(0,0,1))
                for k in range(44): # arm holes
                    a_=k/44*2*np.pi;d=e1*math.cos(a_)+V(0,0,1)*math.sin(a_);p=S-u*.012+d*.085*s.am*1.02;L.add(p-u*.03,p+u*(.038+.02*r.rand())+d*.016,.021,.013,n=d)
            for k in range(60): # hem
                a_=k/60*2*np.pi;p=V(math.sin(a_)*.5,y0+.012,-math.cos(a_)*.5)
                if abs(p[0])<.13 and p[2]<0: continue
                for _ in range(40): q=V(-p[0],0,-p[2]);q/=np.linalg.norm(q);p=p+q*max(d0(p),.0004)*.85
                L.add(p+V(0,.02,0),p+V(r.uniform(-.01,.01),-.035,0)+V(p[0],0,p[2])*.05,.022,.012,n=V(p[0],0,p[2]))
            L.done();s.m.add(L,leafpaint(L,[fur,mul(fur,.88)],rib=False),s.torso)
        return s
    def seam(s,o,x,c=.55):
        P=x['P'];return mix(o,o*c,((np.abs(np.abs(P[:,0])-.105-.25*np.maximum(0,P[:,1]-1.5))<.0026)&(x['N'][:,2]>0))|((np.abs(P[:,1]-1.655)<.0026)&(x['N'][:,2]>0)&(np.abs(P[:,0])<.17)))
    def crop(s,col,trim=None,y0=1.44,y1=1.66,off=.016,paint=None,neck=None,plunge=0,tw=.016): # tops and bodices
        def reg(P): return np.maximum(y0-P[:,1],P[:,1]-y1-.30*np.clip(np.abs(P[:,0])-.05,0,.09)*(P[:,2]<0)+plunge*np.maximum(0,.05-np.abs(P[:,0]))*(P[:,2]<0))
        def pt(x):
            P=x['P'];o=paint(x) if paint else cloth(col)(x)
            if trim is not None: o=mix(o,trim,((P[:,1]<y0+tw)|(reg(P)>-tw)))
            return o
        s.shell(off,reg,pt)
        if neck is not None: # straps to the nape
            T=Tubes()
            for sg in (-1,1): T.add([V(sg*.085,y1+.0,-s.cd*.80),V(sg*.082,1.73,-s.cd*.45),V(sg*.062,1.80,.02),V(sg*.03,1.82,.055)],.0095)
            T.done();s.m.add(T,flat(neck),s.torso)
        return s
    def strap(s,col=0x241f22,plate_=True,sg=1,off=.028,w=.022,y=1.52): # diagonal chest belt
        k=lambda P:(P[:,0]*sg*.75+(P[:,1]-y))*.80
        s.shell(off,lambda P:np.maximum(np.abs(k(P))-w,np.abs(P[:,0])-s.sw*.8),lambda x:mix(fill(len(x['P']),col),mul(col,1.7),(np.abs(np.abs(k(x['P']))-w*.72)<.0022)),name='strap')
        if plate_: s.badge(V(0,y,-s.cd*1.06-off),.044,.032,sg*.62,'chest')
        return s
    def badge(s,c,w=.045,h=.034,tilt=0,bone='chest',yaw=0,metal=0xb9bcc4,fine=False,push=0):
        c=np.array(c,float)
        if bone in('chest','spine','hips'):
            for _ in range(20):
                n=V(math.sin(yaw),0,-math.cos(yaw));d=min(p.fn(c[None].astype(F))[0] for p in s.m.parts if not p.fine and (c>p.lo-.05).all() and (c<p.hi+.05).all()) if any((c>p.lo-.05).all() and (c<p.hi+.05).all() for p in s.m.parts if not p.fine) else .02;c=c-n*(d-.006-push)*.7
        B=boxsdf(c,V(w,h,.010),rot(0,-yaw,0)@rot(0,0,tilt),.006);R=rot(0,-yaw,0)@rot(0,0,tilt)
        def pt(x): q=B.uv(x['P']);return plate(q[:,0],q[:,1],None,metal)
        s.m.add(B,pt,s.rigid(bone),soft=False,fine=fine,name='badge');return s
    def belt(s,col=0x3a2a24,y=1.235,h=.026,plate_=True,off=.030,pouches=(),gold=0xc9a24a,buckle=True):
        rx=s.hw+off;rz=.112*(1+.6*(s.bulk-1))+off+.006;s.bx,s.bz=rx,rz
        def f(P): return np.maximum(ellr(P,rx,rz,.006),np.maximum(np.abs(P[:,1]-y)-h,-ellr(P,rx-.045,rz-.045,.006)))
        def pt(x): v=(x['P'][:,1]-y)/h;a=th(x['P']);o=mix(fill(len(v),col),mul(col,1.6),(np.abs(np.abs(v)-.72)<.09));return mix(o,gold,((np.hypot((a*4/np.pi%1-.5)*.9,v*.28)<.05)))
        s.m.add(f,pt,s.rigid('hips'),V(-rx-.02,y-h-.01,-rz-.02),V(rx+.02,y+h+.01,rz+.03),name='belt')
        if plate_: s.badge(V(0,y,-rz),.050,.036,0,'hips')
        for p in pouches: s.pouch(*p)
        return s
    def rim(s,a,y=1.2,out=0): return V(math.sin(a)*(s.bx+out),y,-math.cos(a)*(s.bz+out)+.006)
    def pouch(s,a,y=1.18,w=.038,h=.046,d=.024,col=0x5a4636,pl=False,bone='hips',c=None):
        c=s.rim(a,y,d*.8+s.__dict__.get('stand',0)) if c is None else V(*c);R=rot(0,-a,0);B=boxsdf(c,V(w,h,d),R,.010)
        def pt(x):
            q=B.uv(x['P']);u,v=q[:,0],q[:,1];o=fill(len(u),col);o=mix(o,mul(col,.8),(v<.12));o=mix(o,INK,(np.abs(v-.12-.10*np.abs(u))<.05));o=mix(o,mul(col,1.45),(np.abs(np.abs(u)-.86)<.06)*.7);o=mix(o,0xc9b48a,((np.abs(u)<.14)&(np.abs(v-.06)<.14)))
            return o
        s.m.add(B,pt,s.rigid(bone),soft=False,name='pouch')
        if pl: s.badge(c+V(math.sin(a),0,-math.cos(a))*(d+.002),w*.66,h*.44,0,bone if bone!='hips' else 'hips',a)
        return s
    def panel(s,a,w,y1,y0,paint,bone=None,out=.0,flare=.05,thick=.0085,wave=.010,point=0,ragged=0,fr=None,seed=0):
        """a cloth hung from the belt at angle a; paint(u,v,ctx)"""
        c0=s.rim(a,y1,out);n=V(math.sin(a),0,-math.cos(a));t=V(math.cos(a),0,math.sin(a));bone=bone or ('sash' if abs(a)<.55 else 'flapA' if a>0 else 'flapB')
        def loc(P):
            y=P[:,1];k=(y1-y);cen=c0[None]+n[None]*(flare*np.clip(k/(y1-y0),0,1.1)**.8)[:,None];q=P-cen;u=q@t;r=q@n+u*u*2.2*(1 if abs(a)<2.6 else 1);r=r-wave*np.sin(u/w*3.6+seed+y*5)*ss(0,.2,k);bot=y0+point*(np.abs(u)/w)+ragged*(tri(u*17+seed)+.6*tri(u*41+seed));return u/w,(y-(y1+y0)/2)/((y1-y0)/2),r,bot
        def f(P): u,v,r,bot=loc(P);return np.maximum(np.maximum(np.abs(u)*w-w,np.abs(r)-thick),np.maximum(P[:,1]-y1,bot-P[:,1])*.85)
        def pt(x):
            u,v,r,b=loc(x['P']);o=paint(u,v,x)
            if fr is not None: k=v<-1+.16;o=np.where(k[:,None],fringe(fr)(u,v,x),o);o=mix(o,INK,(np.abs(v+.84)<.014))
            return o
        lo=np.minimum(c0-np.abs(t)*w,c0+n*flare-np.abs(t)*w)-.05;hi=np.maximum(c0+np.abs(t)*w,c0+n*flare+np.abs(t)*w)+.05;lo[1]=y0-.03;hi[1]=y1+.01;s.m.add(f,pt,s.hang(bone,y1+.02,.22),lo,hi,name='panel');return s
    def skirt(s,y1,y0,paint,r1=.0,flare=.10,a0=-np.pi,a1=np.pi,folds=.024,n=9,thick=.0088,ragged=0,share=.8,slit=None,seed=0,out=.0,hem=None,w=None):
        """a loose sheet around the hips between two angles; y0 may be a function of the angle"""
        out=out+s.__dict__.get('puff',0);rx=s.hw+.022+r1+out;rz=.112*(1+.6*(s.bulk-1))+.026+r1+out;Y0=y0 if callable(y0) else (lambda a:np.full(len(a),y0));wrap=a1-a0>6.2;mid=(a0+a1)/2;half=(a1-a0)/2;low=y0 if not callable(y0) else float(np.min(Y0(np.linspace(a0,a1,60))))
        def loc(P):
            a=np.arctan2(P[:,0]/rx,-(P[:,2]-.006)/rz);k=np.clip((y1-P[:,1])/(y1-low),0,1.2);g=1+flare/.17*k**.85;f=folds*ss(0,.35,k)*sharp(fold(a,P[:,1]*.5,n/2,seed));R=ellr(P,rx*g,rz*g,.006)-f;da=(a-mid+np.pi)%(2*np.pi)-np.pi;return a,k,R,da
        def f(P):
            a,k,R,da=loc(P);bot=Y0(a)+(ragged*(tri(a*3.1+seed)+.7*tri(a*7.3+seed*2)) if ragged else 0);d=np.maximum(np.abs(R)-thick,np.maximum(P[:,1]-y1,(bot-P[:,1])*.8))
            if not wrap: d=np.maximum(d,(np.abs(da)-half)*rx*.9)
            if slit is not None: d=np.maximum(d,((slit[1]*k+.02)-np.abs((a-slit[0]+np.pi)%(2*np.pi)-np.pi))*rx)
            return d
        def pt(x):
            a,k,R,da=loc(x['P']);v=1-2*k;o=paint(da/half,v,x)
            if hem: h=Y0(a);e=(x['P'][:,1]<h+hem[1]);z=tri(a*9+x['P'][:,1]*14);o=np.where(e[:,None],mix(fill(len(a),hem[0]),hem[2],(z<.32)) if len(hem)>2 else fill(len(a),hem[0]),o);o=mix(o,INK,(np.abs(x['P'][:,1]-h-hem[1])<.003))
            return o
        q=rx*(1+flare/.17*1.1)+.05;s.m.add(f,pt,w or s.skirtw(share,y1-.03,max(low,.55)),V(-q,low-.05,-q),V(q,y1+.01,q),name='skirt');return s
    def obi(s,col,y=1.30,h=.052,off=.026,paint=None,line=True):
        rx=.142*s.ww*(s.bulk**.75)+off+.012;rz=s.wd+off+.004;g=lambda P:1+.10*ss(y+.02,y-h,P[:,1])
        s.m.add(lambda P:np.maximum(ellr(P,rx*g(P),rz*g(P),.002)-.004*np.sin(P[:,1]*170+3*th(P))*(1 if line else 0),np.abs(P[:,1]-y)-h),paint or cloth(col),lambda P:s.torso(P),V(-rx-.04,y-h-.01,-rz-.04),V(rx+.04,y+h+.01,rz+.05),name='obi');s.ox,s.oz=rx,rz;return s
    def rope(s,pts,r,col,bone=None,w=None,twist=True,n=22):
        T=Tubes().add(pts,r,n).done();L=np.linalg.norm(np.diff(curve(pts,40),axis=0),axis=1).sum()
        def pt(x): d,_,i,u=T.full(x['P']);z=tri(u*L/r*.30+th(x['P'])*.0+(x['P'][:,0]+x['P'][:,1]+x['P'][:,2])*2/(r*9));o=fill(len(u),col);return mix(o,mul(col,.55),(z<.28)) if twist else o
        s.m.add(T,pt,w or s.rigid(bone),name='rope');return s
    def beads(s,pts,r,cols,bone='chest',n=20,w=None,fine=False,shell=False):
        c=curve(pts,n)
        if w is None and bone=='chest': # lie on the chest and collarbones, never inside them
            g=lambda q:float(min(p.fn(q[None].astype(F))[0] for p in s.m.parts if p.name in('torso','neck','crop','shell','shirt') or p.name is None or 'torso' in str(p.name)))
            for i in range(len(c)):
                for _ in range(10):
                    d_=float(s.t_all(c[i][None].astype(F))[0])
                    if d_>=r*.55: break
                    c[i]=c[i]+V(c[i][0]*1.2,.25 if c[i][1]>1.74 else 0,-1)/np.linalg.norm(V(c[i][0]*1.2,.25 if c[i][1]>1.74 else 0,-1))*(r*.6-d_)
        if shell:
            L=Leaves()
            for i in range(len(c)-1): d=c[i+1]-c[i];L.add(c[i]-d*.1,c[i]+d*.95,r*1.0,r*.75)
            L.done()
            def pt(x): d1,d2,i,uv=L.full(x['P']);o=fill(len(i),cols[0]);return mix(o,mul(cols[0],.55),(np.abs(uv[:,0])<.14))
            s.m.add(L,pt,w or s.rigid(bone),fine=fine);return s
        T=Tubes()
        for i,p in enumerate(c): T.add([p,p+V(0,.0008,0)],r,1)
        T.done();k=np.array([C(q) for q in cols]);s.m.add(T,lambda x:k[T.full(x['P'])[2]%len(k)],w or s.rigid(bone),fine=fine);return s
    # ---- arms
    def armband(s,q,t0,t1,col,off=.009,paint=None,edge=None,soft=True,flat_=False,flare=0):
        for q in q:
            A=s.arm[q];sg=1 if q=='A' else -1;u=s.u*[sg,1,1];S=s.J['shoulder'+q]
            def f(P,A=A,u=u,S=S): t=(P-S)@u;return np.maximum(A(P)-off-flare*ss(t1-.08,t0,t),np.maximum(t0-t,t-t1))
            def pt(x,u=u,S=S):
                t=(x['P']-S)@u;o=paint(x,t) if paint else fill(len(t),col)
                if edge is not None: o=mix(o,edge,((t<t0+.014)|(t>t1-.014)))
                return o
            a=S+u*t0;b=S+u*t1;e=.13*s.am*(1+flare*3);s.m.add(f,pt,s.armw(q),np.minimum(a,b)-e,np.maximum(a,b)+e,soft=soft,name='band')
        return s
    def handwrap(s,q,col,t0=.60,t1=.87,line=.62): # bandaged forearm and palm
        for q in q:
            A=s.arm[q];H=s.hand[q];sg=1 if q=='A' else -1;u=s.u*[sg,1,1];S=s.J['shoulder'+q];side=V(0,0,1)
            def f(P,A=A,H=H,u=u,S=S): t=(P-S)@u;return np.maximum(np.minimum(A(P),H(P))-.007-.0018*np.sin(t*190),np.maximum(t0-t,t-t1))
            def pt(x,u=u,S=S): t=(x['P']-S)@u;k=t*34+.5*np.sin(np.arctan2(x['P'][:,2],x['P'][:,0]));return mix(fill(len(t),col),mul(col,line),((k%1)<.14))
            a=S+u*t0;b=S+u*t1;s.m.add(f,pt,s.armw(q),np.minimum(a,b)-.09*s.am,np.maximum(a,b)+.09*s.am,name='hwrap')
        return s
    def sleeve(s,q,paint,t0=.05,t1=.74,r0=.080,r1=.17,drop=1.2,thick=.0085,folds=.010,hem=None,drape=.55):
        """wide kimono sleeve: opens towards the wrist and hangs below the arm"""
        for q in q:
            sg=1 if q=='A' else -1;u=s.u*[sg,1,1];S=s.J['shoulder'+q];dn=np.cross(V(0,0,1),u)*sg;dn=dn if dn[1]<0 else -dn
            def loc(P,u=u,S=S,dn=dn):
                p=P-S;t=p@u;k=np.clip((t-t0)/(t1-t0),0,1);R=lerp(r0,r1,k**1.5);a=p@dn-R*drape*k*drop;b=p[:,2];an=np.arctan2(b,a);rr=np.hypot(a/(1+(drop-1)*k),b*(1+.35*k));return t,k,rr-R-folds*k*sharp(fold(an,t*.6,4,q=='A')),an
            def f(P,loc=loc): t,k,r,an=loc(P);return np.maximum(np.where(t<t0+.10,r,np.abs(r)-thick)*.85,np.maximum(t0-t,t-t1+.0))
            def pt(x,loc=loc):
                t,k,r,an=loc(x['P']);o=paint(an/np.pi,1-2*k,x)
                if hem is not None: e=t>t1-hem[1];z=tri(an*6/np.pi+t*20);o=np.where(e[:,None],mix(fill(len(t),hem[0]),hem[2] if len(hem)>2 else hem[0],(z<.34)),o);o=mix(o,INK,(np.abs(t-t1+hem[1])<.003))
                return o
            a=S+u*t0;b=S+u*t1;e=r1*(1+drop)+.03;s.m.add(f,pt,s.sleevew(q),np.minimum(a,b)-V(e,e,r1+.05),np.maximum(a,b)+V(e,r1,r1+.05),name='sleeve')
        return s
    def sleevew(s,q):
        g=s.armw(q)
        def f(P):
            o=g(P);sg=1 if q=='A' else -1;t=(P-s.J['shoulder'+q])@(s.u*[sg,1,1]);h=ss(.60,.74,t);  # the cuff stays with the forearm
            for n in('hand','fing'): o[:,IX['elbow'+q]]+=o[:,IX[n+q]];o[:,IX[n+q]]=0
            return o
        return f
    def pad(s,q,r,paint,off=(.02,.03,0),cut=-.15,edge=None,tilt=.35,thick=.013,layers=1,lay=.055): # shoulder guards
        for q in q:
            sg=1 if q=='A' else -1
            for i in range(layers):
                c=s.J['shoulder'+q]+V(sg*(off[0]+.030*i),off[1]-lay*i,off[2]);R=rot(0,0,-sg*tilt*(1+.25*i));E=Prims().ell(c,r,R,k=0);n=R@V(0,1,0)
                def f(P,E=E,c=c,n=n): d=E(P);return np.maximum(np.abs(d+thick)-thick,cut*r[1]-(P-c)@n)
                def pt(x,c=c,n=n,R=R):
                    o=paint(x);h=(x['P']-c)@n
                    return o if edge is None else mix(o,edge,(h<cut*r[1]+.016))
                m=max(r)+.02;s.m.add(f,pt,lambda P,q=q:s.W(P,**{'clav'+q:.35,'shM_'+q:.65}),c-m,c+m,soft=False,name='pad')
        return s
    # ---- cloaks
    def cape(s,paint,y1=1.80,y0=.45,spread=2.2,flare=.16,folds=.022,n=9,ragged=0,thick=.0092,over=True,front=None,seed=0,r=(.0,.0),sh=None):
        """cloth over the shoulders, open in front; spread is the half angle it covers"""
        rx=s.sw+.060+r[0];rz=s.cd+.055+r[1];ys=1.60
        def loc(P):
            a=th(P-V(0,0,.012));y=P[:,1];k=np.clip((ys-y)/(ys-y0),0,1.15);g=1+flare/.2*k**.8;q=np.clip((y-ys)/(y1-ys),0,1);g=g*np.sqrt(np.clip(1-(q*.93)**2,.05,1));back=(np.abs(a)-np.pi)
            f=folds*(.35+k)*sharp(fold(a,y*.4,n/2,seed));return a,y,k,ellr(P,rx*g,rz*g,.012)-f
        sp=spread if callable(spread) else (lambda y:np.full(len(y),spread))
        def f(P):
            a,y,k,R=loc(P);bot=y0+(ragged*(tri(a*2.7+seed)+.8*tri(a*6.1+seed)+.5*tri(a*13)) if ragged else 0);da=np.pi-np.abs(a);edge=(da-sp(y)+(ragged*1.4*tri(y*7+seed) if ragged else 0))*rx*.8;return np.maximum.reduce([np.abs(R)*.82-thick,y-y1,(bot-y)*.8,edge])
        def pt(x): a,y,k,R=loc(x['P']);da=np.pi-np.abs(a);return paint(a,1-2*k,dict(x,da=da/np.maximum(sp(y),1e-3),y=y))
        q=rx*(1+flare/.2)+.06;s.m.add(f,pt,s.capew(1.66,1.02),V(-q,y0-.04,-q),V(q,y1+.02,q),name='cape');return s
    # ---- hair
    def scalp(s,col,off=.014,line=None,line_y=.058,back=-.075,rows=16):
        H=s.H;h=s.hs;c=s.hc
        def reg(P): z=P[:,2]-c[2];y=P[:,1]-c[1];return np.where(z<.02*h,(line_y*h-.35*np.minimum(0,z+.05*h)*0-y+.28*np.maximum(0,np.abs(P[:,0])-.045*h)*-1.0),lerp(line_y*h,back*h,ss(.0,.055*h,z))-y)
        def pt(x): P=x['P'];a=np.arctan2(P[:,0],P[:,1]-c[1]+.02);o=cloth(col)(x);return mix(o,mul(col,.5) if line is None else line,(tri(a*rows/np.pi)<.20))
        lo,hi=H.box();s.m.add(lambda P:(lambda r:np.maximum(H(P)-h*(.0022+(off-.0022)*ss(.0,.050*h,-r)),r*.9))(reg(P)),pt,s.rigid('head'),lo-.02,hi+.03,fine=True,name='scalp');return s
    def roots(s,n,ymin=.03,front=.55,seed=0):
        r=np.random.RandomState(seed);p=FIB(n*3);p=p+r.normal(0,.03,p.shape);p/=np.linalg.norm(p,axis=1)[:,None];y=p[:,1];z=p[:,2];k=(y>ymin+.0)&~((z<-front)&(y<.62));p=p[k];r.shuffle(p);return s.hc+V(0,.035,.018)*s.hs+p[:n]*V(.098,.108,.116)*s.hs,p[:n]
    def locs(s,n=46,length=.42,r=.0135,col=0x241a18,band=0xd8a83a,every=1,wind=(0,-.2,.9),grav=.9,lift=.05,ymin=.02,front=.55,seed=1,tip=None,top=None,vary=.35,stripe=True,curl=.02,front_len=None,at=None,nseg=10,knob=1.):
        """rope hair: grows out of the skull, bends to the wind and falls"""
        rs=np.random.RandomState(seed);R,N=s.roots(n,ymin,front,seed);T=Tubes();h=s.hs;w=V(*wind)
        for i,(p,nn) in enumerate(zip(R,N)):
            L=length*(1-vary*rs.rand());
            if front_len and nn[2]<-.15: L=front_len*(1-.3*rs.rand())
            pts=[p-nn*.012];d=nn*.62+w*.45+V(0,lift*3,0);q=p.copy();st=L/6
            for j in range(6):
                d=d*.62+w*.55*(j+1)/4+V(0,-grav*.16*(j+1),0)+rs.normal(0,curl*4,3)*.25;d/=np.linalg.norm(d);q=q+d*st
                e=(q-s.hc-V(0,.02,.012)*h)/(V(.112,.128,.128)*h);l=np.linalg.norm(e)
                if l<1: q=s.hc+V(0,.02,.012)*h+e/l*V(.112,.128,.128)*h
                # keep clear of the shoulders
                if q[1]<1.80 and abs(q[0])<s.sw and q[2]<s.cd+.04: q[2]=max(q[2],s.cd*.9+.05) if nn[2]>-.1 else min(q[2],-s.cd-.02)
                pts.append(q.copy())
            T.add(pts,[r*.95,r,r*1.02,r*.98,r*.92,r*.98*knob,r*.70],nseg)
        T.done();s.m.add(T,tubepaint(T,col,band,every,stripe=stripe,tip=tip),s.hairw(top=bool(top)),fine=True,name='locs');return s
    def braid(s,pts,r,col,band=None,cuffs=(),n=None,w=None,tail=.05,fine=True):
        """three strand plait drawn as overlapping lobes"""
        c=curve(pts,80);L=np.linalg.norm(np.diff(c,axis=0),axis=1).sum();n=n or int(L/(r*1.05));B=Leaves();ids=[]
        for i in range(n):
            t=i/n;k=t*80;a=c[min(80,int(k))];b=c[min(80,int(k+80/n*1.9))];d=b-a;d/=np.linalg.norm(d)+1e-9;sd=np.cross(d,V(0,0,1));sd/=np.linalg.norm(sd)+1e-9;rr=r*(1-.35*t);sg=1 if i%2 else -1;B.add(a+sd*sg*rr*.75-d*rr*.2,b-sd*sg*rr*.25,rr*.74,rr*.80,n=V(0,.25,1))
        e=c[-1];d=c[-1]-c[-6];d/=np.linalg.norm(d)
        if tail: B.add(e-d*.02,e+d*tail,r*.7,r*.6,n=V(0,.2,1))
        B.done();s.m.add(B,leafpaint(B,[col,mul(col,1.22)],rib=False),w or s.hairw(),fine=fine,name='braid')
        if band is not None and len(cuffs):
            T=Tubes()
            for q in cuffs: i=int(q*78);T.add([c[i],c[i+2]],r*1.12*(1-.35*q),1)
            T.done();s.m.add(T,flat(band),w or s.hairw(),fine=fine,ink=1)
        return s
    def curls(s,n=130,r=.024,out=.03,col=0x1d1514,ymin=-.25,front=.62,seed=2,squash=1.,top=.0,hi_=None,ymax=9):
        rs=np.random.RandomState(seed);R,N=s.roots(n,ymin,front,seed);kk=N[:,1]<ymax;R,N=R[kk],N[kk];T=Tubes();h=s.hs
        for p,nn in zip(R,N):
            o=out*(.6+.8*rs.rand())+top*max(0,nn[1]);c=p+nn*o;t=np.cross(nn,rs.normal(size=3));t/=np.linalg.norm(t);b=np.cross(nn,t);q=r*(.8+.5*rs.rand());T.add([p,p+nn*o*.6,c+t*q,c+nn*q*.9+b*q*.4,c-t*q*.8+nn*q*.6,c-t*q*.3-b*q*.6],[r*.55,r*.62,r*.6,r*.55,r*.5,r*.32],7)
        T.done();s.m.add(T,tubepaint(T,col,stripe=None,tip=hi_),s.hairw(),fine=True,name='curls');return s
    def strands(s,paths,r,col,hi_=None,w=None,ink=.003,seg=10): # ribbons of smooth hair
        T=Tubes()
        for p,rr in paths: T.add(p,rr,seg)
        T.done()
        def pt(x): d1,d2,i,u=T.full(x['P']);o=fill(len(u),col)*(.85+.3*hsh(i))[:,None];o=mix(o,hi_ if hi_ is not None else mul(col,1.9),((np.abs(u-.13-.05*hsh(i,2))<.035))*.55);return mix(o,INK,np.clip(1-(d2-d1)/ink,0,1)*.7)
        s.m.add(T,pt,w or s.hairw(),fine=True,name='strands');return s
    def headband(s,col=0x1c181c,y=.078,h_=.0165,plate_=True,off=.013,tilt=.12,tails=True,tcol=None):
        h=s.hs;c=s.hc;E=Prims().ell(c+V(0,.035,.018)*h,r3((.0955,.103,.113))*h,k=0);k=lambda P:(P[:,1]-c[1]-y*h)+tilt*(P[:,2]-c[2]);b0=c+V(0,.035,.018)*h
        lo,hi=E.box();s.m.add(lambda P:np.maximum(E(P)-off*h,np.abs(k(P))-h_*h),flat(col),s.rigid('head'),lo-.03,hi+.03,fine=True,name='headband')
        if plate_:
            p=c+V(0,y*h+.0135,-.13*h)
            for _ in range(14): p=p+V(0,0,1)*((E(p[None].astype(F))[0]-off*h-.003)*.8)
            R=rot(-.34,0,0);X=.056*h;Yh=.0215*h
            def f(P):
                q=(P-p)@R;q=q.copy();q[:,2]=q[:,2]-q[:,0]**2*4.6;a=np.abs(q)-V(X-.004,Yh-.004,.0045);return np.linalg.norm(np.maximum(a,0),axis=1)+np.minimum(a.max(1),0)-.004
            s.m.add(f,lambda x:plate(((x['P']-p)@R)[:,0]/X,((x['P']-p)@R)[:,1]/Yh),s.rigid('head'),p-V(X+.01,Yh+.02,.03),p+V(X+.01,Yh+.02,.05),fine=True,soft=False,name='plate')
        if tails:
            b=c+V(0,(y-.045)*h,.142*h);T=Leaves()
            for sg in(-1,1): T.add(b,b+V(sg*.055,-.17,.045),.022,.008,n=(0,.2,1))
            T.done();s.m.add(T,flat(tcol or col),s.hairw(),fine=True)
        return s
    def discs(s,col=0xe0b040,r=.036,q=(-1,1)):
        for g in q:
            c=s.hc+V(g*.112*s.hs,-.036*s.hs-r*.9,.0);n=V(g,0,0)
            f=lambda P,c=c:np.maximum(np.hypot(P[:,1]-c[1],P[:,2]-c[2])-r,np.abs(P[:,0]-c[0])-.0065)
            def pt(x,c=c): y=(x['P'][:,1]-c[1])/r;z=(x['P'][:,2]-c[2])/r;d=np.hypot(y,z);t=np.arctan2(y,z)/(2*np.pi);return mix(fill(len(y),col),mul(col,.35),((np.abs((d*2.4-t)%1-.5)<.16)&(d<.92)))
            s.m.add(f,pt,s.rigid('head'),c-V(.02,r+.01,r+.01),c+V(.02,r+.01,r+.01),fine=True,soft=False,name='disc')
        return s
    def hoops(s,col=0xe0b040,r=.026,t=.0042,drop=.030,q=(-1,1),spiral=False):
        T=Tubes()
        for g in q:
            c=s.hc+V(g*.106*s.hs,-.036*s.hs-drop,.006)
            T.add([c+V(g*.012*math.sin(a)*0+g*.004,math.cos(a)*r,math.sin(a)*r) for a in np.linspace(0,2*np.pi,11)],t,20)
            if spiral: T.add([c+V(g*.006,math.cos(a)*r*(1-a/14),math.sin(a)*r*(1-a/14)) for a in np.linspace(0,12,20)],t*1.1,40)
        T.done();s.m.add(T,flat(col),s.rigid('head'),fine=True,name='hoops');return s
    def flower(s,c,r,col,heart,nrm,bone='head',fine=True):
        L=Leaves();c=np.array(c,float);n=np.array(nrm,float);n/=np.linalg.norm(n);a=np.cross(n,V(0,1,.1));a/=np.linalg.norm(a);b=np.cross(n,a)
        for i in range(5): t=i*2*np.pi/5;d=a*math.cos(t)+b*math.sin(t);L.add(c-d*r*.05,c+d*r+n*r*.22,r*.44,r*.13,n=n)
        L.add(c,c+n*r*.8,r*.12,r*.12,n=a);L.done()
        def pt(x): d1,d2,i,uv=L.full(x['P']);o=fill(len(i),col);o=mix(o,mul(col,.72),(np.abs(uv[:,0])<.10));o=mix(o,heart,((uv[:,1]<-.45)|(i==5)));return mix(o,INK,np.clip(1-(d2-d1)/.003,0,1)*.6)
        s.m.add(L,pt,s.rigid(bone),fine=fine,soft=False);return s
    def leaves(s,items,cols,w,fine=False,**k): # items: (root,tip,width[,thick[,normal]])
        L=Leaves()
        for i in items: L.add(*i)
        L.done();s.m.add(L,leafpaint(L,cols,**k),w,fine=fine,name='leaves');return s
    def coral(s,base,dir_,size,col=0xe8452c,bone='chest',seed=1,r=.014,w=None):
        rs=np.random.RandomState(seed);T=Tubes()
        def grow(p,d,l,rr,k):
            q=p+d*l+rs.normal(0,.08,3)*l;T.add([p,(p+q)/2+rs.normal(0,.10,3)*l,q],[rr,rr*.85],4,i=0)
            if k:
                for j in range(2+(rs.rand()>.5)): e=d+rs.normal(0,.55,3);e/=np.linalg.norm(e);grow(q if j else (p+q)/2,e,l*.72,rr*.80,k-1)
        d=np.array(dir_,float);d/=np.linalg.norm(d);grow(np.array(base,float),d,size*.40,r,3);T.done()
        s.m.add(T,lambda x:mix(fill(len(x['P']),col),mul(col,1.5),(np.sin(x['P'][:,0]*170)*np.sin(x['P'][:,1]*160)*np.sin(x['P'][:,2]*150)>.35)*.6),w or s.rigid(bone),soft=False,name='coral');return s
    def crystals(s,q,t0=.42,t1=.86,cols=(0x2fd89a,0x17a878,0x7af0c0),n=34,seed=3):
        for q in q:
            sg=1 if q=='A' else -1;u=s.u*[sg,1,1];S=s.J['shoulder'+q];rs=np.random.RandomState(seed);L=Leaves();a0=np.cross(u,V(0,0,1))
            for i in range(n):
                t=lerp(t0,t1,(i+.5)/n);a=i*2.4;d=a0*math.cos(a)+V(0,0,1)*math.sin(a);p=S+u*t+d*.026;L.add(p+u*.02,p-u*(.085+.05*rs.rand())+d*(.048+.02*rs.rand()),.022,.014,n=d)
            L.done();s.m.add(L,leafpaint(L,cols,rib=False,tip=0xc8ffe8,glow=.30),s.armw(q),soft=False,name='crystal')
        return s
    def build(s,**k): return bake(s.m,facebox=s.fbox,**k)
