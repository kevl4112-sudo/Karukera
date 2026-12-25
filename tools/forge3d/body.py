"""Anatomy, rig weights and the shared wardrobe."""
from paint import *
BASE=['rig','spine','head','armB','armA','elbowB','elbowA','handB','handA','fingB','fingA','legB','legA','kneeB','kneeA','footB','footA','sash','hair0','hair1','hair2','flapB','flapA']
EXTRA=['hips','chest','neck','clavB','clavA','toeB','toeA','shM_B','shM_A','elM_B','elM_A','hiM_B','hiM_A','knM_B','knM_A','cape0','cape1']
BONES=BASE+EXTRA;IX={b:i for i,b in enumerate(BONES)}
class Fig:
    """One fighter: proportions in, a dressed model out."""
    def __init__(s,skin,fem=False,sw=None,bulk=1.,arm=1.,leg=1.,waist=1.,head=1.12,muscle=1.,**face):
        s.skin=skin;s.fem=fem;s.sw=sw or (.172 if fem else .228);s.bulk=bulk;s.am=arm*(.84 if fem else 1.16);s.lm=leg*(1.06 if fem else 1.10);s.ww=waist*(.80 if fem else 1);s.hs=head;s.mu=muscle*(.55 if fem else 1);s.face=dict(face,skin=skin,fem=fem)
        s.shy=1.735+(.015 if bulk>1.2 else 0);a=math.radians(38);u=V(math.sin(a),-math.cos(a),0);J={}
        for q,sg in (('A',1),('B',-1)):
            f=V(sg,1,1);S=V(s.sw,s.shy,.01);E=S+u*.415;W=E+u*.355;K=W+u*.105
            J['shoulder'+q]=S*f;J['elbow'+q]=E*f;J['wrist'+q]=W*f;J['knuck'+q]=K*f;J['hip'+q]=V(.098*(1+.25*(bulk-1)),1.16,0)*f;J['knee'+q]=V(.128*(1+.3*(bulk-1)),.605,-.005)*f;J['ankle'+q]=V(.150*(1+.35*(bulk-1)),.125,.02)*f
        J['neck']=V(0,1.815,.005);J['waist']=V(0,1.375,0);s.J=J;s.u=u;s.m=Model(BONES,{k:[v[0],v[1],0 if k!='x' else v[2]] for k,v in J.items()})
        s.hc=V(0,1.965+(.03 if bulk>1.2 else 0),-.012);s.body_()
    # -- weights
    def W(s,P,**b):
        o=np.zeros((len(P),len(BONES)))
        for k,v in b.items(): o[:,IX[k]]=v
        return o
    def rigid(s,bone): return lambda P:s.W(P,**{bone:1.})
    def torso(s,P):
        y=P[:,1];o=np.zeros((len(P),len(BONES)));a=ss(1.27,1.40,y);b=ss(1.42,1.58,y);c=ss(1.765,1.84,y);o[:,IX['hips']]=1-a;o[:,IX['spine']]=a*(1-b);ch=b*(1-c);o[:,IX['neck']]=c
        for q,sg in (('A',1),('B',-1)): w=ss(.05,.17,sg*P[:,0])*ss(s.shy-.26,s.shy-.05,y)*.6;o[:,IX['clav'+q]]=ch*w;ch=ch*(1-w)
        o[:,IX['chest']]=ch;return o
    def armw(s,q):
        sg=1 if q=='A' else -1
        def f(P):
            S,E,Wr,K=[s.J[k+q] for k in ('shoulder','elbow','wrist','knuck')];u=s.u*[sg,1,1];t=(P-S)@u;o=np.zeros((len(P),len(BONES)));L1=.415;L2=.77;a=ss(-.10,-.01,t);b=ss(-.02,.09,t);c=ss(L1-.07,L1,t);d=ss(L1,L1+.07,t);e=ss(L2-.035,L2+.02,t);g=ss(L2+.075,L2+.115,t)
            for n,w in (('clav',1-a),('shM_',a*(1-b)),('arm',b*(1-c)),('elM_',c*(1-d)),('elbow',d*(1-e)),('hand',e*(1-g)),('fing',g)): o[:,IX[n+q]]=w
            # near the ribs the sleeve belongs to the chest
            r=ss(s.sw*.92,s.sw*.62,sg*P[:,0])*(t<.12);T=s.torso(P);return o*(1-r[:,None])+T*r[:,None]
        return f
    def legw(s,q):
        sg=1 if q=='A' else -1
        def f(P):
            y=P[:,1];o=np.zeros((len(P),len(BONES)));hy=s.J['hipA'][1];ky=s.J['kneeA'][1];a=ss(hy+.04,hy-.05,y);b=ss(hy-.05,hy-.16,y);c=ss(ky+.08,ky+.005,y);d=ss(ky+.005,ky-.07,y);e=ss(.165,.10,y);toe=ss(-.085,-.145,P[:,2])*e
            for n,w in (('hips',1-a),('hiM_',a*(1-b)),('leg',b*(1-c)),('knM_',c*(1-d)),('knee',d*(1-e)),('foot',e*(1-toe)),('toe',toe)): o[:,IX[n if n=='hips' else n+q]]+=w
            x=ss(.035,-.03,sg*P[:,0])*ss(ky,hy-.1,y)*.5;H=np.zeros_like(o);H[:,IX['hips']]=1;return o*(1-x[:,None])+H*x[:,None]
        return f
    def legs2(s,P): # trousers and loose hems: each side follows its own leg
        a=ss(-.05,.05,P[:,0])[:,None];return s.legw('A')(P)*a+s.legw('B')(P)*(1-a)
    def skirtw(s,share=.8,top=1.16,low=.62):
        def f(P):
            t=ss(top,low,P[:,1])*share;a=ss(-.13,.13,P[:,0]);o=np.zeros((len(P),len(BONES)));o[:,IX['hips']]=1-t;h=ss(top,top-.12,P[:,1])
            for q,w in (('A',a),('B',1-a)): o[:,IX['leg'+q]]+=t*w*h;o[:,IX['hiM_'+q]]+=t*w*(1-h)
            return o
        return f
    def hang(s,bone,top=1.22,len_=.14,parent='hips'):
        def f(P): t=ss(top,top-len_,P[:,1]);return s.W(P,**{parent:1-t,bone:t})
        return f
    def capew(s,y0=1.70,y1=1.05):
        def f(P): a=ss(y0,y0-.22,P[:,1]);b=ss(y1+.15,y1-.2,P[:,1]);T=s.torso(P);C0=s.W(P,cape0=a*(1-b),cape1=a*b);return T*(1-a[:,None])+C0
        return f
    def hairw(s,y0=None,parent='head',top=False):
        y0=y0 or s.hc[1]-.02
        def f(P):
            d=np.linalg.norm((P-s.hc-V(0,.02,.02))/[1,1.1,1],axis=1);out=ss(.115*s.hs,.20*s.hs,d);low=ss(y0-.10,y0-.42,P[:,1])
            if top: return s.W(P,head=1-out,hair2=out)
            return s.W(P,head=1-out,hair0=out*(1-low),hair1=out*low)
        return f
    # -- flesh
    def body_(s):
        f=s.fem;b=s.bulk;m=s.mu;J=s.J;T=Prims();x=s.sw/.212;p=T.pair
        cw=(.150 if f else .188)*(b**.8);cd=(.100 if f else .122)*b;ww=.142*s.ww*(b**.75);wd=.100*(.88 if f else 1)*b
        T.ell((0,1.55,.012),(cw,.205,cd),k=0);T.ell((0,1.675,.018),(s.sw*.92,.085,cd*.82),k=.06);T.ell((0,1.38,.0),(ww,.17,wd),k=.09);hw=(.166 if f else .154)*(1+.6*(b-1));T.ell((0,1.205,.006),(hw,.105,.108*(1+.6*(b-1))),k=.08)
        p('ell',(.078,1.135,.058),r3((.088,.092,.082)),k=.05)
        if f: p('ell',(.068,1.578,-cd*.86),r3((.064,.063,.056)),k=.028)
        else: p('ell',(.083*x,1.628,-cd*.80),r3((.094*x,.066,.050*b)),k=.018);p('ell',(.130*b**.6,1.53,.042),r3((.058*b,.15,.072*b)),k=.04)
        if m>.4:
            e_=.45 if f else 1.
            for i,y in enumerate((1.475,1.405,1.335)): p('ell',(.036*b**.5,y,-wd*.94-(.020 if i==0 else .010)*(e_ if f else 1)+(.010 if f else 0)),r3((.036*b**.5,.033,.022*b)),k=.010 if not f else .018)
            p('ell',(.105*b**.7,1.40,-wd*.50),r3((.034,.10,.035*b)),k=.03)
        else: p('ell',(.05,1.36,-wd*.72),r3((.05,.10,.03)),k=.05)
        nr=(.047 if f else .061)*(b**.7);T.cone((0,1.74,.018),(0,1.90+s.hc[1]-1.965,.002),nr*1.12,nr,k=.05);p('cone',(.035,1.84,.026),(s.sw*.80,1.752,.02),(.034 if f else .048)*b**.5,(.028 if f else .040)*b**.5,k=.05)
        # shoulder blades and the channel of the spine
        p('ell',(.082*x,1.625,cd*.80),r3((.066*x,.090,.040*b*(.7 if f else 1))),k=.022);p('ell',(.036*b**.5,1.42,wd*.86),r3((.030*b**.5,.16,.030*b*(.7 if f else 1))),k=.020)
        # collar bones
        p('cone',(.02,1.745,-cd*.62),(s.sw*.78,1.765,-cd*.30),.007,.008,k=.03)
        s.hw=hw;s.wd=wd;s.cd=cd;s.t_all=Prims();s.t_all.T,s.t_all.D,s.t_all.K=list(T.T),list(T.D),list(T.K)
        s.arm={};s.leg={};s.hand={}
        for q,sg in (('A',1),('B',-1)):
            S,E,Wr,K=[J[k+q] for k in ('shoulder','elbow','wrist','knuck')];u=s.u*[sg,1,1];a=s.am;R=np.stack([V(u[1]*-sg,abs(u[0]),0)*[1,1,1],-u,V(0,0,1)],1);R[:,0]=np.cross(R[:,1],R[:,2]);A=Prims()
            A.cone(S,E,.056*a,.043*a,k=0);A.ell(S+u*.035+V(sg*.012,.008,0),(.070*a*(1 if not f else .92),.088*a,.071*a),R,k=.03);A.ell(S+u*.215+V(0,0,-.026*a),(.044*a,.105,.042*a),R,k=.022);A.ell(S+u*.19+V(sg*.012,0,.026*a),(.040*a,.12,.040*a),R,k=.022)
            A.cone(E,Wr,.043*a,.029*a**.7,k=.03);A.ell(E+u*.10,(.049*a,.098,.047*a),R,k=.03);A.ell(E+u*.07+V(-sg*.012*a,0,-.016*a),(.034*a,.10,.034*a),R,k=.022)
            s.arm[q]=A;s.R=getattr(s,'R',{});s.R[q]=R
            H=Prims();hz=1.0*(a**.45);side=V(0,0,1);out=np.cross(u,side);h=lambda t,z,o=0:Wr+u*t*hz+side*z*hz+out*o*hz
            H.cone(Wr-u*.02,h(.03,0),.028*a**.6,.030*hz,k=0);H.ell(h(.062,.002),(.021*hz,.050*hz,.044*hz),R,k=.018);H.ell(h(.045,-.030,-sg*.008),(.019*hz,.036*hz,.022*hz),R,k=.015)
            for i,z in enumerate((-.033,-.011,.011,.031)):
                l=(.074,.084,.079,.062)[i];c=sg*-.0;b0=h(.100,z);b1=h(.100+l*.5,z*1.06,-sg*.006);b2=h(.100+l,z*1.02,-sg*.028);H.cone(b0,b1,.0125*hz,.0118*hz,k=.006);H.cone(b1,b2,.0118*hz,.0100*hz,k=.004)
            H.cone(h(.030,-.036,-sg*.006),h(.072,-.062,-sg*.020),.0145*hz,.0125*hz,k=.012);H.cone(h(.072,-.062,-sg*.020),h(.105,-.066,-sg*.030),.0125*hz,.0105*hz,k=.004);s.hand[q]=H
            Hp,Kn,An=[J[k+q] for k in ('hip','knee','ankle')];l=s.lm;L=Prims();f1=V(sg,1,1);hp=V(.092*(1+.25*(b-1)),1.12,.0)*f1
            L.cone(hp,Kn,(.094 if f else .089)*l,.052*l,k=0);L.ell((hp+Kn)/2+V(sg*.012,.04,-.026),(.062*l,.19,.052*l),k=.04);L.ell((hp+Kn)/2+V(0,.02,.034),(.056*l,.18,.045*l),k=.04);L.ell(Kn+V(0,.0,-.022),(.042*l,.050,.036*l),k=.03)
            L.cone(Kn,An,.050*l,.032*l**.7,k=.03);L.ell(Kn+V(sg*.006,-.145,.028),(.047*l,.115,.047*l),k=.03)
            t=sg*.10;fx=lambda z,xx=0:V(An[0]+sg*xx-z*t,0,z)
            L.ell(fx(.045)+V(0,.050,0),(.036,.044,.044),k=.025);L.cone(An+V(0,-.015,0),fx(-.10)+V(0,.040,0),.036,.030,k=.03);L.ell(fx(-.115,.004)+V(0,.030,0),(.050,.026,.062),k=.025)
            for i in range(5): xx=(.034-.0185*i)*-1;L.cone(fx(-.155,xx)+V(0,.022,0),fx(-.198+.010*i*(1 if i<4 else 1.3)+ (.0 if i else 0),xx*1.10)+V(0,.017,0),.0125 if i else .0165,.0110 if i else .0150,k=.005)
            s.leg[q]=L
        sk=s.skin;skin=lambda c:fill(len(c['P']),sk)
        lo,hi=T.box();s.m.add(T,s.skinpaint,s.torso,lo,hi,name='torso',ink=0)
        for q in 'AB':
            s.m.add(s.arm[q],s.skinpaint,s.armw(q),name='arm'+q,ink=0);s.m.add(s.hand[q],lambda c,q=q:s.handpaint(c,q),s.armw(q),name='hand'+q);s.m.add(s.leg[q],lambda c,q=q:s.legpaint(c,q),s.legw(q),name='leg'+q,ink=0)
        s.sandal=0x2a2326;s.sole();s.glove=None;s.tattoo=None;s.head_()
    def skinpaint(s,c):
        o=fill(len(c['P']),s.skin)
        if s.tattoo: o=s.tattoo(c,o)
        return o
    def handpaint(s,c,q):
        o=fill(len(c['P']),s.skin)
        if s.glove:
            col,to=s.glove;t=(c['P']-s.J['wrist'+q])@(s.u*[1 if q=='A' else -1,1,1]);o=mix(o,col,(t<to))
        return o
    def legpaint(s,c,q):
        P=c['P'];o=fill(len(P),s.skin);A=s.J['ankle'+q];y=P[:,1];z=P[:,2];d=s.sandal
        if d is not None: m=(np.abs(z+.128-.25*(y-.03))<.020)|(np.abs(y-.118+.25*(z-.02))<.017)|((np.abs(z+.055+.55*(y-.07))<.015)&(y<.105))|((y<.09)&(np.abs(y-.055-.4*(z-.03))<.013)&(z>-.05));m&=(y<.15);o=mix(o,d,m)
        return o
    def sole(s):
        for q,sg in (('A',1),('B',-1)):
            A=s.J['ankle'+q]
            def f(P,A=A,sg=sg):
                z=P[:,2];x=P[:,0]-(A[0]-z*sg*.10);w=np.interp(z,[-.225,-.19,-.12,-.02,.06,.10],[.028,.052,.064,.050,.046,.026]);return np.maximum(np.maximum(np.abs(x-sg*.002)-w,np.abs(P[:,1]-.004)-.013),np.abs(z+.062)-.158)*.9
            s.m.add(f,flat(0x1d181b),s.legw(q),V(A[0]-.10,-.02,-.24),V(A[0]+.10,.03,.12),name='sole'+q)
    # -- head
    def head_(s):
        h=s.hs;c=s.hc;f=s.fem;H=Prims();q=lambda x,y,z:(c+V(x,y,z)*h);r=lambda *a:tuple(np.array(a)*h)
        H.ell(q(0,.035,.018),r(.094,.103,.112),k=0);H.ell(q(0,-.020,-.034),r(.080 if not f else .073,.095 if not f else .090,.078),k=.03*h);H.cone(q(-.020 if not f else -.010,-.103,-.070),q(.020 if not f else .010,-.103,-.070),.026*h*(1 if not f else .82),.026*h*(1 if not f else .82),k=.05*h)
        for x in (-1,1): H.cone(q(x*(.074 if not f else .066),-.030,.0),q(x*(.034 if not f else .022),-.092,-.058),.022*h*(1 if not f else .85),.020*h*(1 if not f else .85),k=.04*h);H.ell(q(x*.044,-.028,-.078),r(.034,.026,.026),k=.03*h)
        H.ell(q(0,.032,-.088),r(.070,.018,.020),k=.03*h);H.cone(q(0,.006,-.106),q(0,-.030,-.124 if not f else -.119),.0085*h,(.0135 if not f else .0100)*h,k=.018*h);H.ell(q(0,-.0645,-.103),r(.026,.011,.012),k=.014*h)
        for x in (-1,1): H.ell(q(x*.094,-.006,.012),r(.012,.030,.020),rot(0,x*.4,0),k=.010*h)
        s.H=H;lo,hi=H.box();s.m.add(H,lambda c_:s.facepaint(c_),s.rigid('head'),lo,hi,fine=True,name='head');s.u1=.105*h;s.fbox=(c+V(-.088,-.135,-.2)*h,c+V(.088,.090,-.022)*h)
        N=Prims();nr=(.047 if f else .061)*(s.bulk**.7);N.cone((0,1.80,.012),(0,c[1]-.03,.004),nr*1.0,nr*.98,k=0);s.m.add(N,flat(s.skin),lambda P:s.W(P,neck=1-ss(1.86,1.92,P[:,1]),head=ss(1.86,1.92,P[:,1])),fine=True,ink=0)
    def facepaint(s,c):
        if not hasattr(s,'fa'): s.fa=face_art(s.face)
        P=c['P'];o=fill(len(P),s.skin);S=s.fa.shape[0];x=(P[:,0]-s.hc[0])/s.u1;y=(P[:,1]-s.hc[1])/s.u1;m=np.stack([nd.map_coordinates(s.fa[...,i],[S/2-y*S/2-.5,S/2+x*S/2-.5],order=1,mode='constant') for i in range(4)],1);fr=(c['N'][:,2]<.10)&(P[:,2]<s.hc[2]-.02)
        o=mix(o,m[:,:3]/np.maximum(m[:,3:],1e-3),m[:,3]*fr);sc=s.face.get('scalp')
        if sc is not None: o=mix(o,sc,((P[:,1]>s.hc[1]+.062*s.hs-.35*(P[:,2]-s.hc[2])*(P[:,2]>s.hc[2])+.3*np.minimum(0,P[:,2]-s.hc[2]+.05))&~((c['N'][:,2]<-.45)&(P[:,1]<s.hc[1]+.085*s.hs))))
        g=s.face.get('glow');gl=0
        if g is not None: gl=((np.abs(m[:,:3]/np.maximum(m[:,3:],1e-3)-C(g)).sum(1)<.12)&fr)*1.
        return o,gl
def r3(t): return np.array(t,float)
