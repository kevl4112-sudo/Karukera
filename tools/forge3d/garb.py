"""The wardrobe of the second generation: hands, feet, ears, hair and garments cut from grids around the anatomy of body.py."""
from visage import *
# ------------------------------------------------------------------ paint
_FT=None
def facets(x,y,seed=0.,sx=.066,sy=.150):
    """how the sheets paint a fold: the cloth breaks into tall flat planes, each a step lighter or darker. Returns the tone (-1..1) and the crease between two planes"""
    global _FT
    if _FT is None:
        rs=np.random.RandomState(11);g=np.stack(np.meshgrid(np.arange(-34,35),np.arange(-14,30)),-1).reshape(-1,2).astype(float);g[:,0]+=.5*(g[:,1]%2);g+=rs.uniform(-.36,.36,g.shape);_FT=(cKDTree(g),g,np.array([-1.,-.6,-.25,0,0,.2,.5,.9])[rs.randint(0,8,len(g))])
    T_,g,tone=_FT;u=x/sx+seed*1.37;v=y/sy+seed*.71;u=u+.35*np.sin(v*1.9+seed);d,i=T_.query(np.stack([u,v],1),k=2,workers=1);w=np.linalg.norm(g[i[:,0]]-g[i[:,1]],axis=1);e=(d[:,1]**2-d[:,0]**2)/(2*w+1e-9);k=.5+.5*np.clip(e/.05,0,1);a,b=tone[i[:,0]],tone[i[:,1]];return a*k+b*(1-k),e*sx*np.clip(np.abs(a-b)-1.05,0,.4)*2.5+9*(np.abs(a-b)<1.05)
def fab(base,trim=None,tw=.0,line=None,folds=1.,dirs=(0.,1.),stitch=False,weave=0.,over=None,seed=0,grad=0.,hem=None,mat=1,ends=False,ao=1.,fs=1.):
    """painted cloth: a clean colour (or a print) broken into flat planes of light and shade, a plain border with a thin dark line beside it.
    ends=True keeps the border to the two short ends (hem and cuff) of an open sheet; fs scales the planes"""
    def f(q):
        x,y,P=q['x'],q['t'],q['P'];n=len(x);glow=None;m_=None
        if callable(base):
            o=base(q)
            if isinstance(o,tuple): o,glow=o
            if isinstance(o,dict): m_=o.get('mat');o=o['rgb']
            o=np.array(o,float)
        else: o=fill(n,base)
        if over: o=over(q,o)
        if grad: o=o*(1-grad*(q['v']-.4))[:,None]
        e=np.minimum(q['v'],1-q['v'])*q['Lv'] if ends else q['e']
        if trim is not None:
            m=aaw(e-tw,q);tc=(trim(q) if callable(trim) else fill(n,trim));tc=tc*(1+.07*ss(tw*.55,tw*.95,e)-.07*ss(tw*.30,0,e))[:,None];o=o*(1-m[:,None])+tc*m[:,None];o=mix(o,o*.42,aaw(np.abs(e-tw)-.0010,q)*.85)
            if line is not None: o=mix(o,line,aaw(np.abs(e-tw-.0052)-.0011,q))
        if folds:
            a,b=dirs;w=x*b+y*a;l=y*b-x*a;k,c=facets(w,l,seed,.066*fs,.150*fs);k=k*folds;o=o*(1+np.where(k<0,.24*k,.11*k))[:,None]*(1+np.minimum(k,0)[:,None]*np.array([[.03,.04,-.05]]));o=mix(o,o*.60,aaw(c-.0010,q)*.55*min(1.,folds))
        r=dict(rgb=o,mat=np.full(n,mat) if m_ is None else m_,ao=ao)
        if glow is not None: r['mat']=np.where(glow>.25,5,r['mat'])
        return r
    return f
def steel(base=0x8f8b96,rim=0xcfc7c6,bw=.0095,art=None,wear=1.,seed=0,dark=.70,mat=3,streak=1.):
    """hand painted plate: brushed bands, a bright bevel, chipped edges, an engraved line inside the border"""
    def f(q):
        x,y,e,P=q['x'],q['t'],q['e'],q['P'];n=len(x);g=.5+.5*np.sin(x*31+seed*2.2+1.3*np.sin(y*13+seed));o=fill(n,base)*(1+.13*streak*(ss(.55,.75,g)-ss(.45,.2,g)*.8)+(.05*np.sin(x*410+3*np.sin(y*37)) if mat==3 and streak>0 else 0))[:,None];o=o*(1.06-.16*q['v'])[:,None];sp=.45+.3*ss(.55,.75,g)
        o=mix(o,mul(base,dark),aaw(np.abs(e-bw-.0016)-.0012,q))
        if art is not None: o=art(q,o)
        k=noise(P,60,seed);r=mix(fill(n,rim),mul(rim,.66),ss(.35,.6,k)*.75);m=aaw(e-bw,q);o=o*(1-m[:,None])+r*m[:,None];o=mix(o,0xf6f0ea,aaw(e-.0018,q)*(k<.25)*.75)
        if wear: # scratches: short bright cuts with a dark lip
            rs=np.random.RandomState(int(seed*7+3));Lu,Lv=q['Lu'],q['Lv']
            for _ in range(int(3+wear*70*(Lu*Lv)**.5)):
                a=np.array([(rs.rand()-.5)*Lu*.86,rs.rand()*Lv]);d=rs.normal(size=2);d=d/np.linalg.norm(d)*rs.uniform(.004,.020);dd=seg(x,y,a,a+d);o=mix(o,mul(base,.60),aaw(seg(x,y,a+[.0009,.0009],a+d+[.0009,.0009])-.0006,q)*.8);o=mix(o,0xe6dfdc,aaw(dd-.0005,q)*.85)
        return dict(rgb=o,spec=sp,mat=np.full(n,mat))
    return f
def rope_paint(col,n=1.): return lambda q:(lambda z:dict(rgb=mix(mix(fill(len(z),col),mul(col,.42),(z<.17)),mul(col,1.32),(z>.60)&(z<.80))))(tri(q['s']/q['Lu']*1.+q['t']/q['Lu']*.55*n))
def lerpc(q,a,b,t): return C(a)*(1-t[:,None])+C(b)*t[:,None]
def madras3(a=0x7d2036,b=0x1c1a24,c=0xe3b24a,d=0xd9cdb8,s=1.):
    """the woven check of the islands, drawn thread by thread in metres"""
    def f(q,o=None):
        x,y=q['s']*s,q['t']*s;o=fill(len(x),a)
        for z in (x,y): w=(z/.052)%1;o=mix(o,b,aaw(np.abs(w-.30)-.13,dict(px=q['px']*.052))*.62);o=mix(o,c,aaw(np.abs(w-.66)-.050,dict(px=q['px']*.052))*.80);o=mix(o,d,aaw(np.abs(w-.80)-.016,dict(px=q['px']*.052))*.80);o=mix(o,c,aaw(np.abs(w-.06)-.014,dict(px=q['px']*.052))*.7)
        return o*(1+.05*np.where((np.floor(x*420)+np.floor(y*420))%2>0,1,-1))[:,None]
    return f
class Garb(Forge3):
    def __init__(s,fig):
        super().__init__(fig);J=s.J;s.headat=V(0,J['neck'][1]+.07,0);s.slim=.97;s.f_hand()
    def both(s,n,parent,p,ang=0.):
        for q,g in (('A',1),('B',-1)): s.place[n+q]=(parent+q if parent+q in IX else parent,V(p[0]*g,p[1],p[2]),ang*g)
    # ---- rays around the body
    def around(s,sdf,C_,thetas,off,el=0.,r=.5,inner=.002):
        C_=np.asarray(C_,float);T_=np.asarray(thetas,float);T_=np.broadcast_to(T_ if T_.ndim==2 else T_[None],(len(C_),T_.shape[-1]));e=np.broadcast_to(np.asarray(el,float).reshape(-1,1),T_.shape);D=np.stack([np.sin(T_)*np.cos(e),np.sin(e),-np.cos(T_)*np.cos(e)],-1);return cast(sdf,C_[:,None],D,r,off,inner),D
    def arm(s,sdf,ts,nu,off,q='A',r=.2,th0=-np.pi/2,span=2*np.pi):
        """rings around the straight arm; angle 0 is the front, a quarter turn is the outside / back of the hand"""
        S=s.J['shoulder'+q];u=s.fig.u;b=V(math.cos(math.radians(38)),math.sin(math.radians(38)),0);f=V(0,0,-1);a=np.linspace(th0,th0+span,nu+1) if np.ndim(nu)==0 else np.asarray(nu,float);ts=np.asarray(ts,float);C_=S+u*ts[:,None];D=f*np.cos(a)[:,None]+b*np.sin(a)[:,None];D=np.repeat(D[None],len(ts),0);P=cast(sdf,C_[:,None],D,r,off,.001);return P,D
    def armw(s,q='A'):
        g=s.fig.armw(q);sg=1 if q=='A' else -1
        def f(P):
            o=g(P);t=(P-s.J['shoulder'+q])@(s.fig.u*[sg,1,1]);k=ss(.46,.68,t);e=o[:,IX['elbow'+q]].copy();o[:,IX['elbow'+q]]=e*(1-k);o[:,IX['tw'+q]]+=e*k;return o
        return f
    def legc(s,ys,q='A'):
        H,K,A=[s.J[k+q] for k in('hip','knee','ankle')];y=np.asarray(ys,float);return np.stack([np.interp(y,[A[1],K[1],1.12],[A[0],K[0],.092]),y,np.interp(y,[A[1],K[1],1.12],[A[2],.0,.0])],1)
    # ---- hands: four fingers and a thumb, each a tube with loops at the joints
    def f_hand(s):
        f=s.fig;Wr=s.J['wristA'];hz=1.06*(f.am/1.16)**.4*(1. if not f.fem else .92);u=f.u;b=V(math.cos(math.radians(38)),math.sin(math.radians(38)),0);w=V(0,0,-1);s.hz=hz;s.hu,s.hb,s.hf=u,b,w;h=lambda t,z,o=0:Wr+u*t*hz+w*z*hz+b*o*hz;s.hp=h
        K=h(.098,0,.004);
        for q,g in (('A',1),('B',-1)): s.J['knuck'+q]=K*[g,1,1];s.fig.m.joints['knuck'+q]=list(K*[g,1,1])
        ang=math.radians(38);s.fing={}
        for n,z,l,sp in (('ix',.0300,.078,.05),('mi',.0098,.086,.012),('ri',-.0110,.080,-.03),('pi',-.0305,.063,-.09)):
            base=h(.092 if n!='pi' else .084,z,.002);d=u+w*sp;ps=[base];a=0
            for k,(ph,bend) in enumerate(((.47,.10),(.29,.20),(.24,.20))): a+=bend;v=norm(d*math.cos(a)-b*math.sin(a));ps.append(ps[-1]+v*l*ph*hz)
            s.fing[n]=ps
        t0=h(.026,.024,-.012);d1=norm(u*.70+w*.66-b*.30);d2=norm(u*.86+w*.42-b*.34);d3=norm(u*.92+w*.26-b*.36);s.fing['th']=[t0,t0+d1*.034*hz,t0+d1*.034*hz+d2*.036*hz,t0+d1*.034*hz+d2*.036*hz+d3*.030*hz]
        s.both('ixa','hand',s.fing['ix'][0],ang);s.both('ixb','ixa',s.fing['ix'][1],ang);s.both('fgb','fing',s.fing['ri'][1],ang);s.both('tha','hand',s.fing['th'][1],ang);s.both('thb','tha',s.fing['th'][2],ang)
        E=s.J['elbowA'];s.both('tw','elbow',E+u*.17,ang)
        H=Prims();H.cone(Wr-u*.03,h(.02,0),.027*hz,.028*hz,k=0);R=np.stack([b,-u,-w],1)
        H.ell(h(.058,.000,.002),(.0170*hz,.052*hz,.0440*hz),R,k=.016);H.ell(h(.046,.026,-.010),(.0150*hz,.034*hz,.018*hz),R,k=.014);H.ell(h(.050,-.022,-.009),(.0135*hz,.036*hz,.016*hz),R,k=.014)
        for n in('ix','mi','ri','pi'): H.cone(h(.055,{'ix':.027,'mi':.009,'ri':-.010,'pi':-.027}[n],.004),s.fing[n][0],.0125*hz,.0118*hz,k=.010)
        H.cone(s.fing['th'][0],s.fing['th'][1],.0150*hz,.0130*hz,k=.014);s.palm=H
        s.rad={'ix':.0100,'mi':.0104,'ri':.0098,'pi':.0086,'th':.0114}
    def fingw(s,n):
        a,b,root={'ix':('ixaA','ixbA','handA'),'mi':('ixaA','ixbA','handA'),'th':('thaA','thbA','handA')}.get(n,('fingA','fgbA','handA'));p=s.fing[n];k0,k1=(1,2) if n=='th' else (0,1);d=norm(p[k0+1]-p[k0]);d2=norm(p[k1+1]-p[k1])
        def f(P): x=(P-p[k0])@d;y=(P-p[k1])@d2;i=ss(-.010,.004,x);j=ss(-.006,.007,y);o=np.zeros((len(P),len(BONES)));o[:,IX[root]]=1-i;o[:,IX[a]]=i*(1-j);o[:,IX[b]]=i*j;return o
        return f
    def hands(s,skin,nail=None,glove=None,gp=None,upto=.80,back=None):
        """glove: paint for a fingerless glove that covers the palm and the first phalanx"""
        hz=s.hz
        def fl(P): x=np.clip(P,0,1);return x
        for n in('ix','mi','ri','pi','th'):
            p=np.array(s.fing[n]);r=s.rad[n]*hz;c=[];rr=[];L=len(p)-1
            for k in range(L):
                for t,m in ((0,1.06 if k else 1.10),(.22,.97),(.62,.94)) if k<L-1 else ((0,1.03),(.25,.96),(.62,.97),(.86,.86)): c.append(p[k]+(p[k+1]-p[k])*t);rr.append(r*m*(1-.075*(k+t)))
            c.append(p[-1]);rr.append(r*.56);c=np.array(c);c[0]-=norm(p[1]-p[0])*.012
            def fp(q,n=n):
                o=skin(q)['rgb'];d=-(s.hb if n!='th' else norm(s.hb*.75+s.hf*.60));u=norm(p[-1]-p[-2]);t=(q['P']-p[-1])@u;m=(q['N']@(-d)>.62)&(t>-.0135*hz)&(t<-.001*hz);o=mix(o,mul(o.mean(0),1.24),m*1.);o=mix(o,mul(o.mean(0),.62),((q['N']@(-d)>.5)&(np.abs(t+.0140*hz)<.0010))*.9)
                for k in (1,2)[:len(p)-2]: x=(q['P']-p[k])@norm(p[k+1]-p[k-1]);o=mix(o,mul(o.mean(0),.72),((np.abs(x)<.0008)|(np.abs(x-.0030)<.0006))*(q['N']@(-d)>.2)*.7)
                return dict(rgb=o,ink=.55)
            s.tube(c,rr,fp,s.fingw(n),8,'skin',up=-s.hb,caps=(0,.5),name='finger_'+n,dens=1.5,ink=.55,flat=.96)
            if glove: # the cut edge of the glove around each finger
                k=1 if n=='th' else 0;a=p[k]-norm(p[1]-p[0])*.010;b_=p[k]+(p[k+1]-p[k])*.62;cc=np.array([a,a*.5+b_*.5,b_]);s_=[r*1.24,r*1.16,r*1.17];E1,E2,T_=s.frames(cc,-s.hb);an=np.linspace(0,2*np.pi,9);P=cc[:,None]+(E1[:,None]*np.cos(an)[None,:,None]+E2[:,None]*np.sin(an)[None,:,None])*np.array(s_)[:,None,None];P[:,-1]=P[:,0];s.sheet(P,.0034,glove,s.fingw(n),P-cc[:,None],'leather',name='cuff_'+n,wrap=True,inner=False,ink=.7,dens=1.2)
        ts=np.array([-.034,-.012,.010,.030,.052,.074,.092,.103])*hz+.77;sd=s.palm;P,D=s.arm(sd,ts,16,.0032 if glove else 0.);w=s.armw()
        def pw(P): o=w(P);h=IX['handA'];o[:,h]+=o[:,IX['fingA']];o[:,IX['fingA']]=0;return o
        N=s.sdfn(sd,P);s.surf(P,glove or (lambda q:dict(skin(q),ink=.6)),pw,D,'leather' if glove else 'skin',wrap=True,name='palm',dens=1.25,N=N,ink=.7)
        c=P[-1,:-1].mean(0);s.surf(np.stack([P[-1],P[-1]*.5+c*.5+s.hu*.002,np.repeat(c[None],P.shape[1],0)+s.hu*.003]),glove or skin,pw,np.zeros((3,P.shape[1],3))+s.hu,'leather' if glove else 'skin',wrap=True,name='palmcap',dens=.5)
    def sdfn(s,sdf,P,e=.004): sh=P.shape;Q=P.reshape(-1,3);return norm(np.stack([sdf(Q+V(*(e*(np.arange(3)==i))))-sdf(Q-V(*(e*(np.arange(3)==i)))) for i in range(3)],1)).reshape(sh)
    # ---- feet
    def foot_frame(s): A=s.J['ankleA'];return lambda x,y,z:V(A[0]+x-z*.10,y,z)
    def sole(s,paint,h=.034,grow=1.,tread=True,heel=.0):
        F=s.foot_frame();z=np.array([.098,.094,.075,.040,.000,-.045,-.090,-.130,-.165,-.193,-.212,-.219]);wi=np.array([.006,.026,.041,.045,.043,.044,.052,.056,.054,.045,.028,.006])*1.04*grow;we=np.array([.006,.026,.041,.044,.042,.044,.052,.056,.052,.040,.022,.004])*1.04*grow
        rim=[(a,b) for a,b in zip(wi,z)]+[(-a,b) for a,b in zip(we[::-1],z[::-1])];rim.append(rim[0]);R=np.array(rim);R=curve(np.vstack([R]),48);R[-1]=R[0];rows=[]
        for y,g in ((0,.93),(.004,1.),(h*.52,1.),(h*.56,.975),(h*.62,.975),(h*.66,1.01),(h,1.0),(h+.002,.93)):
            t=1-(.05*((np.arange(49)%4)<2)*(y<h*.55) if tread else 0);lift=np.clip(-(R[:,1]+.13)/.09,0,1)**2*.012;rows.append(np.array([F(a*g*k,y+l,(b+.06)*g*(1-(1-k)*.4)-.06) for (a,b),k,l in zip(R,t,lift)]))
        P=np.array(rows);P[:,-1]=P[:,0];c=P[3].mean(0);W=s.footw();s.surf(P,paint,W,P-c,'leather',wrap=True,name='sole',dens=.8)
        for r,o in ((P[-1],V(0,1,0)),(P[0],V(0,-1,0))): m=r[:-1].mean(0);s.surf(np.stack([r,(r+m*1.)*.5*[1,1,1],np.repeat(m[None],49,0)*[1,1,1]]),paint,W,np.zeros((3,49,3))+o,'leather',wrap=True,name='insole',dens=.45)
    def footw(s):
        def f(P): e=ss(.165,.105,P[:,1]);t=ss(-.095,-.140,P[:,2])*e;o=np.zeros((len(P),len(BONES)));o[:,IX['kneeA']]=1-e;o[:,IX['footA']]=e*(1-t);o[:,IX['toeA']]=t;return o
        return f
    def toes(s,skin,y=.036):
        F=s.foot_frame();W=s.footw()
        for i in range(5):
            x=-(.036-.0185*i)*1.02;r=(.0155,.0118,.0112,.0104,.0094)[i];z0=-.140+.004*i;z1=-.200+.0088*i*(1+.12*i);c=np.array([F(x*.9,y+r*1.2,z0),F(x*.98,y+r*1.35,z0*.55+z1*.45),F(x*1.02,y+r*.95,z1*.9+z0*.1),F(x*1.03,y+r*.72,z1)])
            def tp(q,z1=z1): o=skin(q)['rgb'];m=(q['N'][:,1]>.55)&(q['P'][:,2]<z1+.012)&(q['P'][:,2]>z1-.004);return dict(rgb=mix(o,mul(o.mean(0),1.22),m*1.),ink=.55)
            s.tube(c,[r*.95,r*1.05,r*1.0,r*.86],tp,W,8,'skin',up=(0,1,0),caps=(0,.7),name='toe',ink=.55,dens=1.3)
    # ---- ear: a bowl with a folded rim
    def ear(s,skin,z=-.002,y=-.012,k=1.55):
        h=s.fig.hs*k;c=s.fig.hc+V(.1030*s.fig.hs*s.slim,y*s.fig.hs,z*s.fig.hs);a=np.linspace(0,2*np.pi,17);ox=np.cos(a)*(.0185+.0040*np.sin(a))+.003*np.sin(a);oy=np.sin(a)*.0315-.002*np.cos(a);tilt=.98;R=rot(0,-tilt,0)
        rows=[]
        for r,d in ((.0,-.0010),(.38,-.0030),(.62,.0005),(.76,.0042),(.90,.0078),(1.0,.0070),(1.06,.0025),(1.0,-.0030),(.80,-.0080)):
            x=ox*r;yy=oy*r-.002*(1-r);rows.append(c+(R@np.stack([d+.0+0*x+.0022*(r>.3)*(r<.8)*np.cos(a*2+.6),yy,-x*1.0+.0085],0)).T*h)
        P=np.array(rows);P[:,-1]=P[:,0]
        def ep(q): o=skin(q)['rgb'];r=q['v'];return dict(rgb=mix(o,mul(o.mean(0),.55),ss(.30,.10,r)*.85),ink=.45)
        N=gnormal(P,True);N=N*np.sign((N[4]*V(1,0,-.2)).sum());s.surf(P,ep,s.w1(head=1),N,'skin',wrap=True,name='ear',N=N,ink=.45,dens=1.4)
    def neck(s,skin,y0=1.80,y1=None):
        c=s.fig.hc;y1=y1 or c[1]-.045*s.fig.hs;ys=np.linspace(y0,y1,7);r=.061*(s.fig.bulk**.7) if not s.fig.fem else .047;P=[];a=np.linspace(np.pi,3*np.pi,19)
        for y in ys: k=(y-y0)/(y1-y0);z=lerp(.020,.012,k);P.append(np.stack([np.sin(a)*r*(1.06-.05*k),0*a+y,z-np.cos(a)*r*(1.02+.02*k)],1))
        P=np.array(P);P[:,-1]=P[:,0]
        def W(P): t=ss(1.86,1.93,P[:,1]);o=np.zeros((len(P),len(BONES)));o[:,IX['neck']]=1-t;o[:,IX['head']]=t;return o
        s.surf(P,skin,W,P-P.mean(1,keepdims=True),'skin',wrap=True,name='neck')
    # ---- hair
    def dirs(s,X,Y): t=X/R0;y0=np.clip(Y,YA,YB);el=(Y-y0)/R0;return np.stack([np.sin(t)*np.cos(el),np.sin(el),-np.cos(t)*np.cos(el)],-1),np.stack([0*X,y0,0*X],-1)
    def cap(s,vis,line,knot,rows,paint,off=.010,depth=.0045,nv=9,name='cap',ridge=4,W=None):
        """hair combed from the hairline to a knot in raised rows; line = hairline on the face plane from the forehead to the nape (one side)"""
        h=s.fig.hs*V(s.slim,1,1);c=s.fig.hc;L=np.array(line,float);d=np.hstack([0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]);n=rows*ridge;t=np.linspace(0,d[-1],n//2+1);Xh=np.interp(t,d,L[:,0]);Yh=np.interp(t,d,L[:,1]);X=np.hstack([Xh,-Xh[-2::-1]]);Y=np.hstack([Yh,Yh[-2::-1]]);D,O=s.dirs(X,Y);A=cast(vis.H,O,D,.2,.0006);C0=V(0,.02,.012);K=np.array(knot,float);kd=norm(K-C0);P=[];vv=np.linspace(0,1,nv)**1.15
        for v in vv:
            q=norm(norm(A-C0)*(1-v)+kd*v*1.);
            if v>0:
                om=np.arccos(np.clip((norm(A-C0)*kd).sum(1),-1,1));q=(np.sin((1-v)*om)[:,None]*norm(A-C0)+np.sin(v*om)[:,None]*kd)/np.sin(om)[:,None]
            i=np.arange(len(X));r=np.abs(np.sin(np.pi*i/ridge))**.75;o=off*(1-np.exp(-v*9))+depth*r*ss(0,.10,v)*(1-.35*v);o=o+.010*ss(.75,1,v)
            p=A if v==0 else cast(vis.H,np.repeat(C0[None],len(q),0),q,.24,o);P.append(p*h+c)
        P=np.array(P);P[:,-1]=P[:,0];return s.surf(P,paint,W or s.w1(head=1),P-(c+C0*h),'hair',wrap=True,name=name,dens=1.35)
    def lock(s,pts,r,paint,W,nu=8,n=12,name='loc',twist=1.,tip=.62,flat=1.,dens=1.,**k):
        c=curve(pts,n);t=np.linspace(0,1,n+1);rr=r*np.interp(t,[0,.12,.55,.9,1],[.82,1,1.04,.92,tip]);return s.tube(c,rr,paint,W,nu,'hair',caps=(0,.75),name=name,flat=flat,dens=dens,shape=(lambda u,a:1+.050*twist*np.sin(a*2+u*34)),**k)
    def cuff(s,pts,t,r,paint,W,n=60,l=.016,nu=8):
        c=curve(pts,n);i=int(t*n);p=c[i];d=norm(c[min(n,i+1)]-c[max(0,i-1)]);C_=np.array([p-d*l*.5,p-d*l*.42,p+d*l*.42,p+d*l*.5]);return s.tube(C_,[r*.92,r*1.1,r*1.1,r*.92],paint,W,nu,'metal',name='cuff',low=2)
    # ---- plates and panels cut on a developed surface
    def rows(s,n,b,L): b=min(b/L,.24);return np.hstack([0,b*.86,b*1.12,np.linspace(b*1.12,1-b*1.12,n)[1:-1],1-b*1.12,1-b*.86,1])
    def plate(s,at,lu,lv,nu,nv,thick,paint,W,out,bw=.0095,rise=.0035,name='plate',**k):
        """at(u,v,lift) -> points; a raised border runs all the way round"""
        us=s.rows(nu,bw,lu);vs=s.rows(nv,bw,lv);U,Q=np.meshgrid(us,vs);J,I=U.shape;j,i=np.mgrid[0:J,0:I];bd=(np.minimum(np.minimum(i,I-1-i),np.minimum(j,J-1-j))<=1);return s.sheet(at(U,Q,np.where(bd,rise,0.)),thick,paint,W,out,k.pop('mat','metal'),name=name,**k)
    def gem(s,c,n,up,w,h,d,paint,core,W,frame=.26,name='gem',core_mat='metal'):
        """a forged diamond: a bevelled frame around a faceted stud, flat on each of its four sides"""
        n=norm(np.array(n,float));y=np.array(up,float);y=norm(y-n*(y@n));x=np.cross(y,n);k=[(0,1),(1,0),(0,-1),(-1,0)];rows=[(1.0,-.6),(1.0,.55),(.90,1.),(1-frame+.06,1.),(1-frame,.35)];co=[(1-frame-.02,.30),(0.,1.55)]
        for a in range(4):
            p,q=np.array(k[a],float),np.array(k[(a+1)%4],float);f=lambda R:np.array([[c+x*(e[0]*r*w)+y*(e[1]*r*h)+n*(z*d) for e in (p,(p+q)/2,q)] for r,z in R]);o=norm(x*(p+q)[0]+y*(p+q)[1]+n*1.2)
            for R,pt,m in ((rows,paint,'metal'),(co,core,core_mat)): P=f(R);s.surf(P,pt,W,np.zeros_like(P)+o,m,name=name,low=2,dens=1.2)
    def rivets(s,pts,W,paint,r=.0058,h=.0042):
        for p,n in pts: s.dome(np.array(p),n,r,h,paint,W,name='rivet',nu=6,nv=2,low=1,dens=.8)
    def ell(s,rx,rz,cz=.006): return lambda t,g,y:np.stack([np.sin(t)*rx*g,y,cz-np.cos(t)*rz*g],-1)
    def closed(s,C_,r,paint,W,nu=8,shape=None,**k): return s.tube(np.vstack([C_,C_[:1]]) if np.linalg.norm(C_[0]-C_[-1])>1e-6 else C_,r,paint,W,nu,shape=shape,**k)
