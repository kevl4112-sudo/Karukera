"""The wardrobe. A Suit is a whole fighter waiting for clothes: anatomy, living head, hands and feet, and one method per garment, piece of armour,
hairstyle or trinket. Every garment is a grid laid on the body it covers, so it fits each physique, has real thickness and its own texture.
Conventions: angles around the body are 0 in front and grow towards side A; h is a height that keeps climbing over the shoulders after 1.62."""
from garb import *
from extras import *
from gear import Gear
import body as _b
I2=np.interp
g=lambda *a:(lambda d:I2(np.abs(d),a[0],a[1]))        # a profile that is the same on both sides
fn=lambda f:(lambda a:np.broadcast_to(np.asarray(f(a),float),np.shape(a))*1.) if callable(f) else (lambda a:np.full(np.shape(a),float(f)))
LINE_M=[(0,.0925),(.010,.0965),(.028,.1010),(.046,.1000),(.060,.0920),(.0690,.0760),(.0745,.0540),(.0790,.0290),(.0835,.0040),(.0875,-.0180),(.0915,-.0200),(.0955,.0000),(.1000,.0330),(.1160,.0400),(.1330,.0220),(.1420,-.0200),(.1600,-.0600),(.2200,-.0820),(.3142,-.0840)]
LINE_F=[(0,.0910),(.010,.0955),(.026,.0985),(.042,.0955),(.0560,.0860),(.0660,.0700),(.0730,.0490),(.0780,.0250),(.0820,.0010),(.0850,-.0180),(.0885,-.0220),(.0925,-.0080),(.0970,.0150),(.1010,.0360),(.1160,.0400),(.1330,.0220),(.1420,-.0200),(.1600,-.0600),(.2200,-.0820),(.3142,-.0840)]
def both_ink(o,d,q,col,dark): return mix(mix(o,dark,aaw(d-.0022,q)),col,aaw(d,q))
def bolt(x,y,w=1.,h=1.): return poly_sd(x/w,y/h,[(.16,1.),(-.42,-.06),(-.06,-.02),(-.30,-1.),(.44,.20),(.06,.14),(.46,1.)])*min(w,h)
def scales(base,line,sz=.030,w=.0011,fill_=None,fade=None):
    """fish scales, row over row, in metres"""
    def f(q,o=None):
        x,y=q['s']/sz,q['t']/(sz*.62);n=len(x);o=fill(n,base) if o is None else o;d=np.full(n,9.)
        r=np.floor(y).astype(int)
        for k in (0,1): j=r-k;xx=(x+.5*(j%2))%1-.5;yy=(y-j)*.62;e=np.hypot(xx,yy-.02)-.52;d=np.where(np.abs(d)<np.abs(e),d,e) if k else e
        z=(x+.5*(r%2))%1-.5;yy=(y-r)*.62;inn=np.hypot(z,yy-.02)<.52
        if fill_ is not None: o=mix(o,fill_,inn*ss(.62,.05,yy)*.55)
        a=aaw(np.abs(d)*sz-w,q);return mix(o,line,a if fade is None else a*fade(q))
    return f
def flames(base,hi,top=None,at=.45,k=1.,seed=0,amp=1.,swirl=True):
    """cloth that turns to spirit fire towards its hem (v=1): licking tongues in two flat tones"""
    top=mul(hi,1.25) if top is None else top
    def f(q):
        x,y,v=q['x']*k,q['t']*k,q['v'];w=x+.020*np.sin(y*21+seed)+.010*np.sin(y*47+seed*2);h=v-at-amp*(.20*np.abs(np.sin(w*19+seed))**.7*np.sign(np.sin(w*9.5+seed*1.7)+.35)+.07*np.sin(w*53+y*16));px=dict(px=q['px']*q['Lv']);o=fill(len(x),base);g_=ss(0,.5,h);a=aaw(-h,px);c=lerpc(q,mul(hi,.72),hi,g_);o=o*(1-a[:,None])+c*a[:,None];o=mix(o,top,aaw(.24+.10*np.sin(w*31+seed)-h,px)*.55)
        if swirl:
            for i in range(3):
                cx=(i-1)*.11+.03*math.sin(seed+i*2);cy=q['Lv']*k*(at+.13+.05*math.cos(i*3+seed));dx,dy=x-cx,y-cy;r=np.hypot(dx,dy);t=np.arctan2(dy,dx)/(2*np.pi);e=np.abs(((r/.011-t+i*.3)%1)-.5)*.011-.0020;o=mix(o,mul(base,1.05),aaw(np.maximum(e,r-.027),q)*.9)
        return o
    return f
def ghost(q,cx,cy,k,col,eye,flip=1):
    """the spirit flame with two eyes, as a signed mask"""
    x,y=(q['x']-cx)/k*flip,(cy-q['t'])/k if 1 else 0;b=poly_sd(x,y,[(0,-1.05),(-.34,-.78),(-.52,-.35),(-.40,.02),(-.14,.30),(-.10,.62),(-.30,1.05),(.12,.86),(.30,.48),(.24,.14),(.44,.22),(.50,.46),(.62,.05),(.54,-.40),(.30,-.80)],70)*k;e=np.minimum(poly_sd(x,y,[(-.32,-.28),(-.10,-.44),(-.13,-.56),(-.28,-.50)]),poly_sd(x,y,[(.32,-.28),(.10,-.44),(.13,-.56),(.28,-.50)]))*k;return b,e
class Suit(Gear,Extras,Garb):
    def __init__(s,skin,hair=0x1f191c,iris=0x6b3f1f,vis=None,face=None,browc=None,line=None,**fig):
        f=_b.Fig(skin,**dict(dict(head=1.10),**fig));super().__init__(f);s.skin=skin;s.hair=hair;f.K=s;s.fem=f.fem;s.T=T=f.t_all;s.Ar=f.arm['A'];s.Lg=f.leg['A'];J=s.J;s.bank={};s.hh=f.hs*V(s.slim,1,1);s.hc=f.hc
        def stub(P,q,k,to): t=(P-J['shoulder'+q])@(f.u*[k,1,1]);return np.maximum(f.arm[q](P),t-to)
        s.Ut=lambda P,to=.07,k=.05:smin(smin(T(P),stub(P,'A',1,to),k),stub(P,'B',-1,to),k);s.Ua=lambda P,k=.05:smin(T(P),s.Ar(P),k);s.Us=lambda P:s.Ut(P,.10,.10)      # Us: shoulders filled in, for garments with sleeves
        s.flesh=lambda q:dict(rgb=fill(len(q['P']),skin)*(1+.03*noise(q['P'],14))[:,None])
        base=dict(fem=s.fem)
        v=dict(base,**(vis or {}));s.vis=Visage(**v);s.vis.K0=s;fa=dict(face or {});fp=face_paint(v,hair,**fa);s.vis.build(s,lambda v_,q:fp(v_,q),hair=hair if browc is None else browc,iris=iris)
        s.line=line or (LINE_F if s.fem else LINE_M);s.sym(s.ear,s.flesh);s.neck(s.flesh,1.79)
        s.both('flap','hips',J['hipA']);s.place['sash']=('hips',V(0,1.20,-.165*(1+.5*(f.bulk-1))));s.place['sash1']=('sash',V(0,.88,-.185*(1+.5*(f.bulk-1))))
        s.rx=f.hw+.024;s.rz=.112*(1+.6*(f.bulk-1))+.034
    # ================================================================== helpers
    def on(s,q,f_,*a,**k):
        """build on side A, then keep it ('A'), move it ('B') or mirror it ('AB')"""
        n=len(s.parts);r=f_(*a,**k)
        if q!='A':
            M=np.array([-1.,1,1]);new=[dict(p,P=p['P']*M,N=p['N']*M,W=swapw(p['W']),flip=not p['flip'],name=p['name']+'~') for p in s.parts[n:]]
            if q=='B': s.parts[n:]=new
            else: s.parts+=new
        return r
    def shared(s,key,i,m,make):
        """small repeated things share m painted rectangles"""
        d=s.bank.setdefault(key,{});c=d.get(i%m);r=make(cid=c) if c is not None else make()
        if c is None: d[i%m]=r['cid']
        return r
    def tor(s,th_,h,off=0.,sdf=None):
        th_,h=np.broadcast_arrays(np.asarray(th_,float),np.asarray(h,float));Y=np.minimum(h,1.62);e=np.clip((h-1.62)/.13,0,1.36);D=np.stack([np.sin(th_)*np.cos(e),np.sin(e),-np.cos(th_)*np.cos(e)],-1);C_=np.stack([0*Y,Y,0*Y+.010],-1);P=cast(s.T if sdf is s.Us else sdf or s.T,C_,D,.6,off,.002)
        if sdf is s.Us: P=P+(cast(sdf,C_,D,.6,off,.002)-P)*ss(1.54,1.68,h)[...,None]
        return P,D
    def at(s,a,h,off,sdf=None): P,D=s.tor(np.array([a]),np.array([h]),off,sdf);return P[0],D[0]   # one point on the body, and the way it faces
    def spot(s,p,n,off=.002):
        """push a point out until it sits on whatever has been built so far"""
        X=np.vstack([q['P'].reshape(-1,3) for q in s.parts if not q['name'].startswith(('hair','loc','lock'))]);n=norm(np.array(n,float));d=X-p;a=d@n;r=np.linalg.norm(d-a[:,None]*n,axis=1);m=(r<.022)&(np.abs(a)<.16);return p+n*((a[m].max() if m.any() else 0)+off)
    # ================================================================== skin
    def anat(s,q,part):
        """a few drawn anatomy lines; volume comes from the model"""
        P,N=q['P'],q['N'];o=fill(len(P),s.skin)*(1+.03*noise(P,14))[:,None];sk=C(s.skin);k=sk*V(.56,.43,.42);b=s.fig.bulk;X=s.fig.sw/.228
        def L(d,a,c=k): nonlocal o;o=mix(o,c,aaw(d,q)*a)
        x,y,ax=P[:,0],P[:,1],np.abs(P[:,0]);fr=P[:,2]<.0;st=lambda p,w,w1=.0003:stroke(ax/b**.6,y,p,w,w1)
        if part=='torso':
            L(st([(.020,1.744),(.085,1.755),(.165*X/b**.6,1.772)],.0016),.75*fr)
            if s.fem:
                L(st([(0,1.47),(.0008,1.335)],.0010),.55*fr);L(st([(0,1.306),(.0012,1.292)],.0024,.0012),.85*fr);L(st([(.098,1.275),(.066,1.215)],.0011),.55*fr);L(st([(.045,1.43),(.048,1.36)],.0008),.35*fr)
            else:
                L(st([(.012,1.580),(.046,1.561),(.098,1.569),(.146*X/b**.6,1.606)],.0024),.90*fr);L(st([(0,1.715),(.0005,1.590)],.0013),.55*fr);L(st([(0,1.548),(.0005,1.325)],.0015),.70*fr);L(st([(.006,1.444),(.034,1.440),(.058,1.449)],.0015),.70*fr);L(st([(.006,1.374),(.032,1.370),(.054,1.379)],.0014),.65*fr);L(st([(.074,1.530),(.079,1.43),(.064,1.300)],.0012),.45*fr);L(st([(.134,1.340),(.100,1.262),(.058,1.190)],.0019),.75*fr);L(st([(0,1.312),(.001,1.299)],.0028,.0014),.85*fr)
                for yy in (1.532,1.496,1.460): L(st([(.130,yy),(.112,yy-.020)],.0012),.50*fr)
            bk=P[:,2]>.0;L(st([(0,1.74),(.0005,1.27)],.0017),.65*bk);L(st([(.048,1.700),(.070,1.620),(.128*X,1.585)],.0015),.60*bk);L(st([(.026,1.40),(.040,1.27)],.0011),.4*bk)
        if part=='arm':
            t=(P-s.J['shoulderA'])@s.hu;r=P-s.J['shoulderA']-s.hu*t[:,None];a=np.arctan2(r@s.hb,r@s.hf);w=.05;m=0 if s.fem else 1
            L(stroke(t,a*w,[(.060,-.055),(.135,.012),(.190,.075)],.0015,.0003),.55*m);L(stroke(t,a*w,[(.060,.150),(.130,.112),(.190,.078)],.0015,.0003),.55*m);L(stroke(t,a*w,[(.170,-.045),(.270,-.040),(.370,-.030)],.0012,.0002),.45*m);L(stroke(t,a*w,[(.415,-.020),(.418,.018)],.0011,.0002),.5);L(stroke(t,a*w,[(.440,.040),(.530,.052),(.640,.040)],.0011,.0002),.35*m)
        if part=='leg': K=s.J['kneeA'];L(stroke(x-K[0],y,[(-.028,K[1]+.030),(-.018,K[1]+.046),(.012,K[1]+.048)],.0014,.0003),.6*fr);L(stroke(x-K[0],y,[(-.024,K[1]-.030),(0,K[1]-.042),(.026,K[1]-.028)],.0014,.0003),.6*fr)
        if s.ink_:
            o=s.ink_(q,o,part)
            if isinstance(o,tuple): return dict(rgb=o[0],mat=np.where(o[1]>.25,5,0))
        return dict(rgb=o)
    ink_=None      # tattoos and body paint: f(q,rgb,part)
    def bust(s,lo=1.10,hi=1.785,nu=36,nv=24,sdf=None):
        sdf=sdf or s.Ut
        h=np.linspace(lo,hi,nv);a=np.linspace(np.pi,3*np.pi,nu+1);P,D=s.tor(a[None],h[:,None],0.,sdf);N=s.sdfn(sdf,P);P=P-D*(.011*ss(.70,.86,np.abs(P[...,0])/s.fig.sw)*ss(1.50,1.58,P[...,1]))[...,None];P[:,-1]=P[:,0]
        def W(P): w=s.fig.torso(P);t=ss(1.86,1.93,P[:,1])[:,None]*w[:,IX['neck']][:,None];w[:,IX['neck']]-=t[:,0];w[:,IX['head']]+=t[:,0];return w
        return s.surf(P,lambda q:s.anat(q,'torso'),W,D,'skin',wrap=True,name='bust',N=N,dens=.75,ink=.8)
    def throat(s,lo=1.70): return s.bust(lo,1.79,30,7,s.T)      # what a closed collar leaves visible
    def arms(s,q='AB',t0=-.045,t1=.80,nu=18,nv=22):
        am=s.fig.am
        def f():
            ts=np.linspace(t0,t1,nv);P,D=s.shoulder(s.Ua,ts,nu,0.);c=s.J['shoulderA']+s.hu*t0;R=P[0]-c;P=np.concatenate([[c-s.hu*.052*am+R*.10,c-s.hu*.040*am+R*.55,c-s.hu*.018*am+R*.86],P]) if t0<0 else P;D=np.concatenate([D[:1]*.1-s.hu,D[:1]*.6-s.hu,D[:1]-s.hu*.4,D]) if t0<0 else D;P[:,-1]=P[:,0];return s.surf(P,lambda q_:s.anat(q_,'arm'),s.armw(),D,'skin',wrap=True,name='arm',N=s.sdfn(s.Ua,P),dens=.85,ink=.8)
        return s.on(q,f)
    def shoulder(s,sdf,ts,nu,off):
        """rings around the arm that sink into the chest instead of running across it"""
        am=s.fig.am;P,D=s.arm(sdf,ts,nu,off);c=s.J['shoulderA']+s.hu*ts[:,None];d=((P-c[:,None])*D).sum(-1);cap=I2(ts,[-.05,0,.05,.10,.25,.45],[.060*am,.080*am,.094*am,.104*am,.088*am,.080*am])[:,None]+off;d=np.where(d<cap*1.06,d,np.nan);n=d.shape[1]-1
        for r in d: # where the ray runs into the chest, carry the ring on between its two free ends
            bad=np.isnan(r[:n])
            if bad.any() and not bad.all(): i=np.arange(n);g_=i[~bad];r[:n]=np.where(bad,np.interp(i,np.r_[g_-n,g_,g_+n],np.tile(r[g_],3))+.006,r[:n]);r[n]=r[0]
        return c[:,None]+D*np.where(np.isnan(d),cap,d)[...,None],D
    def legr(s,ys,a,off,sdf=None,q='A'):
        ys=np.asarray(ys,float);P,D=s.around(sdf or s.Lg,s.legc(ys),a,off,0.,.3);P[...,0]=np.maximum(P[...,0],.0006);return P,D
    def calves(s,q='AB',y0=.075,y1=.70,nu=16,nv=14): # bare legs up to y1
        a=np.linspace(np.pi/2,np.pi/2+2*np.pi,nu+1)
        def f(): ys=np.linspace(y1,y0,nv);P,D=s.legr(ys,a,0.);P[:,-1]=P[:,0];return s.surf(P,lambda q_:s.anat(q_,'leg'),s.fig.legw('A'),D,'skin',wrap=True,name='leg',N=s.sdfn(s.Lg,P),dens=.7,ink=.8)
        return s.on(q,f)
    # ================================================================== feet
    def footr(s,zz,a,off):
        F=s.foot_frame();C_=np.array([F(0,.046,z) for z in zz]);D=np.repeat(np.stack([np.sin(a),np.cos(a),0*a],-1)[None],len(zz),0);P=cast(s.Lg,C_[:,None],D,.16,off,.004);P[...,1]=np.clip(P[...,1],.024,.170);return P,D
    def sandal(s,strap=0x4a3d4a,sole=0x2b2126,straps=((-.132,-.086),(-.058,-.012)),cuff=(.150,.205),trim=None,buckle=None,q='AB',over=None):
        """bare foot, a deep sole, two broad straps over it and a wide cuff round the ankle, joined at the heel"""
        a=np.linspace(-np.pi,np.pi,17);fw=s.footw();W=s.fig.legw('A');sp=fab(strap,trim=trim,tw=.0055 if trim is not None else 0,folds=.45,fs=.6,mat=2,over=over)
        def f():
            s.sole(fab(sole,folds=0,mat=2),h=.040,grow=1.05);s.toes(s.flesh,y=.041);P,D=s.footr([.082,.066,.040,.010,-.020,-.050,-.080,-.108,-.132,-.150],a,0.);P[:,-1]=P[:,0];s.surf(P,s.flesh,fw,D,'skin',wrap=True,name='foot',dens=.7,ink=.8,N=s.sdfn(s.Lg,P))
            P,D=s.legr([.205,.170,.135,.100,.075],np.linspace(np.pi/2,np.pi/2+2*np.pi,17),0.);P[:,-1]=P[:,0];s.surf(P,s.flesh,W,D,'skin',wrap=True,name='ankle',dens=.7,ink=.8)
            for z0,z1 in straps: P,D=s.footr(np.linspace(z0,z1,4),np.linspace(-np.pi*.74,np.pi*.74,15),np.array([.006,.009,.009,.006])[:,None]);s.sheet(P,.0075,sp,fw,D,'leather',name='strap',inner=False,dens=.9)
            if cuff:
                P,D=s.legr(np.linspace(cuff[1],cuff[0],4),np.linspace(np.pi/2,np.pi/2+2*np.pi,17),np.array([.009,.011,.011,.009])[:,None]);P[:,-1]=P[:,0];s.sheet(P,.0080,sp,W,D,'leather',name='anklestrap',wrap=True,inner=False,dens=.9)
                b=np.linspace(np.pi*.80,np.pi*1.20,5);P,D=s.legr([cuff[0]+.010,.110,.070],b,.008);s.sheet(P,.0070,sp,W,D,'leather',name='heelstrap',inner=False,dens=.8)
            if buckle is not None: p=cast(s.Lg,s.legc(np.array([(cuff[0]+cuff[1])/2])),V(.35,0,-1)[None]/1.06,.2,.022)[0];s.solid_box(p,(.015,.013,.005),rot(0,-.35,0),steel(buckle,mul(buckle,1.3),.002,wear=0),W,low=1)
        s.on(q,f)
    def boot(s,col,lip,sole=0x1d1a20,top=.175,openq=True,cuff=None,over=None,off=.010,q='AB'):
        """open-toed boot: a shaped upper with a rolled edge, a turned cuff at the ankle"""
        a=np.linspace(-np.pi,np.pi,17);fw=s.footw();lw=s.fig.legw('A');pt=lambda **k:fab(col,folds=.4,stitch=False,seed=24,mat=2,over=over,**k)
        def f():
            s.sole(fab(sole,folds=0,stitch=False,mat=2));zz=[.082,.066,.040,.010,-.020,-.050,-.080,-.108,-.130]
            if openq: s.toes(s.flesh)
            else: zz+=[-.160,-.188,-.212,-.224]
            P,D=s.footr(zz,a,np.array([.004]+[off]*(len(zz)-1))[:,None]);P[:,-1]=P[:,0]
            if not openq: c=P[-1,:-1].mean(0);P[-1]=c+(P[-1]-c)*.05
            s.surf(P,pt(),fw,D,wrap=True,name='shoe',mat='leather',dens=.9)
            if openq: P2=np.stack([P[-1]+V(0,0,-.002),P[-1]+D[-1]*.004+V(0,0,-.006),P[-1]+V(0,0,-.012),P[-1]-D[-1]*.007+V(0,0,-.006)]);P2[...,1]=np.maximum(P2[...,1],.022);s.surf(P2,fab(lip,folds=0,stitch=False),fw,np.repeat(D[-1:],4,0)+V(0,0,-.4),wrap=True,name='shoelip',dens=.7)
            aa_=np.linspace(np.pi/2,np.pi/2+2*np.pi,19);ys=np.linspace(top,.078,max(4,int(4+(top-.17)*22)));P,D=s.legr(ys,aa_,np.linspace(off+.004,off+.001,len(ys))[:,None]);P[:,-1]=P[:,0];s.sheet(P,.0070,pt(trim=lip,tw=.010,ends=True) if cuff is None else pt(),lw,D,'leather',name='shaft',wrap=True,inner=False,dens=.9)
            if cuff is not None: P,D=s.legr([top+.018,top+.010,top-.014,top-.024],aa_,np.array([.014,.019,.020,.015])[:,None]);P[:,-1]=P[:,0];s.sheet(P,.0070,fab(cuff,folds=0),lw,D,'leather',name='bootcuff',wrap=True,inner=False,dens=.9)
        s.on(q,f)
    # ================================================================== legs
    def bag(s,y0,loose,gather=True):
        """thickness of loose cloth above the leg at each height"""
        k=([0,.008,.022,.050,.100,.170,.28,.40,.52,.66],[.004,.020,.046,.066,.072,.066,.048,.030,.018,.012]) if gather else ([0,.1,.3,.5,.7],[.034,.034,.028,.018,.012]);return lambda y:.007+loose*I2(y-y0,*k)
    def pants(s,col,y0=.42,loose=1.,top=1.255,gather=True,fold=1.,seed=0,trim=None,tw=.012,nu=22,nv=19,seat=True,dens=.8,q='AB',sm=.045,**k):
        """trousers from one shape: two legs with folds, joined by a seat"""
        ys=np.linspace(y0-.03,1.24,64);aa_=np.linspace(-np.pi,np.pi,49);P,D=s.around(s.Lg,s.legc(ys),aa_,0.,0.,.3);R=((P-s.legc(ys)[:,None])*D).sum(-1);R=np.minimum(R,I2(ys,[.9,1.05,1.24],[.5,.125*s.fig.lm,.118*s.fig.lm])[:,None])+s.bag(y0,loose,gather)(ys)[:,None]*(1-.42*np.clip(-np.sin(aa_),0,1))[None];R=nd.gaussian_filter1d(R,1.2,axis=0)
        def crease(a,y,g_): f_=.0105*loose**.5*np.sin(a*3+g_*1.3+seed+2.2*np.sin(y*8.5+seed))*ss(1.10,.86,y)*ss(y0,y0+.05,y)+.0065*loose*np.sin(a*5-y*17+seed*2+g_)*ss(1.05,.80,y)*ss(y0,y0+.04,y);return f_*fold
        def leg(P,sg):
            C_=s.legc(P[:,1]);x=P[:,0]*sg-C_[:,0];z=P[:,2]-C_[:,2];a=np.arctan2(x,-z);r=np.hypot(x,z);i=np.clip((P[:,1]-ys[0])/(ys[-1]-ys[0])*63,0,63);j=(a+np.pi)/(2*np.pi)*48;return (r-nd.map_coordinates(R,[i,j],order=1,mode='nearest')-crease(a,P[:,1],sg))*.82
        def U(P): m=smin(leg(P,1),leg(P,-1),.018);return smin(m,s.T(P)-.013-.004*loose,sm)
        UA=lambda P:smin(leg(P,1),s.T(P)-.013-.004*loose,sm);s.Pn=UA;f=fab(col,trim=trim,tw=tw,ends=True,folds=.9*fold,stitch=trim is not None,dirs=(.25,1.),seed=seed+21,**k);a=np.linspace(np.pi/2+np.pi,np.pi/2+3*np.pi,nu+1);t=np.linspace(0,1,nv);yy=1.17-(1.17-y0)*(t**.92)
        def one():
            P,D=s.around(UA,s.legc(yy),a,0.,0.,.22);P[...,0]=np.maximum(P[...,0],.0006);P[:,-1]=P[:,0]
            if gather: s.surf(P,f,s.fig.legw('A'),D,wrap=True,name='trousers',dens=dens,N=s.sdfn(UA,P,.008))
            else: s.sheet(P,.008,f,s.fig.legw('A'),D,wrap=True,name='trousers',dens=dens)
        s.on(q,one)
        if seat: h=np.linspace(top,1.045,9);b=np.linspace(np.pi,3*np.pi,33);P,D=s.around(U,np.array([(0,y,.012) for y in h]),b,0.,0.,.35);P[:,-1]=P[:,0];s.surf(P,fab(col,folds=.7*fold,stitch=False,dirs=(.5,1.),seed=seed+3,**k),s.fig.legs2,D,wrap=True,name='seat',dens=dens,N=s.sdfn(U,P,.008))
        return s
    def tight(s,col,y0=.72,off=.006,top=1.26,trim=None,tw=.012,q='AB',**k): return s.pants(col,y0,0.,top,True,.25,trim=trim,tw=tw,q=q,nv=15,nu=18,**k)
    def legwrap(s,paint=None,y0=.135,y1=.44,off=.0075,line=.55,cross=None,q='AB',nu=16,n=None):
        """bandages wound up the shin"""
        col=0xe6dccb if paint is None else paint;n=n or int(max(5,(y1-y0)*30));a=np.linspace(np.pi/2,np.pi/2+2*np.pi,nu+1);ys=np.linspace(y1,y0,n);C0=C(col) if not callable(col) else None
        def pt(q_):
            ang=q_['u']*2*np.pi;v=q_['t'];k=v*24+.45*np.sin(ang+.6)
            if cross is None: o=fill(len(k),C0*1.0);o=o*(1.05-.12*tri(k*.5+.25))[:,None];return dict(rgb=mix(o,mul(C0,line),tri(k)<.15))
            z=np.minimum(tri(v*6+q_['u']),tri(v*6-q_['u']));o=fill(len(k),s.skin if cross is True else cross);return dict(rgb=mix(mix(o,o*.35,z<.40),C0,z<.32))
        def f(): P,D=s.legr(ys,a,(off+.0022*np.abs(np.sin(np.linspace(0,n*1.7,n))))[:,None]);P[:,-1]=P[:,0];s.surf(P,pt if C0 is not None else col,s.fig.legw('A'),D,wrap=True,name='legwrap',dens=.8)
        s.on(q,f);return s
    def legring(s,paint,y0,y1,off=.016,thick=.0065,q='AB',mat='cloth',nu=16,name='legband',sdf=None):
        def f(): P,D=s.legr([y1,(y1+y0)/2,y0],np.linspace(np.pi/2,np.pi/2+2*np.pi,nu+1),off,sdf);P[:,-1]=P[:,0];s.sheet(P,thick,paint if callable(paint) else fab(paint,folds=0,stitch=False),s.fig.legw('A'),D,mat,name=name,wrap=True,inner=False,dens=.9)
        s.on(q,f);return s
    def lplate(s,w,ytop,ybot,off,nu,nv,thick,paint,W=None,ridge=0.,q='AB',c=0.,sdf=None,**k):
        """a plate bent around the shin or thigh"""
        k.setdefault('inner',False);ytop,ybot=fn(ytop),fn(ybot);W=s.w1(kneeA=1) if W is None else W
        def at(U,Q,lift): d=(U-.5)*2;t=c+d*w;y=ybot(d)*(1-Q)+ytop(d)*Q;C_=s.legc(y.ravel()).reshape(y.shape+(3,));D=np.stack([np.sin(t),0*t,-np.cos(t)],-1);return cast(sdf or s.Lg,C_,D,.3,off+lift+ridge*np.exp(-(d*w/.16)**2),.002)
        return s.on(q,s.plate,at,2*w*.065,float(ytop(np.zeros(1))[0]-ybot(np.zeros(1))[0]),nu,nv,thick,paint,W,np.zeros((nv+4,nu+4,3))+V(math.sin(c),0,-math.cos(c)),**k)
    # ================================================================== torso garments: patches of the plane (angle, h)
    def top(s,paint,lo=1.2,hi=1.765,gap=None,off=.014,nu=36,nv=11,sdf=None,thick=.008,fold=.0035,seed=0,name='top',inner=None,W=None,mat='cloth',c=0.,dens=.75,low=3,**k):
        """a garment around the chest. gap(h) is the half angle left open in front; None closes it (seam at the back)"""
        lo,hi=fn(lo),fn(hi);U=np.linspace(-1,1,nu+1);Vv=np.linspace(0,1,nv)[:,None];t0=c+(U*np.pi if gap is None else np.pi+U*np.pi);h=hi(t0)[None]*(1-Vv)+lo(t0)[None]*Vv
        th_=np.repeat(t0[None],nv,0) if gap is None else c+np.pi+U[None]*(np.pi-fn(gap)(h[:,:1] if np.ndim(h) else h))
        fo=fold*np.sin(th_*5+h*9+seed)*ss(1.66,1.5,h)+fold*.6*np.sin(th_*11+h*23+seed*2)*ss(1.60,1.45,h);P,D=s.tor(th_,h,off+fo,sdf);wrap=gap is None
        if wrap: P[:,-1]=P[:,0]
        return s.sheet(P,thick,paint if callable(paint) else fab(paint),(s.fig.torso if W is None else W),D,mat,name=name,wrap=wrap,fine=True,inner=(not wrap) if inner is None else inner,dens=dens,low=low,**k)
    def strip(s,pts,w,paint,off=.020,thick=.006,W=None,n=14,mat='cloth',name='strapline',sdf=None,nw=3,low=2,**k):
        """a band laid on the torso through points (angle, h)"""
        c=curve([(a,h,0) for a,h in pts],n)[:,:2];e=c*[.17,1];d=norm(np.gradient(e,axis=0));m=np.stack([-d[:,1],d[:,0]],1);x=np.linspace(-1,1,nw);w=np.broadcast_to(w,(n+1,));Q=e[:,None]+m[:,None]*(x[None,:]*w[:,None])[...,None];P,D=s.tor(Q[...,0]/.17,Q[...,1],off,sdf or s.T);return s.sheet(P,thick,paint if callable(paint) else fab(paint,folds=0),(s.fig.torso if W is None else W),D,mat,name=name,inner=False,dens=k.pop('dens',.9),low=low,**k)
    def yoke(s,x,w,paint,off=.016,thick=.008,f0=-.55,f1=.62,x0=None,x1=None,W=None,n=14,mat='leather',sdf=None,name='strap',q='AB',y=1.60,**k):
        """a strap that runs over the shoulder: from the chest (f0) over the top to the back (f1), in quarter turns"""
        t=np.linspace(f0,f1,n+1)*np.pi/2;v=np.linspace(0,1,n+1);cx=curve([(x if x0 is None else x0,0,0),(x,0,0),(x,0,0),(x if x1 is None else x1,0,0)],n)[:,0];O=np.stack([np.stack([cx+d*w,0*cx+y,0*cx+.006],1) for d in (-1,0,1)],1);D=np.repeat(np.stack([0*t+.10*np.cos(t),np.cos(t),np.sin(t)],1)[:,None],3,1);P=cast(sdf or s.Us,O,D,.36,off,.002);return s.on(q,s.sheet,P,thick,paint if callable(paint) else fab(paint,folds=0),(s.fig.torso if W is None else W),D,mat,name=name,inner=False,dens=.9,low=2,**k)
    def tplate(s,c,w,ytop,ybot,off,nu,nv,thick,paint,W=None,ridge=0.,sdf=None,mirror=False,**k):
        """an armour plate on the chest, back or belly"""
        k.setdefault('inner',False);ytop,ybot=fn(ytop),fn(ybot);sdf=sdf or s.B
        def at(U,Q,lift): d=(U-.5)*2;t=c+d*w;y=ybot(d)*(1-Q)+ytop(d)*Q;return s.tor(t,y,off+lift+ridge*np.exp(-(d*w/.10)**2),sdf)[0]
        return s.on('AB' if mirror else 'A',s.plate,at,2*w*.17,float(ytop(np.zeros(1))[0]-ybot(np.zeros(1))[0]),nu,nv,thick,paint,(s.fig.torso if W is None else W),np.zeros((nv+4,nu+4,3))+V(math.sin(c),0,-math.cos(c)),name=k.pop('name','cuirass'),**k)
    @property
    def B(s): # the hull of an armoured chest: fuller than the body, never inside it
        if not hasattr(s,'_B'):
            b,f=s.fig.bulk,s.fig;B0=Prims().ell((0,1.55,.012),(f.sw*.88,.215,f.cd*1.05),k=0).ell((0,1.38,.004),(.150*f.ww*b**.75,.18,f.wd*1.06),k=.10).ell((0,1.20,.006),(f.hw*1.04,.11,.114*b),k=.08).ell((0,1.69,.018),(f.sw*.88,.075,f.cd*.8),k=.06)
            if s.fem: B0.pair('ell',(.055,1.580,-f.cd*.80),(.070,.066,.050),k=.045)
            def B(P): a=B0(P);b_=s.T(P)-.006;k=.05;h_=np.clip(.5+.5*(b_-a)/k,0,1);return b_*(1-h_)+a*h_-k*h_*(1-h_)
            s._B=B
        return s._B
    def collar(s,paint,lining=None,h=.066,r=.083,open_=.13,y=1.778,flare=-.008,thick=.0065,cz=.020,lean=.010,nu=24,peak=0.,W=None,name='collar',slope=.006,**k):
        """a standing collar: flare opens it outwards, peak raises the back"""
        def Wd(P): t=ss(y+.01,y+h,P[:,1]);o=np.zeros((len(P),len(BONES)));o[:,IX['chest']]=1-t*.6;o[:,IX['neck']]=t*.6;return o
        a=np.linspace(open_,2*np.pi-open_,nu+1);P=[]
        for v in np.linspace(0,1,6): rr=r+flare*v;yy=y+h*v-(lean*np.cos(a))*v-slope*np.cos(a)-peak*v*np.cos(a);P.append(np.stack([np.sin(a)*rr*1.04,yy,cz-.006*v-np.cos(a)*rr],1))
        P=np.array(P)[::-1];return s.sheet(P,thick,paint if callable(paint) else fab(paint,folds=.2),(Wd if W is None else W),P-V(0,y,cz),name=name,lining=lining or paint,ldens=.5,**k)
    def scarf(s,paint,r=.092,t=.036,y=1.790,n=2,drop=.03,seed=0,W=None,name='scarf'):
        """a cloth wound around the neck in fat, folded turns"""
        w=(s.w1(chest=.75,neck=.25) if W is None else W)
        for i in range(n):
            a=np.linspace(np.pi,3*np.pi,33);rr=r*(1+.06*np.sin(a*2+i+seed));C_=np.stack([np.sin(a+i*.7)*rr*(1.10-.06*i),y+.026*i-(drop*(1-.4*i))*np.cos(a+i*.7)+.006*np.sin(a*3+i*2),.012-np.cos(a+i*.7)*rr*(1.08-.05*i)],1);C_[-1]=C_[0]
            s.tube(C_,t*(1+.15*np.sin(a*2+i*3))*(1-.12*i),paint,w,10,up=(0,1,0),flat=.72,shape=lambda v,b,i=i:1+.10*np.cos(b*3+v*9+i)+.05*np.cos(b*5-v*14),name=name,dens=.8)
        return s
    def hood(s,paint,lining,y=1.735,W=None,open_=.42,trim=None):
        """a hood thrown back: a deep standing collar and the bag that falls behind the shoulders"""
        w=(s.w1(chest=.9,neck=.1) if W is None else W);U=np.linspace(-1,1,25);th_=np.pi+U*(np.pi-open_);k=np.abs(U);R=np.stack([np.sin(th_)*.108,y+.020*(1-k**2)-.095*k**3.2,.034-np.cos(th_)*.098],1);Q,_=s.tor(th_,y-.095*k**2.2+.030*(1-k),.040);q=ss(.55,.95,k)[:,None];R=R*(1-q)+Q*q;Dh=np.stack([np.sin(th_),0*th_,-np.cos(th_)],1);P=[]
        for v in np.linspace(0,1,7): P.append(R+Dh*((.050-.022*k**2)*v+.018*np.sin(v*np.pi))[:,None]+V(0,1,0)*(v*(.118-.030*k**2))[:,None])
        P=np.array(P)[::-1];s.sheet(P,.014,paint,w,P-V(0,y+.05,.03),name='hood',lining=lining,ldens=.9)
        a=np.linspace(np.pi-1.95,np.pi+1.95,25);d=np.abs(a-np.pi)/1.95;P=[]
        for v,r,yy,sq in ((0,.120,1.840,1.),(.18,.158,1.848,1.),(.38,.190,1.822,1.),(.58,.206,1.775,1.02),(.78,.200,1.716,1.04),(.92,.180,1.668,1.06),(1,.150,1.652,1.08)): k=1-.42*d**2.2*(v>.1);P.append(np.stack([np.sin(a)*(r*k+.010)*1.06,yy+.012*np.cos(a*5)*v*(1-v)*2-.05*d**2*(1-v)+.030*d**2*v,.020-np.cos(a)*(r*k)*sq],1))
        P=np.array(P);s.surf(P,paint,w,P-V(0,1.74,.02),name='hoodbag',dens=.8);return s
    # ================================================================== arms
    def sleeve(s,paint,t0=-.030,t1=.40,loose=.012,puff=None,cuff=None,q='AB',nu=20,nv=None,fold=1.,seed=0,open_=True,thick=.008,sdf=None,dens=.85,name='sleeve'):
        """a sleeve along the arm. puff=(positions, extra thickness); open_ shows the hem's thickness"""
        nv=nv or int(6+(t1-t0)*26);ts=np.linspace(t0,t1,nv);t=ts[:,None];a=np.linspace(-np.pi/2,1.5*np.pi,nu+1);e=loose if puff is None else I2(t,*puff);z=.006+e*ss(t0-.02,t0+.05,t)+fold*(.0065*np.sin(a*3+7*t+1.2*np.sin(t*21)+seed)*ss(.02,.10,t)+.0060*np.sin(t*48+1.1*np.sin(a*2+t*9)+seed)*ss(t0+.18,t0+.32,t))*ss(t1+.01,t1-.05,t)
        def f():
            P,D=s.shoulder(sdf or (lambda P:s.Ua(P,.10)),ts,nu,z);P[:,-1]=P[:,0];p=paint if callable(paint) else fab(paint,folds=1.1*fold,stitch=False,dirs=(.95,.3),seed=5+seed)
            if open_: s.sheet(P,thick,p,s.armw(),D,name=name,wrap=True,dens=dens,inner=False)
            else: s.surf(P,p,s.armw(),D,wrap=True,name=name,dens=dens)
            if cuff is not None: cp,l,o=cuff;s.ring(cp,t1-l,t1+.004,(loose if puff is None else float(I2(t1,*puff)))+.006+o,.010,q=None,nu=nu)
        s.on(q,f);return s
    def ring(s,paint,t0,t1,off=.010,thick=.006,q='AB',mat='cloth',nu=16,flare=0.,W=None,sdf=None,n=3,name='band',dens=.9,inner=False,low=3):
        """a band around the arm between two distances from the shoulder"""
        def f(): ts=np.linspace(t0,t1,n);P,D=s.arm(sdf or s.Ar,ts,nu,off+flare*np.linspace(1,0,n)[:,None]);P[:,-1]=P[:,0];return s.sheet(P,thick,paint if callable(paint) else fab(paint,folds=0,stitch=False),W if W is not None else s.armw(),D,mat,name=name,wrap=True,inner=inner,dens=dens,low=low)
        return f() if q is None else s.on(q,f)
    def handwrap(s,col=0xe6dccb,t0=.60,t1=.80,line=.55,q='AB',off=.0060,nu=14):
        n=max(5,int((t1-t0)*36))
        def pt(q_): k=q_['t']*34+.5*np.sin(q_['u']*2*np.pi);o=fill(len(k),col)*(1.05-.12*tri(k*.5+.25))[:,None];return dict(rgb=mix(o,mul(col,line),tri(k)<.16))
        def f(): P,D=s.arm(s.Ar,np.linspace(t0,t1,n),nu,(off+.0018*np.abs(np.sin(np.arange(n)*1.7)))[:,None]);P[:,-1]=P[:,0];s.surf(P,pt,s.armw(),D,wrap=True,name='handwrap',dens=.8)
        s.on(q,f);return s
    def mitts(s,col=None,q='AB',skin=None):
        """bare hands, or fingerless gloves"""
        if col is None: s.on(q,s.hands,skin or s.flesh)
        else: s.on(q,s.hands,s.flesh,glove=col if callable(col) else fab(col,trim=mul(col,1.5),tw=.004,folds=.5,mat=2))
        return s
    def aplate(s,c,w,ta,tb,off,nu,nv,thick,paint,W,sdf=None,rho=None,ridge=0.,q='AB',**k):
        """a plate on the arm: c, w angles around it, ta..tb along it; rho(t,d) shapes a plate that stands free (shoulder lames)"""
        S,u,b,f=s.J['shoulderA'],s.hu,s.hb,s.hf;ta,tb=fn(ta),fn(tb);k.setdefault('inner',False)
        def at(U,Q,lift):
            d=(U-.5)*2;th0=c+d*w;t=ta(np.abs(d))*(1-Q)+tb(np.abs(d))*Q;D=f*np.cos(th0)[...,None]+b*np.sin(th0)[...,None];o=(off(t) if callable(off) else off)+lift+ridge*np.exp(-(d/.13)**2)
            if rho is not None: return S+u*t[...,None]+D*(rho(t,d)+lift)[...,None]
            return cast(sdf or s.Ar,S+u*t[...,None],D,.2,o,.001)
        m=at(np.array([[.5]]),np.array([[.5]]),np.zeros((1,1)))[0,0];r=np.linalg.norm(m-S-u*((m-S)@u));return s.on(q,s.plate,at,2*w*r,abs(float(tb(np.zeros(1))[0]-ta(np.zeros(1))[0])),nu,nv,thick,paint,W,np.zeros((nv+4,nu+4,3))+b,**k)
    def pauldron(s,paint,lames=3,q='AB',big=1.,w=1.35,start=-.10,step=.075,ln=.115,thick=.010,bw=.011,rise=.0042,grow=.014,pt2=None,tilt=.10,nu=12,**k):
        """shoulder guard: a cap over the joint and lames that slide under it"""
        am=s.fig.am/1.16;TT=[-.118,-.098,-.060,-.010,.040,.085,.115,.3];RR=np.array([.046,.076,.102,.117,.124,.127,.129,.130])*(.35+.65*am)*big;HP=np.pi/2;ws=[s.w1(clavA=.40,shM_A=.60),s.w1(clavA=.10,shM_A=.45,armA=.45),s.w1(shM_A=.15,armA=.85),s.w1(armA=1)]
        for i in range(lames-1,0,-1):
            t0=start+.105+step*i-.055;r0=(.100+.008*i-.006*i*i)*(.35+.65*am)*big+.004
            s.aplate(HP+.06,(w-.14*i),fn(t0),lambda d,t0=t0:I2(d,[0,1],[t0+ln*.92,t0+ln*.60]),0,nu-2,3,thick*.9,pt2 or paint,ws[min(i,3)],rho=lambda t,d,r0=r0,t0=t0:r0+.20*(t-t0),q=q,name='lame',bw=bw,rise=rise,**k)
        s.aplate(HP+tilt,w,lambda d:I2(d,[0,1],[start,start+.035]),lambda d:I2(d,[0,1],[start+.105+step*.95,start+.105+step*.35]),0,nu,6,thick*1.1,paint,ws[0],rho=lambda t,d:I2(t,TT,RR)+.004+grow*np.clip(t,0,1),q=q,name='pauldron',bw=bw*1.15,rise=rise*1.2,**k);return s
    def bigsleeve(s,paint,t0=-.03,t1=.66,r0=.085,r1=.150,drop=1.8,hang=.55,lining=None,q='AB',nu=24,nv=11,thick=.008,fold=.010,point=0.,W=None,pw=1.5,name='bigsleeve',seed=0,free=None):
        """a wide sleeve that opens towards the wrist and hangs under the arm; point lengthens the hanging corner"""
        S,u=s.J['shoulderA'],s.hu;dn=-np.cross(V(0,0,1),u);dn=dn if dn[1]<0 else -dn;k=np.linspace(0,1,nv)[:,None];an=np.linspace(np.pi,3*np.pi,nu+1);R=r0+(r1-r0)*k**pw;lo=np.clip(np.cos(an),0,1)**1.5;up=np.clip(-np.cos(an),0,1)
        fo=fold*k*np.sin(an*4+k*3+seed)+fold*.5*k*np.sin(an*9+seed);a=np.cos(an)*(R+fo)*(1+(drop-1)*k*(np.cos(an)>0))+R*hang*k*(drop-1)*(np.cos(an)>-.2)*ss(-.2,.6,np.cos(an));b=np.sin(an)*(R+fo)*(1-.40*k**1.5);t=t0+(t1-t0)*k+point*lo*k**2-.030*up*k**3;P=S+u*t[...,None]+dn*a[...,None]+V(0,0,1)*b[...,None];P[:,-1]=P[:,0]
        def w(P):
            o=s.armw()(P);
            for n in ('hand','fing'): o[:,IX['twA']]+=o[:,IX[n+'A']];o[:,IX[n+'A']]=0
            tw_=o[:,IX['twA']].copy();o[:,IX['elbowA']]+=tw_;o[:,IX['twA']]=0;return o
        s.on(q,s.sheet,P,thick,paint,(w if W is None else W),P-(S+u*t[...,None]),name=name,wrap=True,lining=lining,ldens=.6,dens=.85);return s
    # ================================================================== waist
    def E(s,t,o,y): return np.stack([np.sin(t)*(s.rx+o),y+0*t,.006-np.cos(t)*(s.rz+o)],-1)
    def rim(s,a,y=1.2,o=0.): return s.E(np.array(a,float),o,np.array(y,float))
    def hipw(s,y): t=float(ss(1.27,1.40,y));return s.w1(hips=1-t*.7,spine=t*.7)
    def belt(s,paint,y=1.240,h=.026,off=.034,thick=.008,W=None,nu=36,mat='leather',tilt=0.,sdf=None,wob=0.,n=3,name='belt',bulge=0.,seed=0,snug=None):
        """a band around the waist: fits the body at that height"""
        a=np.linspace(-np.pi,np.pi,nu+1);v=np.linspace(-1,1,n)[::-1];ys=y+h*v[:,None]+tilt*np.sin(a)+wob*np.sin(a*3+seed)
        P,D=s.tor(np.repeat(a[None],n,0),ys,off+bulge*(1-v[:,None]**2)+.4*wob*np.sin(a*5+seed),sdf);Q=s.E(np.repeat(a[None],n,0),-.012+off-.030+bulge*(1-v[:,None]**2),ys);k=ss(1.30,1.22,y) if snug is None else snug;P=P*(1-k)+Q*k;P[:,-1]=P[:,0]
        return s.sheet(P,thick,paint if callable(paint) else fab(paint,trim=mul(paint,1.45),tw=.005,folds=0,stitch=False,mat=2),W if W is not None else s.hipw(y),D,mat,name=name,wrap=True,inner=False,dens=.85)
    def obi(s,paint,y=1.30,h=.052,off=.020,**k): return s.belt(paint,y,h,off,mat='cloth',n=5,bulge=k.pop('bulge',.006),name='obi',snug=k.pop('snug',None),**k)
    def buckle(s,paint,w=.050,h=.034,y=1.240,a=0.,out=.0,W=None,thick=.009,name='buckle',bw=.007):
        p,D=s.at(a,y,.0);n=norm(D*[1,0,1]);p=s.spot(p,n,.004+out);R=np.stack([np.cross(V(0,1,0),n)*1.,V(0,1,0),n],1);at=lambda U,Q,l:p+R[:,0]*((U-.5)*2*w)[...,None]+R[:,1]*((.5-Q)*2*h)[...,None]+n*(l-.010*((U-.5)*2)**2*(w/.05))[...,None];return s.plate(at,2*w,2*h,4,3,thick,paint,W if W is not None else s.hipw(y),np.zeros((7,8,3))+n,name=name,bw=bw,inner=False)
    def ropebelt(s,col,y=1.25,r=.014,off=.050,turns=1,tilt=0.,wob=.004,W=None,dy=.030,n=56,strands=3):
        for i in range(turns): a=np.linspace(-np.pi,np.pi,n+1);c_=s.E(a,off,y-dy*i+tilt*np.sin(a)+wob*np.sin(a*2+i));c_[-1]=c_[0];s.rope(c_,r,col,W if W is not None else s.hipw(y),raw=True)
        return s
    def rope(s,pts,r,col,W,n=20,raw=False,nu=7,name='rope',caps=(0,0),twist=None,up=None,low=3):
        """three strands laid around each other"""
        c=np.asarray(pts,float) if raw else curve(pts,n);L=np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
        def pt(q): k=q['u']*3;z=tri(k);o=fill(len(k),col);o=mix(o,mul(col,.40),z<.20);o=mix(o,mul(col,1.34),z>.72);return dict(rgb=mix(o,mul(col,.72),(tri(q['v']*q['Lv']/(r*.8)+k*2)<.16)*(z>.2)))
        u=(0,1,0) if up is None and abs(norm(c[1]-c[0])[1])<.7 else up or (0,0,-1);return s.tube(c,r,pt,W,nu,up=u,shape=lambda v,a:1+.13*np.cos(a*3),twist=L/r*.95 if twist is None else twist,name=name,dens=.8,caps=caps,low=low)
    def knot(s,p,n,r,col,W,k=1.):
        """a flat bow of rope: three loops through each other"""
        n=norm(np.array(n,float));y=V(0,1,0);y=norm(y-n*(y@n));x=np.cross(y,n);p=np.array(p,float);L=[p+(x*a+y*b+n*c)*k for a,b,c in ((-.030,.002,-.004),(-.022,.026,.006),(.004,.030,.016),(.024,.012,.016),(.018,-.018,.010),(-.008,-.024,.016),(-.026,-.006,.014),(-.010,.016,.022),(.016,.010,.022),(.020,-.012,.012))];return s.rope(L,r,col,W,26,caps=(.7,.7),name='knot',up=(0,0,-1))
    def cordtail(s,p,n,l,r,col,bone='cordA',sway=.0,cap=None,tl=.075,tc=None):
        """a hanging end of rope with a tassel"""
        p=np.array(p,float);n=norm(np.array(n,float));x=np.cross(V(0,1,0),n);W=s.w1(**{bone:1}) if isinstance(bone,str) else bone;s.rope([p,p+V(0,-l*.3,0)+n*.008+x*sway*.4,p+V(0,-l*.65,0)+n*.006+x*sway,p+V(0,-l,0)+n*.004+x*sway*1.2],r,col,W,14,name='cord',up=(0,0,-1),low=2);return s.tassel(p+V(0,-l,0)+n*.004+x*sway*1.2,tc or col,W,tl,r*1.15,cap)
    def tassel(s,p,col,W,l=.075,r=.013,cap=None,n=None,nu=10,low=2):
        """a bound head and a skirt of threads"""
        p=np.array(p,float);d=V(0,-1,0) if n is None else norm(np.array(n,float));cp=steel(cap if cap is not None else 0xd8a23e,0xffe0a0,.001,wear=0)
        s.tube([p+d*x for x in (-.004,.000,.012,.014)],[r*.60,r*.95,r*1.0,r*.7],cp,W,8,'metal',name='ferrule',low=1)
        def tas(q): z=tri(q['u']*9);o=fill(len(z),col)*(1.1-.35*q['v'])[:,None];return dict(rgb=mix(o,mul(col,.42),z<.24))
        return s.tube([p+d*(.012+l*x) for x in (0,.18,.5,.95,1.)],[r*.85,r*1.15,r*1.4,r*1.7,r*.9],tas,W,nu,name='tassel',shape=lambda v,a:1+.07*np.cos(a*5)*v,low=low)
    def hangw(s,a,y1=1.22,second=True,l=.11):
        """weights of cloth hung from the belt at angle a"""
        a=(a+np.pi)%(2*np.pi)-np.pi
        if abs(a)<.55: return s.hang('hips','sash',y1-.005,y1-l,('sash1',.95,.78) if second else None)
        if abs(a)>2.45 and 'cape0' in s.place and s.place['cape0'][0]=='hips': return s.hang('hips','cape0',y1,y1-l,('cape1',.90,.74))
        return s.hang('hips','flapA' if a>0 else 'flapB',y1,y1-l)
    def flapw(s,y1,l=.12):
        """skirts: each side follows its own thigh, the middle takes half of both"""
        def f(P): t=ss(y1,y1-l,P[:,1]);x=ss(-.12,.12,P[:,0]);o=np.zeros((len(P),len(BONES)));o[:,IX['hips']]=1-t;o[:,IX['flapA']]=t*x;o[:,IX['flapB']]=t*(1-x);return o
        return f
    def robew(s,y1=1.24,l=.12):
        """long robes: thighs carry the sides, the tail bones carry the back"""
        f0=s.flapw(y1,l)
        def f(P):
            o=f0(P);z=ss(.02,.12,P[:,2])*ss(.20,.06,np.abs(P[:,0]));t=ss(y1,y1-l,P[:,1]);b=np.zeros_like(o);q=ss(.95,.70,P[:,1]);b[:,IX['hips']]=1-t;b[:,IX['cape0']]=t*(1-q);b[:,IX['cape1']]=t*q;return o*(1-z)[:,None]+b*z[:,None]
        return f
    def tailbone(s,y=1.215): s.place['cape0']=('hips',V(0,y,s.rz-.01));s.place['cape1']=('cape0',V(0,y-.375,s.rz+.035));return s
    def panel(s,paint,a=0.,w=.09,y1=1.225,y0=.60,out=.006,flare=.06,point=0.,wave=.006,ragged=0.,thick=.009,lining=None,W=None,nu=10,nv=13,seed=0,taper=0.,fringe=None,low=3,curl=6.,name='panel',**k):
        """a cloth hung from the belt at angle a. point>0 makes a tip, <0 a swallow tail"""
        U=np.linspace(-1,1,nu+1);Vv=np.linspace(0,1,nv)[:,None];bot=y0-point*(1-np.abs(U))+(ragged*(np.arange(nu+1)%2-.5)*2*(.6+.4*np.sin(np.arange(nu+1)*2.3+seed)) if ragged else 0);y=y1+(bot[None]-y1)*Vv;kk=np.clip((y1-y)/.5,0,3);n=V(math.sin(a),0,-math.cos(a));t=V(math.cos(a),0,math.sin(a));ww=w*(1+taper*Vv)
        x=U[None]*ww;base=s.rim(a,0,out);rad=1/(.17+.04*np.abs(math.sin(a)));o=flare*kk**.8+wave*np.sin(U*3.4+kk*5+seed)*ss(.03,.35,kk)-(x**2)*rad*.5*np.clip(1-kk*.3,.4,1);P=base*[1,0,1]+n*o[...,None]+t*x[...,None]+V(0,1,0)*y[...,None];r=s.sheet(P,thick,paint,(s.hangw(a,y1) if W is None else W),np.zeros(P.shape)+n,name=name,lining=lining,ldens=.4,low=low,**k)
        if fringe is not None: s.fringe(P[-1],fringe,(s.hangw(a,y1) if W is None else W))
        return r
    def fringe(s,E0,f_,W,step=.016):
        """threads along the lower edge E0 of a cloth"""
        fc,fl=f_ if isinstance(f_,tuple) else (f_,.045);L=np.linalg.norm(np.diff(E0,axis=0),axis=1).sum();m=max(5,int(L/step));e=curve(E0,m)
        for i in range(m):
            p=(e[i]+e[i+1])/2;s.shared('fringe%x'%fc,i,2,lambda **c:s.tube([p+V(0,.006,0),p-V(0,fl*.5,0),p-V(0,fl*(1+.12*math.sin(i*2.)),0)],[.0052,.0062,.0042],lambda q:dict(rgb=fill(len(q['u']),fc)*(1.05-.35*(tri(q['u']*3)<.3))[:,None]),W,4,caps=(0,.6),low=1,name='fringe',**c))
    def skirt(s,paint,y1=1.235,y0=.80,a0=-np.pi,a1=np.pi,flare=.42,out=.004,fold=.022,n=9.5,nu=30,nv=10,ragged=0.,thick=.009,lining=None,W=None,seed=0,pw=.9,name='skirt',ldens=.4,fringe=None,**k):
        """a sheet around the hips between two angles; y0 may depend on the angle"""
        full=a1-a0>6.2;t=np.linspace(a0,a1,nu+1);Y0=fn(y0)(t)
        if ragged: Y0=Y0+ragged*np.where(np.arange(nu+1)%2>0,1,-1)*(.55+.45*np.sin(np.arange(nu+1)*2.3+seed))
        Vv=np.linspace(0,1,nv)[:,None];y=y1+(Y0[None]-y1)*Vv;kk=np.maximum((y1-y)/.5,0);f_=fold*np.sin(t*n+.6*np.sin(kk*4)+seed)*ss(.04,.5,kk)+fold*.4*np.sin(t*n*2.2+2+seed)*ss(.2,.9,kk);P=s.E(np.repeat(t[None],nv,0),out+(flare*kk**pw)*.17+f_,y)
        if full: P[:,-1]=P[:,0]
        if fringe is not None: s.fringe(P[-1],fringe,(s.flapw(y1) if W is None else W))
        return s.sheet(P,thick,paint,(s.flapw(y1) if W is None else W),P-V(0,0,.006)-np.stack([0*y,y,0*y],-1),name=name,lining=lining,ldens=ldens,wrap=full,**dict(dict(fine=fold>.012),**k))
    def pouch(s,a,y=1.18,w=.036,h=.044,d=.022,col=0x4e3f41,trim=None,W=None,c=None,out=.012,stud=0xe2a845,q=None,yaw=None):
        """a little box with a folded lid and a stud"""
        yaw=a if yaw is None else yaw;p=s.rim(a,y,d+out) if c is None else np.array(c,float);R=rot(0,-yaw,0);n=R@V(0,0,-1);w_=W if W is not None else s.hipw(1.2);tr=mul(col,1.5) if trim is None else trim;pt=fab(col,folds=0,stitch=False,mat=2,over=lambda q_,o:mix(o,mul(col,.55),aaw(np.abs(np.abs(q_['P']@(R@V(1,0,0))-p@(R@V(1,0,0)))-w*.72)-.0012,q_)))
        s.solid_box(p,(w,h,d),R,pt,w_,'leather',bev=.22,name='pouch',dens=.8,low=2);L=[]
        for v,(yy,z) in enumerate(((h*.99,d*.9),(h*1.10,d*.2),(h*1.10,-d*.85),(h*.80,-d*1.18),(h*.05,-d*1.20),(-h*.02,-d*1.16))): L.append([p+R@V(x*w*1.05,yy-(.004*(1-abs(x)) if v==5 else 0)*3,z) for x in (-1,-.5,0,.5,1)])
        L=np.array(L);s.sheet(L,.0045,fab(mul(col,1.12),trim=tr,tw=.0055,folds=0,mat=2),w_,L-p,'leather',name='lid',inner=False,low=2);s.solid_box(p+R@V(0,-.002,-d*1.26),(.0055*w/.036,.0130*h/.044,.0045),R,steel(stud,0xffe9b0,.001,wear=0),w_,low=1);return p
    def plaque(s,p,n,w,h,paint,W,up=(0,1,0),thick=.008,bend=0.,nu=4,nv=3,bw=.006,mat='metal',name='plaque',**k):
        """a small bent plate: brooches, badges, scales"""
        n=norm(np.array(n,float));y=np.array(up,float);y=norm(y-n*(y@n));x=np.cross(y,n);p=np.array(p,float);return s.plate(lambda U,Q,l:p+x*((U-.5)*2*w)[...,None]+y*((.5-Q)*2*h)[...,None]+n*(l-bend*((U-.5)*2)**2)[...,None],2*w,2*h,nu,nv,thick,paint,W,np.zeros((nv+4,nu+4,3))+n,name=name,bw=bw,rise=k.pop('rise',.0022),**dict(dict(inner=False),**k))
    # ================================================================== cloaks
    def cape(s,paint,y0=.45,spread=2.2,h1=1.755,flare=.55,fold=.022,n=9,ragged=0.,off=.032,thick=.010,lining=None,seed=0,nu=36,nv=11,W=None,reach=.12,name='cape',mid=1.56,out=0.,c=np.pi,**k):
        """cloth over the shoulders, open in front; spread(y) is the half angle it covers from the back"""
        sp=fn(spread);U=np.linspace(-1,1,nu+1);Y0=fn(y0)(c+U*sp(np.array([.5]))[0])
        if ragged: Y0=Y0+ragged*np.where(np.arange(nu+1)%2>0,1,-1)*(.55+.45*np.sin(np.arange(nu+1)*2.3+seed))
        hs=np.array([h1,h1-.035,h1-.075,1.655,1.62,mid]);S1=lambda P:s.Ut(P,reach,.08);rows=[];rr=None
        for h in hs: t=c+U*sp(np.array([min(h,1.62)]))[0];P,D=s.tor(t,np.full(nu+1,h),off+.004*np.sin(t*6+seed)*(h<1.70),S1);rows.append(P);rr=P
        r1=np.hypot(rr[:,0],rr[:,2]-.010);r1=nd.gaussian_filter1d(np.maximum(r1,nd.maximum_filter1d(r1,5)*.97),1.6,mode='nearest')
        for v in np.linspace(0,1,nv-1)[1:]:
            y=mid+(Y0-mid)*v;t=c+U*sp(y);kk=np.clip((mid-y)/1.0,0,2);f_=fold*(np.sin(t*n+1.2*np.sin(kk*3)+seed)*ss(0,.35,kk)+.45*np.sin(t*n*2.1+seed*2)*ss(.1,.6,kk));r=r1*(1+flare*kk**.85)+f_+out*kk;rows.append(np.stack([np.sin(t)*r,y,.010-np.cos(t)*r],1))
        P=np.array(rows);return s.sheet(P,thick,paint,(s.capew() if W is None else W),P-V(0,1.5,.01)*[0,1,1]*[1,0,1]-np.stack([0*P[...,0],np.minimum(P[...,1],1.55),0*P[...,0]],-1),name=name,lining=lining,ldens=k.pop('ldens',.4),**dict(dict(fine=True),**k))
    def capew(s,y0=1.66,y1=1.05,lift=.50,t1=.16,r0=.27,r1=.09):
        g_=s.fig.capew(y0,y1);T=s.fig.torso;arm=s.fig.armw
        def f(P): # the front edges stay with the chest, the shoulders lift their share of the cloth
            k=(.30+.70*ss(-.07,.05,P[:,2]))[:,None];o=g_(P)*k+T(P)*(1-k)
            for q,sg in (('A',1),('B',-1)): t=(P-s.J['shoulder'+q])@(s.fig.u*[sg,1,1]);r=np.linalg.norm(P-s.J['shoulder'+q]-(s.fig.u*[sg,1,1])*t[:,None],axis=1);a=(lift*ss(-.04,t1,t)*ss(r0,r1,r)*ss(0,.08,sg*P[:,0]-.03-1.6*np.clip(s.J['shoulder'+q][1]-.03-P[:,1],0,.13)))[:,None];o=o*(1-a)+arm(q)(P)*a
            return o
        return f
    # ================================================================== trinkets
    def beads(s,pts,r,paint,W=None,n=20,flat=1.,raw=False,skin=True,nu=6,low=2,name='beads'):
        """a string of beads in one strip; paint may be a list of colours"""
        c=curve(pts,n) if not raw else np.asarray(pts,float);W=s.fig.torso if W is None else W
        if skin: # lie on the chest, never inside it
            for i in range(len(c)):
                for _ in range(12):
                    d=float(s.T(c[i][None])[0])
                    if d>=r*.75: break
                    q=V(c[i][0]*1.1,.35 if c[i][1]>1.72 else 0,-1.);c[i]=c[i]+norm(q)*(r*.8-d)
        m=len(c)-1;f=[];rr=[]
        for i in range(m): d=c[i+1]-c[i];f+=[c[i]+d*.06,c[i]+d*.30,c[i]+d*.70,c[i]+d*.94];rr+=[r*.30,r*.95,r*.95,r*.30]
        pal=[C(x) for x in paint] if isinstance(paint,(list,tuple)) else None
        def pt(q): i=np.clip((q['v']*m).astype(int),0,m-1);z=q['v']*m-i;o=np.array([pal[j%len(pal)] for j in i]) if pal else fill(len(i),paint);o=o*(1.12-.45*ss(.55,1,np.abs(z-.5)*2))[:,None];return dict(rgb=mix(o,np.clip(o*1.5+.12,0,1),(np.abs(z-.35)<.12)&(np.abs(tri(q['u']*1.+.25)-.6)<.16)),spec=.5)
        return s.tube(f,rr,pt if (pal or not callable(paint)) else paint,W,nu,'metal' if pal is None and callable(paint) else 'leather',flat=flat,name=name,low=low,dens=1.1)
    def cowries(s,pts,r=.015,W=None,n=9,raw=False,skin=True,col=0xf2e8d6,low=2,nrm=None):
        """cowrie shells sewn side by side, slit outwards"""
        c=curve(pts,n) if not raw else np.asarray(pts,float);W=s.fig.torso if W is None else W;T_=np.gradient(c,axis=0)
        def pt(q): x=tri(q['v']);o=fill(len(x),col);a=q['u'];d=np.abs(a-.0)*1.;d=np.minimum(a,1-a);o=mix(o,mul(col,.40),(d<.045)&(q['v']>.12)&(q['v']<.88));o=mix(o,mul(col,.72),(d<.13)&(tri(q['v']*9)<.45)&(d>.045));return dict(rgb=o,spec=.6)
        for i,p in enumerate(c):
            t=norm(T_[i]);n_=norm(p*[1,0,1]-V(0,0,.006)) if nrm is None else norm(np.array(nrm,float))
            if skin:
                for _ in range(12):
                    d=float(s.T(p[None])[0])
                    if d>=r*.55: break
                    p=p+norm(V(p[0]*1.1,.35 if p[1]>1.72 else 0,-1.))*(r*.6-d)
            y=norm(np.cross(t,n_)) if abs(t[1])<.8 else t*0+V(0,1,0);y=norm(y-n_*(y@n_))
            s.shared('cowrie%x'%col,i,1,lambda **k:s.tube([p-y*r*1.25,p-y*r*.8,p,p+y*r*.8,p+y*r*1.25],[r*.25,r*.80,r,r*.72,r*.2],pt,W,8,'leather',flat=.95,up=n_,name='cowrie',low=low,**k))
        return s
    def tooth(s,p,d,l,r,col=0xf2e8d6,W=None,n=None,bend=.25,nu=6,low=2,mat='leather',flat=.8,key='tooth'):
        """fang, thorn, horn or crystal"""
        p=np.array(p,float);d=norm(np.array(d,float));n=V(0,0,-1) if n is None else np.array(n,float);n=norm(n-d*(n@d));c=[p+d*l*t+n*bend*l*t*t for t in (0,.35,.7,1.)]
        def pt(q): o=lerpc(q,mul(col,.62),mul(col,1.08),ss(.0,.5,q['v'])) if not callable(col) else col(q);return dict(rgb=mix(o,mul(col,.7),tri(q['u']*4)<.10),spec=.5) if not callable(col) else o
        return s.shared(key+(str(col) if not callable(col) else str(id(col))),0,1,lambda **k:s.tube(c,[r,r*.86,r*.52,r*.06],pt,W if W is not None else s.w1(chest=1),nu,mat,flat=flat,up=n,name='tooth',low=low,**k))
    def leaf(s,root,tip,w,paint,W,n=(0,.3,-1),nu=4,nv=5,bend=.12,cup=.18,key=None,i=0,m=3,shape=(.30,.85,1.,.62,.04),low=2,thick=False,ink=.8,mat='cloth',sp=.0012):
        """a leaf, petal or feather: seen from both sides"""
        root,tip=np.array(root,float),np.array(tip,float);d=tip-root;L=np.linalg.norm(d);y=d/L;n=np.array(n,float);n=norm(n-y*(n@y));x=np.cross(y,n);v=np.linspace(0,1,nv);u=np.linspace(-1,1,nu+1);wd=w*I2(v,np.linspace(0,1,len(shape)),shape);c=root+y*(v*L)[:,None]+n*(bend*L*4*v*(1-v))[:,None];P=c[:,None]+x*(u[None]*wd[:,None])[...,None]-n*(cup*np.abs(u)[None]*wd[:,None])[...,None]
        def go(**k): r=s.surf(P+n*sp,paint,W,np.zeros(P.shape)+n,mat,name='leaf',low=low,ink=ink,edge=True,dens=1.,**k);s.surf(P-n*sp,None,W,np.zeros(P.shape)-n,mat,name='leaf',low=low,cid=r['cid'],uv=r['uv']);return r
        return s.shared(key or str(id(paint)),i,m,go)
    def flower(s,c,n,r,col,heart,W,k=5,key=None,low=2):
        """five open petals and a long pistil"""
        c=np.array(c,float);n=norm(np.array(n,float));a=norm(np.cross(n,V(0,1,.1)));b=np.cross(n,a)
        def pp(q): v=q['v'];x=np.abs(q['u']-.5)*2;o=fill(len(v),col)*(1.06-.10*ss(.5,1,x))[:,None];o=mix(o,mul(col,.80),(x<.10)&(v<.70));return dict(rgb=mix(o,heart,ss(.30,.08,v)),ao=.30)
        for i in range(k): t=i*2*np.pi/k;d=a*math.cos(t)+b*math.sin(t);s.leaf(c+n*r*.05,c+d*r+n*r*.34,r*.52,pp,W,n=n,nu=4,nv=5,bend=-.10,cup=-.10,key=key or 'petal%x'%col,i=0,m=1,shape=(.25,.80,1.05,1.0,.45),low=low)
        s.tube([c,c+n*r*.45,c+n*r*.85+b*r*.12],[r*.07,r*.05,r*.11],lambda q:dict(rgb=mix(fill(len(q['v']),mul(col,.8)),heart,q['v']>.6)),W,5,caps=(0,.8),low=1,name='pistil');return s
    def coral(s,base,d,size,col=0xe8452c,W=None,seed=1,r=.014,depth=3):
        rs=np.random.RandomState(seed);W=W if W is not None else s.w1(chest=1);L=[]
        def grow(p,d,l,rr,k):
            q=p+d*l+rs.normal(0,.08,3)*l;L.append(([p,(p+q)/2+rs.normal(0,.10,3)*l,q],[rr,rr*.92,rr*.85],k==0))
            if k:
                for j in range(2+(rs.rand()>.6)): e=norm(d+rs.normal(0,.55,3));grow(q if j else (p+q)/2,e,l*.72,rr*.80,k-1)
        grow(np.array(base,float),norm(np.array(d,float)),size*.40,r,depth)
        def pt(q): o=fill(len(q['u']),col);return dict(rgb=mix(o,mul(col,1.5),((q['s']*190%1-.5)**2+(q['t']*190%1-.5)**2)<.05),spec=.3)
        for i,(p,rr,end) in enumerate(L): s.shared('coral%x'%col,i,3,lambda **k:s.tube(p,rr,pt,W,5,'leather',caps=(0,.9 if end else .5),name='coral',low=2 if i<8 else 1,**k))
        return s
    # ================================================================== hair
    def headw(s,**b): return s.w1(**(b or dict(head=1)))
    def hd(s,x,y,z): return s.hc+V(x,y,z)*s.hh         # head units -> model
    def hairp(s,col=None,rows=0,tip=None,hi=2.0,spec=.42):
        """hair as a cel painter lays it: one tone, dark parting lines, and in the sheen channel the shape of the shine, a band with a torn edge. The game lights it."""
        col=s.hair if col is None else col;lt=C(col).mean()>.5;dk=.72 if lt else .52
        def f(q):
            u,v=q['u'],q['v'];a=u*(rows or 3);k=tri(a+.5);o=fill(len(k),col)
            if rows:
                o=mix(o,mul(col,dk),k<.15);o=mix(o,mul(col,(1+dk)/2),(tri(a*3+.3)<.12)*(k>.3));o=mix(o,mul(s.skin,.50),(k<.15)*ss(.30,.02,v)*.8);saw=tri(a*2+.2);w=.035+.150*saw**1.3;sp=.5+(w-np.abs(v-.52-.05*np.sin(np.floor(a)*2.1)))/.16*(k>.22)-.5*(k<=.22)
            else:
                o=mix(o,mul(col,dk),(tri(u*5+.10*np.sin(v*6))<.10)*ss(.03,.15,v));o=mix(o,mul(col,(1+dk)/2),(tri(u*9+.2*np.sin(v*9))<.10)*ss(.35,.6,v));saw=tri(u*4+.3);w=.020+.120*saw**1.5;sp=.5+np.max([w-np.abs(v-.24-.03*np.sin(u*6.28)),w*.75-np.abs(v-.50+.03*np.sin(u*6.28)),w*.5-np.abs(v-.76)],0)/.13
            if tip is not None: o=mix(o,tip,ss(.55,.75,q['v']))
            return dict(rgb=o,spec=np.clip(sp,.04,1),ink=.9,ao=.35 if lt else .8)
        return f
    def locp(s,col=None,tip=None,root=None,ts=(.72,1.)):
        """a lock: rings where it is twisted, two dashes of shine along its back"""
        col=s.hair if col is None else col;lt=C(col).mean()>.5
        def f(q):
            o=fill(len(q['u']),col);u,v=q['u'],q['v']
            if tip is not None: o=mix(o,tip,ss(ts[0]+.06,ts[1]-.12,v))
            z=tri(v*q['Lv']/.046+u*.6+.10*np.sin(u*12));long=q['Lv']>.13;o=o*(1-(.22 if lt else .42)*ss(.15,.07,z)-.10*ss(.55,.15,z))[:,None];sp=.5+np.maximum((.115 if long else .060)+.03*z-np.abs(v-.27),(.050 if long else -.1)+.03*z-np.abs(v-.58))/.12-.45*(z<.13);return dict(rgb=o,spec=np.clip(sp,.04,1),ao=.35 if lt else .8)
        return f
    def crown(s,knot=(0,.118,.075),rows=22,paint=None,off=.010,depth=.0045,line=None,nv=9): return s.cap(s.vis,line or s.line,knot,rows,paint or s.hairp(rows=rows),off,depth,nv)
    def scalp(s,rows=0,off=.008,paint=None,line=None,depth=.0,knot=(0,.150,.020)): return s.cap(s.vis,line or s.line,knot,rows or 12,paint or s.hairp(rows=rows),off,depth,8)
    def hairset(s,h0=None,h1=None,h2=None):
        """where the hair hinges: h0 root of the long hair, h1 its middle, h2 bun or crown"""
        if h0 is not None: s.place['hair0']=('head',np.array(h0,float))
        if h1 is not None: s.place['hair1']=('hair0',np.array(h1,float))
        if h2 is not None: s.place['hair2']=('head',np.array(h2,float))
        return s
    def hairw(s,near=.115,far=.20,y0=None,top=False):
        c=s.hc;h=s.fig.hs;y0=y0 or c[1]-.02
        def f(P):
            d=np.linalg.norm((P-c-V(0,.02,.02))/[1,1.1,1],axis=1);out=ss(near*h,far*h,d);low=ss(y0-.10,y0-.42,P[:,1]);o=np.zeros((len(P),len(BONES)));o[:,IX['head']]=1-out
            if top: o[:,IX['hair2']]=out
            else: o[:,IX['hair0']]=out*(1-low);o[:,IX['hair1']]=out*low
            return o
        return f
    def frontw(s,y0=None,l=.22):
        y0=y0 or s.hc[1]+.05*s.fig.hs;s.place.setdefault('hair3',('head',s.hd(0,.05,-.05)))
        def f(P): t=ss(0,l,y0-P[:,1]);o=np.zeros((len(P),len(BONES)));o[:,IX['head']]=1-t;o[:,IX['hair3']]=t;return o
        return f
    def free(s,q,sh=True,r=(.114,.130,.130)):
        """keep a hair point out of the skull and off the shoulders"""
        c,h=s.hc,s.hh;e=(q-c-V(0,.018,.012)*h)/(V(*r)*h);l=np.linalg.norm(e)
        if l<1: q=c+V(0,.018,.012)*h+e/l*V(*r)*h
        if sh and q[1]<1.84:
            d=float(s.Ut(q[None],.10)[0])
            if d<.034: n=norm(V(q[0]*.6,.25,q[2]-.01));q=q+n*(.034-d)
        return q
    def path(s,p,d,ln,wind=(0,-.2,.9),grav=.9,n=6,rs=None,curl=.04,sh=True,wave=0.,ph=0.):
        """a strand that leaves the skull, bends with the wind and falls"""
        w=V(*wind);pts=[p-d*.012];q=p.copy();v=norm(d);st=ln/n
        for j in range(n):
            v=v*.62+w*.55*(j+1)/4+V(0,-grav*.16*(j+1),0)+(rs.normal(0,curl,3) if rs is not None else 0);v=norm(v);side=norm(np.cross(v,V(0,0,1))+1e-6);q=q+v*st+side*wave*math.sin(j*1.9+ph)
            if j>0: q=s.free(q,sh)
            pts.append(q.copy())
        return pts
    def roots(s,n,ymin=.03,front=.55,seed=0):
        """points spread over the hairy part of the skull"""
        r=np.random.RandomState(seed);i=np.arange(n*3)+.5;y=1-2*i/(n*3);p=np.stack([np.sqrt(1-y*y)*np.cos(i*2.39996),y,np.sqrt(1-y*y)*np.sin(i*2.39996)],1);p=norm(p+r.normal(0,.03,p.shape));k=(p[:,1]>ymin)&~((p[:,2]<-front)&(p[:,1]<.62));p=p[k];r.shuffle(p);p=p[:n];return s.hc+(V(0,.035,.018)+p*V(.098,.108,.116))*s.hh,p
    def locs(s,n=46,length=.42,r=.0140,paint=None,wind=(0,-.2,.9),grav=.9,lift=.05,ymin=.02,front=.55,seed=1,vary=.35,curl=.05,front_len=None,top=False,cuffs=.14,cuff=0xd8a83a,nu=6,seg=8,W=None,tip=.62,keep=None,m=5,low=3):
        """a head of locs; a few carry metal cuffs"""
        rs=np.random.RandomState(seed);R,N=s.roots(n,ymin,front,seed);pt=paint or s.locp();w=(s.hairw(top=top) if W is None else W);cp=steel(cuff,mul(cuff,1.3),.002,wear=0)
        for i,(p,nn) in enumerate(zip(R,N)):
            if keep and not keep(nn): continue
            L=length*(1-vary*rs.rand())
            if front_len and nn[2]<-.10: L=front_len*(1-.3*rs.rand())
            pts=s.path(p,norm(nn*.62+V(0,lift*3,0)),L,wind,grav,6,rs,curl);rr=r*(1+.22*(rs.rand()-.4))
            s.shared('loc%d'%id(pt),i,m,lambda **k:s.lock(pts,rr,pt,w,nu,seg,tip=tip,dens=.8,low=low,**k))
            if rs.rand()<cuffs: s.shared('lcuff%x'%cuff,0,1,lambda **k:s._cuff(pts,rs.uniform(.45,.9),rr*1.03,cp,w,**k))
        return s
    def _cuff(s,pts,t,r,paint,W,l=.018,nu=7,n=40,cid=None):
        c=curve(pts,n);i=int(t*n);p=c[i];d=norm(c[min(n,i+1)]-c[max(0,i-1)]);C_=np.array([p-d*l*.5,p-d*l*.42,p+d*l*.42,p+d*l*.5]);return s.tube(C_,[r*.92,r*1.14,r*1.14,r*.92],paint,W,nu,'metal',name='loccuff',low=1,**({} if cid is None else dict(cid=cid)))
    def braid(s,pts,r,paint=None,W=None,cuffs=(),cuff=0xd8a83a,taper=.45,tail=.6,nu=6,flat=.72,key='braid',i=0,m=2,low=3,step=1.35):
        """a plait: two rows of lobes set half a step apart"""
        c=curve(pts,60);L=np.linalg.norm(np.diff(c,axis=0),axis=1).sum();k=max(4,int(L/(r*2*step*.95)));n=k*2;c=curve(pts,n);t=np.linspace(0,1,n+1);rr=r*(1-taper*t);W=(s.hairw() if W is None else W);col=s.hair
        def pt(q):
            v=q['v']*k;u=q['u'];side=np.where((u>.25)&(u<.75),.5,0);z=(v+side)%1;x=np.abs(((u*2)%1)-.5)*2;o=fill(len(v),col);w=(z-.35*x)%1;o=mix(o,mul(col,.38),w<.13);o=mix(o,mul(col,.62),(np.abs(w-.76)<.05));return dict(rgb=o,spec=np.clip(.5+(.15-np.abs(w-.45)-.10*x)/.10,.04,1)*(.55+.45*(tri(q['v']*2)>.35)),ink=.9)
        sh=lambda v,a:1+.17*np.where(np.cos(a)>=-1e-9,1,-1)*np.where((np.round(v*n).astype(int)%2)>0,1,-1)
        s.shared(key,i,m,lambda **kk:s.tube(c,rr,paint or pt,W,nu,'hair',caps=(0,tail*2),name='hairbraid',flat=flat,shape=sh,up=(1,0,0),dens=.8,low=low,**kk));cp=steel(cuff,mul(cuff,1.3),.002,wear=0)
        for q in cuffs: s.shared('bcuff%x'%cuff,0,1,lambda **kk:s._cuff(pts,q,r*(1-taper*q)*1.06,cp,W,l=r*1.3,**kk))
        return s
    def clump(s,pts,r,paint=None,W=None,n=9,nu=6,flat=.45,up=(0,0,-1),tip=.04,key='clump',i=0,m=5,low=3,prof=([0,.10,.40,.75,1],[.72,1.,1.05,.72,.05])):
        """a tapering ribbon of smooth hair"""
        c=curve(pts,n);rr=r*I2(np.linspace(0,1,n+1),*prof);s.shared(key,i,m,lambda **k:s.tube(c,rr,paint or s.hairp(),(s.hairw() if W is None else W),nu,'hair',flat=flat,up=up,caps=(0,.4),name='hairclump',dens=.8,low=low,**k));return s
    def mane(s,n=46,length=.60,r=.022,paint=None,wind=(0,-.2,.6),grav=.9,wave=.0,flip=0.,ymin=.02,front=.55,seed=1,vary=.3,W=None,m=6,flat=.45,nu=6,seg=9,keep=None,curl=.03,lift=.05,low=3,front_len=None,prof=([0,.10,.40,.75,1],[.72,1.,1.05,.72,.05]),pts_=7):
        """long smooth or wavy hair in tapering clumps; flip turns the tips outwards"""
        rs=np.random.RandomState(seed);R,N=s.roots(n,ymin,front,seed);pt=paint or s.hairp();W=(s.hairw() if W is None else W)
        for i,(p,nn) in enumerate(zip(R,N)):
            if keep and not keep(nn): continue
            L=length*(1-vary*rs.rand())
            if front_len and nn[2]<-.10: L=front_len*(1-.3*rs.rand())
            q=s.path(p,norm(nn*.62+V(0,lift*3,0)),L,wind,grav,pts_,rs,curl,wave=wave,ph=rs.rand()*6)
            if flip: d=norm(nn*[1,0,1]+rs.normal(0,.3,3)*[1,0,1]);q[-1]=q[-1]+(d*.8+V(0,.35,0))*flip*(.6+.8*rs.rand());q[-2]=q[-2]+d*flip*.25
            s.clump(q,r*(1+.35*(rs.rand()-.4)),pt,W,seg,nu,flat,up=np.cross(nn,q[2]-q[1]),key='mane%d'%id(pt),i=i,m=m,low=low,prof=prof)
        return s
    def fall(s,n,a1,lat,length,r,paint=None,spread=.35,lean=.02,flick=.05,sway=.02,seed=0,W=None,m=6,flat=.40,nu=6,seg=11,a0=None,low=3,up=.0,vary=.18,prof=([0,.08,.35,.70,.86,1],[.70,1.,1.12,1.,.66,.04]),out=1.,c=0.,free=(.114,.130,.130),key='fall'):
        """one layer of long hair: locks lie on the skull from latitude lat, hang down the back, their tips flick out"""
        rs=np.random.RandomState(seed);pt=paint or s.hairp();W=(s.hairw() if W is None else W);H=s.hh;O=s.hc+V(0,.035,.018)*H;R=V(.101,.110,.119)*H*out;a0=-a1 if a0 is None else a0;Lf=length if callable(length) else (lambda a:length+(min(length,.150)-length)*float(ss(.85,1.45,abs(a))))      # over the shoulders only the short locks
        for i in range(n):
            a=c+a0+(a1-a0)*((i+.5)/n+rs.uniform(-.2,.2)/n);L=Lf(a)*(1-vary*rs.rand());sx,cz=math.sin(a),math.cos(a);la=lat+rs.uniform(-.12,.12);P=[O+V(sx*math.cos(f),math.sin(f),cz*math.cos(f))*R for f in np.linspace(la,.10,4)];ph=rs.rand()*6.28;side=1 if sx>=0 else -1
            for t in (.18,.38,.60,.80,1.):
                g_=1+spread*t**1.2;p=O+V(sx*R[0]*g_+sway*math.sin(t*5.5+ph)*t,-t*L+up*t*t,cz*R[2]*(1+spread*.35*t)+lean*t+sway*.5*math.cos(t*5+ph)*t);P.append(s.free(p,True,free))
            k=flick*(.6+.8*rs.rand());d=V(side*(.35+.65*abs(sx)),0,.35+.4*cz);P[-1]=P[-1]+d*k+V(0,k*.75,0);P[-2]=P[-2]+d*k*.30-V(0,k*.10,0);P[-3]=P[-3]-d*k*.10
            s.clump(P,r*(1+.4*(rs.rand()-.45)),pt,W,seg,nu,flat,up=np.array([cz,0,-sx]),key=key+'%d'%id(pt),i=i,m=m,low=low,prof=prof)
        return s
    def tail(s,K,d,n,length,r,paint=None,spread=.5,wind=(0,-.1,.3),grav=.9,wave=.02,curl=.03,seed=0,W=None,seg=12,nu=6,flat=.5,vary=.25,pts=9,key='tail',m=5,disc=.022,low=3,sh=True,prof=([0,.08,.35,.72,.88,1],[.55,1.,1.15,.95,.6,.04]),fan=None):
        """hair gathered at K that bursts out along d and falls, in wavy tapering locks"""
        rs=np.random.RandomState(seed);pt=paint or s.hairp();W=(s.hairw() if W is None else W);K=np.array(K,float);d=norm(np.array(d,float));e1=norm(np.cross(d,V(0,0,1) if abs(d[2])<.8 else V(1,0,0)));e2=np.cross(d,e1)
        for i in range(n):
            a=i*2.39996+rs.rand()*.5;k=math.sqrt((i+.5)/n);o=e1*math.cos(a)+e2*math.sin(a);v=norm(d+o*k*spread);q=s.path(K+o*k*disc,v,length*(1-vary*rs.rand()),wind,grav,pts,rs,curl,sh=sh,wave=wave,ph=rs.rand()*6.28);s.clump(q,r*(1+.4*(rs.rand()-.45)),pt,W,seg,nu,flat,up=np.cross(o,d),key=key+'%d'%id(pt),i=i,m=m,low=low,prof=prof)
        return s
    def curls(s,n=90,r=.017,out=.030,paint=None,ymin=-.25,front=.62,seed=2,top=.0,size=1.,W=None,nu=5,seg=6,low=3,ymax=9,m=4,big=1.):
        """a cloud of coils: each one a short spring that ends in the air"""
        rs=np.random.RandomState(seed);R,N=s.roots(n,ymin,front,seed);pt=paint or s.locp();W=(s.hairw(.15,.30) if W is None else W)
        for i,(p,nn) in enumerate(zip(R,N)):
            if nn[1]>ymax: continue
            o=out*(.6+.8*rs.rand())+top*max(0,nn[1]);t=norm(np.cross(nn,rs.normal(size=3)));b=np.cross(nn,t);q=.026*size*(.8+.5*rs.rand());c=p+nn*o
            pts=[p-nn*.01,p+nn*o*.55+t*q*.5,c+t*q+b*q*.2,c+nn*q*.8+b*q*.9,c+nn*q*1.1-t*q*.7+b*q*.2,c+nn*q*.7-t*q*.9-b*q*.6];rr=r*(.85+.4*rs.rand());s.shared('curl%d'%id(pt),i,m,lambda **k:s.lock(pts,rr*big,pt,W,nu,seg,tip=.35,dens=.8,low=low,**k))
        return s
    def band(s,paint,y=.070,h=.020,off=.012,tilt=.10,W=None,thick=.005,nu=30,n=3,bulge=.002,name='headband',mat='cloth',dens=1.2,a0=-np.pi,a1=np.pi,sdf=None):
        """a cloth or a circlet around the head"""
        a=np.linspace(a0,a1,nu+1);v=np.linspace(1,-1,n)[:,None];yy=y+h*v+tilt*np.cos(a)*-.10;O=np.stack([0*yy,yy,0*yy+.012],-1);D=np.stack([np.sin(a),0*a,-np.cos(a)],-1);P=cast(sdf or s.vis.H,O,np.repeat(D[None],n,0),.24,off+bulge*(1-v**2),.002);P=P*s.hh+s.hc;full=a1-a0>6.2
        if full: P[:,-1]=P[:,0]
        return s.sheet(P,thick,paint if callable(paint) else fab(paint,folds=.3,stitch=False),W if W is not None else s.w1(head=1),np.repeat(D[None],n,0),mat,name=name,wrap=full,inner=False,dens=dens)
    def hats(s,prof,paint,c,tilt=(0,0,0),W=None,nu=28,mat='cloth',shape=None,thick=.008,lining=None,name='hat',**k):
        """anything turned around a vertical axis on the head: rows of (radius, height) in metres"""
        R=rot(*tilt);a=np.linspace(np.pi,3*np.pi,nu+1);P=np.array([[c+R@V(math.sin(x)*r*(1 if shape is None else shape(x,i)),y,-math.cos(x)*r*(1 if shape is None else shape(x,i))) for x in a] for i,(r,y) in enumerate(prof)]);P[:,-1]=P[:,0];return s.sheet(P,thick,paint,W if W is not None else s.w1(head=1),P-c+V(0,.05,0),mat,name=name,wrap=True,lining=lining,**k)
    def earrings(s,kind='hoop',col=0xe6b040,r=.025,t=.0050,q='AB',drop=.0,low=2,yaw=.85):
        s.both('ear','head',s.hd(.098,-.034,.004));c=s.hd(.1120,-.055,-.010);W=s.w1(earA=1);gold=steel(col,mul(col,1.35),.0015,wear=0)
        def f():
            if kind=='hoop': # an upright oval ring, turned so that it reads from the front, thick below
                ca,sa=math.cos(yaw),math.sin(yaw);a=np.linspace(0,2*np.pi,19);o=c+V(.0045,-r*1.10-drop+.004,-.002);s.tube([o+V(math.sin(x)*r*.80*sa,math.cos(x)*r*1.12,math.sin(x)*r*.80*ca) for x in a],t*(1-.32*np.cos(a)),gold,W,7,'metal',name='earring',up=(ca,0,-sa),low=low);s.dome(c+V(.004,.002,-.004),(.8,0,-.6),t*1.15,t*.8,gold,W,low=1,nu=6)
            if kind=='ring': s.tube([c+V(.002,0,0)+V(0,math.cos(a)*.0105,math.sin(a)*.0105) for a in np.linspace(-1.2,4.3,9)],t,gold,W,6,'metal',name='earring',up=(1,0,0),caps=(.8,.8),low=low)
            if kind=='disc':
                def sp(q): x=q['P'][:,2]-(c[2]);y=q['P'][:,1]-(c[1]-r-.006);d=np.hypot(x,y)/r;a=np.arctan2(y,x)/(2*np.pi);o=fill(len(d),col);return dict(rgb=mix(o,mul(col,.36),(np.abs((d*2.4-a)%1-.5)<.17)&(d<.9)),spec=.5)
                p=c+V(.004,-r-.006,0);a=np.linspace(0,2*np.pi,17);P=np.array([[p+V(x,math.cos(b)*rr,math.sin(b)*rr) for b in a] for rr,x in ((r*.02,.005),(r*.86,.005),(r,.003),(r,-.003),(r*.86,-.005),(r*.02,-.005))]);P[:,-1]=P[:,0];s.surf(P,sp,W,P-p,'metal',wrap=True,name='earring',low=low)
            if kind=='drop': s.tube([c+V(.002,0,0),c+V(.003,-.012,0)],.0022,gold,W,5,'metal',name='earring',low=1);s.tube([c+V(.003,-y,0) for y in (.010,.018,.034,.048,.056)],[.003,.0075,.0095,.006,.001],gold,W,6,'metal',name='earring',low=low)
        s.on(q,f);return s
    # ================================================================== finishing
    def bake(s,name,out=None,**meta):
        import time;t=time.time();s.meta=dict(s.meta,look=name,**meta);s.paint();s.visage.finish();out=out or os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/models',name+'.js');r=s.save(out,name);lod=[sum(_lod(p,k) for p in s.parts) for k in (1,2)];print(name,r,'lod',lod,f'{time.time()-t:.1f}s',flush=True);return r
def _lod(p,k):
    I,J=p['P'].shape[1],p['P'].shape[0]
    if p['low']<=k: return 0
    f=lambda n:len(range(0,n-1,max(1,min(1<<k,n-1))));return 2*f(I)*f(J)
