"""What Toussaint wears, from the skin out."""
from garb import *
COAT=0x3b3744;UNDER=0x2a2732;CRIM=0x85283f;CRIM2=0x5c1a2e;STEEL=0x5e5a66;EDGE=0x958c8f;GOLD=0xd8a23e;LEATH=0x2a262c;WOOD=0x7a4a2c
def dress(s,skin):
    fig=s.fig;J=s.J;T=fig.t_all;A=fig.arm['A'];Lg=fig.leg['A'];u=fig.u;S=J['shoulderA'];b,f=s.hb,s.hf;tw=fig.torso;aw=s.armw();mad=madras3();I2=np.interp
    black=fab(UNDER,folds=.6,stitch=False,seed=1);coat=lambda **k:fab(COAT,trim=CRIM,tw=k.pop('tw',.020),line=0x9a93a0 if k.pop('pipe',0) else None,**k);st=lambda **k:steel(STEEL,EDGE,**dict(dict(wear=.45),**k));small=steel(0x7a747e,0xb3aaab,.0016,wear=0);dia=steel(0x868088,0xb9b0b0,.0022,wear=.0,streak=.4)
    lin=lambda q:dict(rgb=mad(q)*.80);lin2=lambda q:dict(rgb=fill(len(q['P']),0x2a272f))
    # ---- 1. undershirt and its collar
    ys=[1.06,1.12,1.18,1.25,1.32,1.40,1.48,1.56,1.62]+[1.62]*6;el=[0]*9+[.20,.42,.64,.84,1.00,1.13];C_=np.array([(0,y,.010) for y in ys]);a=np.linspace(np.pi,3*np.pi,33);P,D=s.around(T,C_,a,np.where(np.array(ys)<1.6,.008,.002)[:,None],el);P[:,-1]=P[:,0];s.surf(P,black,tw,D,wrap=True,name='undershirt',dens=.55)
    def colw(P): t=ss(1.785,1.85,P[:,1]);o=np.zeros((len(P),len(BONES)));o[:,IX['chest']]=1-t;o[:,IX['neck']]=t;return o
    a=np.linspace(.13,2*np.pi-.13,25);P=[]
    for v in np.linspace(0,1,5): r=.083-.008*v;y=1.778+.066*v+(.010*np.cos(a)*-1)*v-.006*np.cos(a);P.append(np.stack([np.sin(a)*r*1.02,y,.020-.009*v-np.cos(a)*r],1))
    s.sheet(np.array(P),.0065,fab(0x2b2833,trim=0x3b3744,tw=.007,folds=.2,seed=3),colw,V(0,1.82,.015),name='collar',lining=black,ldens=.3)
    # ---- 2. sleeves gathered above the bracers
    ts=np.array([-.030,-.008,.02,.06,.11,.16,.21,.26,.31,.345,.38,.41,.44,.465,.49,.515,.54,.565,.585,.592]);th_=np.linspace(-np.pi/2,1.5*np.pi,23);t=ts[:,None];puff=I2(t,[-.03,0.02,.2,.32,.42,.50,.56,.585,.592],[-.004,.014,.017,.022,.034,.036,.026,.012,.002]);z=puff+.0075*np.sin(t*50+1.1*np.sin(th_*2+t*9))*ss(.36,.46,t)*ss(.592,.56,t)+.0070*np.sin(th_*3+7*t+1.2*np.sin(t*21))*ss(.02,.12,t)*ss(.45,.30,t);P,D=s.arm(A,ts,th_,z);P[:,-1]=P[:,0]
    s.sym(s.surf,P,fab(COAT,folds=1.25,stitch=False,dirs=(.95,.30),seed=5),aw,D,wrap=True,name='sleeve',dens=.9)
    # ---- 3. forearm wraps, bracer, straps, wrist ring, hand plate
    P,D=s.arm(A,np.linspace(.56,.79,8),14,.0055);
    def wraps(q): k=q['v']*9+.35*np.sin(q['u']*2*np.pi);o=fill(len(k),0x29262f);o=mix(o,0x17151b,tri(k)<.16);return dict(rgb=mix(o,0x3a3642,tri(k)>.86))
    s.sym(s.surf,P,wraps,aw,D,wrap=True,name='forearm',dens=.8)
    def aplate(c,w,ta,tb,off,nu,nv,thick,paint,W,sdf=A,rho=None,ridge=0.,**k):
        def at(U,Q,lift):
            d=(U-.5)*2;th0=c+d*w;t=ta(np.abs(d))*(1-Q)+tb(np.abs(d))*Q;D=f*np.cos(th0)[...,None]+b*np.sin(th0)[...,None];o=(off(t) if callable(off) else off)+lift+ridge*np.exp(-(d/.13)**2)
            if rho is not None: return S+u*t[...,None]+D*(rho(t,d)+lift)[...,None]
            return cast(sdf,S+u*t[...,None],D,.2,o,.001)
        m=at(np.array([[.5]]),np.array([[.5]]),np.zeros((1,1)))[0,0];r=np.linalg.norm(m-S-u*((m-S)@u));return s.sym(s.plate,at,2*w*r,abs(float(tb(np.zeros(1))[0]-ta(np.zeros(1))[0])),nu,nv,thick,paint,W,np.zeros((nv+4,nu+4,3))+b,**k)
    fore=s.w1(elbowA=.45,twA=.55);HP=np.pi/2
    def fret(q,o): # iron fretwork, as on the balconies of Pointe-à-Pitre
        x,y=q['x'],q['t'];c=q['Lv']*.60;d=np.abs(np.hypot(np.abs(x)-.016,y-c)-.0115)-.0011;d=np.minimum(d,np.abs(np.hypot(np.abs(x)-.007,y-c-.021)-.0068)-.0010);d=np.minimum(d,np.abs(np.hypot(np.abs(x)-.007,y-c+.021)-.0068)-.0010);d=np.minimum(d,np.maximum(np.abs(x)-.0009,np.abs(y-c)-.034));o=mix(o,mul(STEEL,.50),aaw(d-.0007,q));return mix(o,mul(STEEL,1.42),aaw(d+.0004,q)*.55)
    aplate(HP,1.05,lambda d:I2(d,[0,.42,.55,1],[.492,.552,.560,.592]),lambda d:I2(d,[0,1],[.775,.760]),lambda t:I2(t,[.49,.53,.575,.61],[.052,.046,.030,.0165]),7,7,.0070,st(art=fret,seed=1),fore,name='bracer',ridge=.0040,inner=False)
    c=cast(A,(S+u*.545)[None],b[None],.2,.050)[0];s.sym(s.gem,c,b,-u,.021,.034,.0062,dia,dia,fore)
    def ring(t0,t1,off,thick,paint,W,mat='cloth',nu=14,name='strap',sdf=A,**k): P,D=s.arm(sdf,[t0,(t0+t1)/2,t1],nu,off);P[:,-1]=P[:,0];s.sym(s.sheet,P,thick,paint,W,D,mat,name=name,wrap=True,inner=False,dens=.8,**k)
    cr=fab(CRIM,trim=CRIM2,tw=.003,folds=0,stitch=False);ring(.580,.603,.0110,.0060,cr,fore);ring(.690,.706,.0105,.0045,fab(0x3b3744,folds=0),fore);ring(.768,.796,.0150,.0075,small,s.w1(twA=.45,handA=.55),'metal')
    aplate(HP,.86,lambda d:.795+0*d,lambda d:I2(d,[0,1],[.880,.852]),.0085,5,4,.0050,st(bw=.006,seed=2,wear=.5),s.w1(handA=1),sdf=s.palm,name='handplate',inner=False,bw=.006,rise=.0022)
    # ---- 4. cuirass
    B=Prims().ell((0,1.55,.012),(.200,.215,.128),k=0).ell((0,1.38,.004),(.152,.18,.108),k=.10).ell((0,1.20,.006),(.162,.11,.114),k=.08).ell((0,1.69,.018),(.200,.075,.095),k=.06);B0=B
    def B(P): a,b_=B0(P),T(P)-.006;k=.05;h_=np.clip(.5+.5*(b_-a)/k,0,1);return b_*(1-h_)+a*h_-k*h_*(1-h_)
    def tplate(c,w,ytop,ybot,off,nu,nv,thick,paint,W=tw,ridge=0.,sdf=B,mirror=False,**k):
        k.setdefault('inner',False)
        def at(U,Q,lift):
            d=(U-.5)*2;t=c+d*w;y=ybot(d)*(1-Q)+ytop(d)*Q;D=np.stack([np.sin(t),0*t,-np.cos(t)],-1);return cast(sdf,np.stack([0*t,y,0*t+.010],-1),D,.45,off+lift+ridge*np.exp(-(d*w/.10)**2),.002)
        go=(lambda *a,**k:s.sym(s.plate,*a,**k)) if mirror else s.plate;d0=V(math.sin(c),0,-math.cos(c));return go(at,2*w*.17,float(ytop(np.zeros(1))[0]-ybot(np.zeros(1))[0]),nu,nv,thick,paint,W,np.zeros((nv+4,nu+4,3))+d0,name=k.pop('name','cuirass'),**k)
    g=lambda *a:(lambda d:I2(np.abs(d),a[0],a[1]))
    tplate(0,.66,g([0,.5,1],[1.712,1.738,1.752]),g([0,1],[1.640,1.650]),.0150,9,4,.0070,st(seed=3))
    tplate(0,.92,g([0,.45,1],[1.412,1.425,1.452]),g([0,1],[1.322,1.338]),.0130,11,4,.0070,st(seed=4),ridge=.004)
    tplate(0,.96,g([0,.45,1],[1.500,1.510,1.535]),g([0,.6,1],[1.385,1.402,1.418]),.0190,11,5,.0075,st(seed=5),ridge=.005)
    tplate(0,1.10,g([0,.30,.72,1],[1.680,1.676,1.660,1.612]),g([0,.45,.8,1],[1.462,1.480,1.512,1.545]),.0270,15,9,.0085,st(seed=6,bw=.011),ridge=.010,bw=.011,rise=.0042,name='breastplate')
    tplate(1.62,.50,lambda d:1.462+.012*d,lambda d:1.328+.0*d,.0120,6,5,.0065,st(seed=7),mirror=True)
    front=lambda th0,y,off:(lambda D:cast(B,V(0,y,.010)[None],D[None],.45,off)[0])(V(math.sin(th0),0,-math.cos(th0)))
    s.gem(front(0,1.655,.046),V(0,.10,-1),V(0,1,0),.040,.050,.0105,dia,steel(0x8c2a40,0xd06a78,.001,wear=0,streak=.3),s.w1(chest=1),frame=.34)
    riv=[]
    for t,y,o in ((.94,1.545,.0375),(.88,1.625,.0375),(.60,1.500,.0375),(.84,1.425,.0290),(.80,1.350,.0225)): p=front(t,y,o);riv.append((p,V(math.sin(t),0,-math.cos(t))))
    s.sym(s.rivets,riv,tw,small)
    # ---- 5. the long coat: yoke and back, high collar, armhole rings
    n=41;fr=np.array([.60,.60,.62,.66,.72,.80,.92,1.06,1.20,1.32]);yy=np.array([1.62]*6+[1.57,1.51,1.46,0]);el=np.array([1.06,.86,.66,.46,.27,.12,0,0,0,0]);edge=lambda a:I2(np.abs(a),[0,.30,.46,.95,1.95],[1.292,1.338,1.402,1.432,1.440]);U=np.linspace(-1,1,n);U=np.sign(U)*np.abs(U)**.92;TH=np.pi+U[None]*(np.pi-fr)[:,None];Y=np.repeat(yy[:,None],n,1);v=np.linspace(0,1,10)
    bot=edge(U*(np.pi-1.32));Y[6:]=np.array([lerp(1.60,bot,k) for k in (.18,.45,.74,1.)]);C_=np.stack([0*Y,Y,0*Y+.010],-1);E=np.repeat(el[:,None],n,1);D=np.stack([np.sin(TH)*np.cos(E),np.sin(E),-np.cos(TH)*np.cos(E)],-1);body=lambda P:np.minimum(T(P),B(P)-.004);fold=.0050*np.sin(TH*5+Y*9)*ss(1.66,1.5,Y);P=cast(body,C_,D,.5,.0265+fold+.0060*(np.arange(10)<6)[:,None],.002)
    def emblem(q,o): # his own mark: a forged butterfly between two chevrons
        k=.105;x,y=q['P'][:,0]/k,(q['P'][:,1]-1.560)/k;i=np.where((np.abs(x)<1.25)&(np.abs(y)<1.25)&(q['P'][:,2]>.06))[0]
        if not len(i): return o
        a_,y=np.abs(x[i]),y[i];up=poly_sd(a_,y,[(.05,.02),(.26,.46),(.62,.84),(1.06,.92),(1.00,.50),(.80,.18),(.44,-.04),(.07,-.07)],56);lo=poly_sd(a_,y,[(.06,-.13),(.40,-.10),(.74,-.22),(.80,-.50),(.60,-.70),(.50,-1.10),(.36,-.74),(.13,-.40)],56);body_=np.hypot(a_/.075,(y+.04)/.52)*.07-.07;ant=stroke(a_,y,[(.03,.44),(.10,.72),(.26,.98)],.022,.012)
        cut=np.minimum.reduce([poly_sd(a_,y,[(.82,.72),(.92,.60),(.82,.46),(.70,.60)]),poly_sd(a_,y,[(.24,.24),(.56,.62),(.60,.42),(.36,.12)]),poly_sd(a_,y,[(.56,.36),(.66,.52),(.80,.40),(.62,.14)]),poly_sd(a_,y,[(.26,-.22),(.52,-.24),(.62,-.40),(.46,-.56)]),stroke(a_,y,[(.50,-.62),(.50,-.90)],.016,.006)])
        m=np.minimum(np.minimum(np.maximum(np.minimum(up,lo),.022-cut),body_),ant)*k;w=o[i];w=mix(w,mul(COAT,.42),aaw(m-.0030,dict(px=q['px'][i] if np.ndim(q['px']) else q['px'])));px=dict(px=q['px'][i] if np.ndim(q['px']) else q['px']);w=mix(w,0xb5abae,aaw(m,px));w=mix(w,0xe6deda,aaw(np.maximum(m,-(m+.0016)),px)*(y>.0));o=o.copy();o[i]=w;return o
    s.sheet(P,.0095,coat(over=emblem,seed=8,folds=.8),tw,D,name='coat',lining=lin,ldens=.4)
    TH=np.pi+U[None]*(np.pi-.60);V_=np.linspace(0,1,7)[:,None];k=np.abs(U)[None];cx=np.sin(TH);cz=-np.cos(TH);r=.094+.010*(k>2)+V_*(.050+.030*np.sin(k*np.pi*.62))+.016*V_**4;yb=1.772+.022*(1-k**2)-.018*k**3;ht=.128-.030*k**2.2-.022*k**8;P=np.stack([cx*r*1.10,yb+V_*ht+0*TH,.030+cz*r*(1.0-.10*V_)],-1)
    s.sheet(P,.0115,fab(COAT,trim=CRIM,tw=.017,folds=.3,seed=9),s.w1(chest=.80,neck=.20),P-V(0,1.82,.030),name='highcollar',lining=fab(CRIM,trim=mad,tw=.017,folds=.4,seed=10),ldens=.9)
    P,D=s.arm(A,[-.062,-.034,-.006],22,.031);P[:,-1]=P[:,0];s.sym(s.sheet,P,.0085,cr,s.w1(clavA=.55,shM_A=.45),D,name='armhole',wrap=True,dens=.6,inner=False)
    # ---- 6. pauldrons: three lames over a strip of cloth
    TT=[-.118,-.098,-.060,-.010,.040,.085,.115];RR=[.046,.076,.102,.117,.124,.127,.129]
    pr=lambda k0,k1:(lambda t,d:k0+(k1)*t)
    aplate(HP+.06,.98,lambda d:.150+0*d,lambda d:I2(d,[0,1],[.262,.222]),0,7,4,.0075,fab(COAT,trim=CRIM,tw=.018,folds=.3,seed=11),s.w1(armA=1),rho=lambda t,d:.104+.030*(t-.15),name='flapcloth',bw=.018,rise=0)
    aplate(HP+.06,1.10,lambda d:.108+0*d,lambda d:I2(d,[0,1],[.205,.172]),0,9,4,.0085,st(seed=12),s.w1(shM_A=.15,armA=.85),rho=lambda t,d:.108+.20*(t-.108),name='lame3')
    aplate(HP+.06,1.24,lambda d:.050+0*d,lambda d:I2(d,[0,1],[.148,.110]),0,10,4,.0090,st(seed=13),s.w1(clavA=.10,shM_A=.45,armA=.45),rho=lambda t,d:.115+.20*(t-.05),name='lame2')
    def pfret(q,o): return fret(dict(q,Lv=q['Lv']*.92),o)
    aplate(HP+.10,1.40,lambda d:I2(d,[0,1],[-.105,-.070]),lambda d:I2(d,[0,1],[.092,.046]),0,13,8,.0105,st(seed=14,bw=.013,art=pfret),s.w1(clavA=.40,shM_A=.60),rho=lambda t,d:I2(t,TT,RR)+.004,name='pauldron',bw=.013,rise=.0050)
    # the standing flange on the neck side
    a=np.linspace(HP+.10-1.15,HP+.10+1.15,15);d=np.linspace(-1,1,15);P=np.array([[S+u*(t+.030*abs(e)**2)+(f*math.cos(x)+b*math.sin(x))*(r_*(1-.18*abs(e)**2.5)) for x,e in zip(a,d)] for t,r_ in ((-.092,.070),(-.108,.098),(-.120,.128))]);s.sym(s.sheet,P,.0095,st(seed=15,bw=.007,wear=.4),s.w1(clavA=.45,shM_A=.55),np.zeros(P.shape)-u,'metal',name='flange')
    rv=[]
    for t,r_,w in ((.066,.137,.95),(.066,.137,-.95),(.128,.140,.75),(.128,.140,-.75),(.186,.131,.62),(.186,.131,-.62)): x=HP+.06+w;Dn=f*math.cos(x)+b*math.sin(x);rv.append((S+u*t+Dn*(r_-.004),Dn))
    for i,w in enumerate((s.w1(clavA=.40,shM_A=.60),s.w1(clavA=.10,shM_A=.45,armA=.45),s.w1(shM_A=.15,armA=.85))): s.sym(s.rivets,rv[i*2:i*2+2],w,small)
    # ---- 7. madras sash, drum rope, buckle, knot and cords
    hip=s.w1(hips=.85,spine=.15);a=np.linspace(np.pi,3*np.pi,37);E0=s.ell(.176,.140)
    P=np.array([E0(a,g_+.012*np.sin(a*3+i*2.),0*a+y) for i,(y,g_) in enumerate(((1.198,1.05),(1.215,1.10),(1.245,1.085),(1.275,1.075),(1.300,1.045),(1.312,1.00)))]);P[:,-1]=P[:,0]
    def sash(q): o=mad(q);k=tri(q['v']*3.2+.12*np.sin(q['u']*31));o=mix(o,o*.62,(k<.13));return dict(rgb=o)
    s.sheet(P,.0075,sash,hip,P-V(0,1.25,.006),name='sash',wrap=True,inner=False)
    P=np.array([E0(a,g_,0*a+y) for y,g_ in ((1.302,1.035),(1.318,1.050),(1.340,1.030))]);P[:,-1]=P[:,0];s.sheet(P,.0075,fab(LEATH,trim=0xa59ea4,tw=.006,folds=0,stitch=False),s.w1(hips=.45,spine=.55),P-V(0,1.3,.006),'leather',name='girdle',wrap=True,inner=False)
    tw3=lambda v,a_:1+.13*np.cos(a_*3);rp=rope_paint(CRIM,3.)
    def rpaint(q): k=q['u']*3;z=tri(k);o=fill(len(k),CRIM);o=mix(o,mul(CRIM,.38),z<.20);o=mix(o,mul(CRIM,1.38),z>.72);return dict(rgb=mix(o,mul(CRIM,.70),(tri(q['v']*q['Lv']/.012+k*2)<.16)*(z>.2)))
    for y,g_,ph in ((1.268,1.155,0.),(1.234,1.175,1.)):
        a=np.linspace(0,2*np.pi,49);c_=E0(a,g_,y+.004*np.sin(a*2+ph));c_[-1]=c_[0];s.tube(c_,.0155,rpaint,hip,7,up=(0,1,0),shape=tw3,twist=60.,name='rope',dens=.9)
    fz=lambda x,y,o:V(x,y,.006-.140*1.175*math.sqrt(max(0,1-(x/(.176*1.175))**2))-o)
    s.gem(fz(0,1.252,.022),V(0,0,-1),V(0,1,0),.050,.058,.0125,dia,steel(0x77717c,0xb9b0b0,.001,wear=0,streak=.3),hip,frame=.36)
    kx=.078;kp=fz(kx,1.246,.022);nn=norm(V(kx*1.2,0,-.16));sx=V(-nn[2],0,nn[0])*-1;s.place['cordA']=('hips',kp+V(0,-.01,0));s.place['cordB']=('hips',V(-.165,1.205,-.085))
    loop=[kp+sx*x+V(0,y,0)+nn*z for x,y,z in ((-.030,.002,-.004),(-.022,.026,.006),(.004,.030,.016),(.024,.012,.016),(.018,-.018,.010),(-.008,-.024,.016),(-.026,-.006,.014),(-.010,.016,.022),(.016,.010,.022),(.020,-.012,.012))]
    s.tube(curve(loop,26),.0125,rpaint,hip,8,shape=tw3,twist=26.,name='knot',caps=(.7,.7),dens=.9)
    cw=lambda B_:s.hang('hips',B_,1.235,1.19)
    for x0,ln,sw in ((-.010,.205,-.012),(.022,.140,.016)):
        p0=kp+sx*x0+V(0,-.018,0)+nn*.010;pts=[p0,p0+V(0,-.05,0)+nn*.008+sx*sw*.4,p0+V(0,-ln*.6,0)+nn*.006+sx*sw,p0+V(0,-ln,0)+nn*.004+sx*sw*1.2];s.tube(curve(pts,20),.0105,rpaint,cw('cordA'),8,shape=tw3,twist=20.,name='cord',dens=.9);e=pts[-1]
        prof=[(.004,.011),(.000,.0165),(-.008,.0170),(-.010,.0150),(-.026,.0150),(-.028,.0180),(-.036,.0180),(-.038,.0145)];s.tube([e+V(0,y,0) for y,_ in prof],[r for _,r in prof],small,cw('cordA'),10,'metal',name='ferrule')
        def tas(q): z=tri(q['u']*9);o=fill(len(z),CRIM)*(1.1-.35*q['v'])[:,None];return dict(rgb=mix(o,mul(CRIM,.40),z<.22))
        s.tube([e+V(0,-.036-y,0)+nn*.004*y/.05 for y in (0,.012,.035,.062,.066)],[.0125,.0165,.0205,.0245,.012],tas,cw('cordA'),12,name='tassel',shape=lambda v,a_:1+.07*np.cos(a_*6)*v)
    # a palm-sized ka hangs at his left: barrel, skin, pegs, zigzag rope
    dc=V(-.176,1.110,-.092);ax=norm(V(-.10,1,.0));dw=s.hang('hips','cordB',1.225,1.19)
    def drum(q): v,k=q['v'],q['u']*12;o=fill(len(v),WOOD)*(1+.16*np.sin(k*np.pi*2+np.sin(v*9)))[:,None];z=np.abs(v-(.28+.44*tri(q['u']*7)))*q['Lv'];o=mix(o,0x2a1810,aaw(z-.0030,q));o=mix(o,0xe6d6b0,aaw(z-.0018,q));o=mix(o,0xe8d8b8,v>.90);return dict(rgb=mix(o,0x3a2014,(v<.05)|((v>.86)&(v<.90))))
    s.tube([dc+ax*y for y in (-.043,-.036,-.012,.016,.036,.043)],[.0235,.0255,.0300,.0305,.0285,.0265],drum,dw,14,'cloth',name='ka',caps=(.05,.05),dens=1.2)
    s.tube(curve([dc+ax*.040+V(.004,0,0),dc+ax*.075+V(.010,0,-.004),V(-.170,1.225,-.098)],6),.0042,rpaint,dw,6,name='kacord',low=2)
    # ---- 8. skirts of the coat, tassets, tabard, tail
    s.both('flap','hips',J['hipA']);s.place['sash']=('hips',V(0,1.20,-.165));s.place['sash1']=('sash',V(0,.88,-.185));s.place['cape0']=('hips',V(0,1.215,.140));s.place['cape1']=('cape0',V(0,.84,.185));s.both('tail','hips',V(.12,1.21,.09))
    E1=s.ell(.182,.146)
    def skirt(t0,t1,y1,ybot,nu,nv,fl,folds,thick,paint,W,lining,out=0.,name='skirt',pw=.9,**k):
        U=np.linspace(0,1,nu);Vv=np.linspace(0,1,nv)[:,None];t=t0+(t1-t0)*U[None];y=y1+(ybot(U)[None]-y1)*Vv;k_=(y1-y)/.5;g=1+out+fl*np.maximum(k_,0)**pw;fo=folds*np.sin((t-t0)*9.5+.6*np.sin(k_*4))*ss(.05,.5,k_)+folds*.45*np.sin((t-t0)*21+2)*ss(.2,.9,k_);P=E1(np.repeat(t,nv,0),g+fo,y);return s.sheet(P,thick,paint,W,P-V(0,1.0,.006)*[0,0,1]-np.stack([0*y,y,0*y],-1)*1.,name=name,lining=lining,ldens=.45,**k)
    fw=s.hang('hips','flapA',1.222,1.11)
    s.sym(skirt,.34,2.36,1.222,lambda U:I2(U,[0,.16,.18,.55,.86,1],[.700,.672,.672,.620,.600,.640]),21,10,.50,.030,.0090,coat(seed=16,tw=.024,pipe=1),fw,lin,.005)
    def chev(q,o): x,y=q['x'],q['t'];y=q['Lv']-y;d=np.minimum(np.abs(y-.105+np.abs(x)*.78)-.0085,np.abs(y-.165+np.abs(x)*.78)-.0060);d=np.maximum(d,np.abs(x)-q['wid']*.5+.024);dd=np.abs(np.abs(x)+np.abs(y-.250)*.8-.026)-.0050;d=np.minimum(d,dd);o=mix(o,mul(COAT,.45),aaw(d-.0024,q));return mix(o,0xaaa2a8,aaw(d,q))
    tailw=s.hang('hips','cape0',1.235,1.12,('cape1',.90,.74))
    skirt(np.pi-.66,np.pi+.66,1.238,lambda U:.505-.055*(1-np.abs(U-.5)*2),17,13,.50,.020,.0095,coat(seed=17,tw=.026,over=chev,pipe=1),tailw,lin,.030,name='tail')
    sk=lambda y:1.075+.50*max(0,(1.222-y)/.5)**.9
    for i,(y1,y0,o0,o1) in enumerate(((.905,.735,sk(.905)-.010,sk(.735)+.020),(1.062,.888,sk(1.062)-.005,sk(.888)+.045),(1.226,1.045,1.150,sk(1.045)+.060))):
        def at(U,Q,lift,y1=y1,y0=y0,o0=o0,o1=o1): t=1.22+(U-.5)*2*.56;y=lerp(y1,y0,Q)-.012*(1-np.abs(U-.5)*2)*Q;g=lerp(o0,o1,Q);P=E1(t,g,y);n=norm(np.stack([np.sin(t)*.8,0*t+.12,-np.cos(t)],-1));return P+n*lift[...,None]
        W=fw;s.sym(s.plate,at,.23,.18,7,4,.0090,st(seed=20+i,bw=.010),W,np.zeros((8,11,3))+V(math.sin(1.22),0,-math.cos(1.22)),name='tasset',bw=.010,rise=.0038,lining=lin2,ldens=.12);rv=[]
        for uu in (.13,.87):
            for vv in ((.86,) if i<2 else (.14,.86)): p=at(np.array([[uu]]),np.array([[vv]]),np.array([[.0052]]))[0,0];t=1.22+(uu-.5)*1.12;rv.append((p,V(math.sin(t),0,-math.cos(t))))
        s.sym(s.rivets,rv,W,small)
    def tab(q): # crimson field, steel border, his diamond over a chevron
        x,y=q['x'],q['Lv']-q['t'];e=np.minimum(q['wid']*.5-np.abs(x),y);o=lerpc(q,CRIM2,CRIM,ss(.1,.75,q['v']));o=o*(1+.03*np.where((np.floor(x*230)+np.floor(y*230))%2>0,1,-1))[:,None];s1=np.sin(x*60+3*np.sin(y*6));o=o*(1-.16*(s1>.90))[:,None];d=np.minimum(np.abs(y-.105-np.abs(x)*.95)-.0065,np.maximum(np.abs(np.abs(x)+np.abs(y-.185)*.92-.054)-.0060,-(y-.180)));d=np.minimum(d,np.abs(x)+np.abs(y-.172)-.017);d=np.maximum(d,.013-e);o=mix(o,mul(CRIM2,.55),aaw(d-.0022,q));o=mix(o,0xb7aeb1,aaw(d,q));m=e<.0115;o=mix(o,0xb9b0b2,aaw(e-.0115,q));o=mix(o,0xe8e0dc,aaw(e-.0022,q));o=mix(o,0x2a1a22,aaw(np.abs(e-.0122)-.0009,q));return dict(rgb=o,mat=np.where(m|(d<0),3,1),spec=.5*m)
    U=np.linspace(-1,1,11);Vv=np.linspace(0,1,14)[:,None];y=1.222+((.605-.085*(1-np.abs(U)))[None]-1.222)*Vv;k_=(1.222-y);w_=.082+.014*Vv;P=np.stack([U[None]*w_,y,-.176-.050*k_**.8-.0060*np.sin(U*3.2+k_*5)*ss(.05,.4,k_)+.055*np.abs(U[None]*w_)**2*8],-1);s.sheet(P,.0105,tab,s.hang('hips','sash',1.215,1.12,('sash1',.95,.78)),np.zeros(P.shape)+V(0,0,-1),name='tabard',lining=lin,ldens=.4)
    # ---- 9. trousers, gathered under the knee
    lw=fig.legw('A');ys=np.array([1.205,1.15,1.09,1.03,.96,.89,.82,.76,.71,.665,.63,.60,.57,.545,.525,.508,.500]);R_=I2(ys[::-1],[.50,.508,.525,.56,.62,.70,.82,.96,1.1,1.205],[.060,.071,.092,.119,.128,.124,.112,.096,.084,.076])[::-1];a=np.linspace(np.pi/2+np.pi,np.pi/2+3*np.pi,23);C_=s.legc(ys);Y=ys[:,None];fo=.0085*np.sin(Y*46+1.4*np.sin(a*2+.5))*ss(.86,.70,Y)*ss(.500,.54,Y)+.0085*np.sin(a*4+Y*5+1.5*np.sin(Y*13))*ss(1.1,.9,Y)*ss(.50,.57,Y);r=R_[:,None]+fo;D=np.stack([np.sin(a),0*a,-np.cos(a)],-1);P=C_[:,None]+D[None]*r[...,None]*[1,1,1.04];P[:,-1]=P[:,0];D=np.repeat(D[None],len(ys),0)
    s.sym(s.surf,P,fab(0x2b2831,folds=1.,stitch=False,dirs=(.25,1.),seed=21),lw,D,wrap=True,name='trousers',dens=.8)
    kw=s.w1(kneeA=1);lrow=lambda ys,a,off:s.around(Lg,s.legc(ys),a,off,0.,.3)
    # ---- 10. calves, greaves, shoes
    a=np.linspace(np.pi/2,np.pi/2+2*np.pi,17);P,D=lrow(np.array([.53,.47,.41,.34,.27,.20,.14,.095,.070]),a,.0075);P[:,-1]=P[:,0];s.sym(s.surf,P,wraps,lw,D,wrap=True,name='calf',dens=.8)
    for y1,y0,o,pt in ((.520,.494,.0185,cr),(.452,.424,.0175,cr),(.262,.238,.0165,cr)): P,D=lrow(np.array([y1,(y1+y0)/2,y0]),np.linspace(np.pi/2,np.pi/2+2*np.pi,14),o);P[:,-1]=P[:,0];s.sym(s.sheet,P,.0065,pt,kw,D,name='legstrap',wrap=True,inner=False,dens=.8)
    def lplate(w,ytop,ybot,off,nu,nv,thick,paint,W,ridge=0.,**k):
        k.setdefault('inner',False)
        def at(U,Q,lift): d=(U-.5)*2;t=d*w;y=ybot(d)*(1-Q)+ytop(d)*Q;C_=s.legc(y.ravel()).reshape(y.shape+(3,));D=np.stack([np.sin(t),0*t,-np.cos(t)],-1);return cast(Lg,C_,D,.3,off+lift+ridge*np.exp(-(d*w/.16)**2),.002)
        return s.sym(s.plate,at,2*w*.065,float(ytop(np.zeros(1))[0]-ybot(np.zeros(1))[0]),nu,nv,thick,paint,W,np.zeros((nv+4,nu+4,3))+V(0,0,-1),**k)
    def groove(q,o): return mix(o,mul(STEEL,.55),aaw(np.abs(np.abs(q['x'])-.020)-.0012,q)*(q['v']<.70)*(q['v']>.05))
    lplate(1.02,g([0,.55,1],[.595,.498,.478]),g([0,1],[.188,.205]),.0205,8,9,.0085,st(seed=22,art=groove),kw,ridge=.0085,name='greave')
    c0=s.legc(np.array([.528]))[0];p=cast(Lg,c0[None],V(0,0,-1)[None],.3,.036)[0];s.sym(s.gem,p,V(0,.12,-1),V(0,1,0),.031,.050,.0085,dia,dia,kw,frame=.30)
    lplate(1.10,g([0,1],[.200,.180]),g([0,1],[.098,.122]),.0200,7,3,.0075,st(seed=23,wear=.5),s.w1(kneeA=.55,footA=.45),name='ankleplate')
    F=s.foot_frame();fwt=s.footw()
    zz=np.array([.082,.066,.040,.010,-.020,-.050,-.080,-.108,-.130]);a=np.linspace(-np.pi,np.pi,17);C_=np.array([F(0,.046,z) for z in zz]);D=np.stack([np.sin(a),np.cos(a),0*a],-1);D=np.repeat(D[None],len(zz),0);P=cast(Lg,C_[:,None],D,.16,np.array([.004,.009,.010,.010,.010,.010,.010,.010,.010])[:,None],.004);P[...,1]=np.clip(P[...,1],.024,.150);P[:,-1]=P[:,0]
    s.sym(s.surf,P,fab(0x26232b,folds=.4,stitch=False,seed=24),fwt,D,wrap=True,name='shoe',mat='leather',dens=.8)
    P2=P[-1];P2=np.stack([P[-1]+V(0,0,-.002),P[-1]+D[-1]*.004+V(.0,0,-.006),P[-1]+V(0,0,-.012),P[-1]-D[-1]*.007+V(0,0,-.006)]);P2[...,1]=np.maximum(P2[...,1],.022);s.sym(s.surf,P2,cr,fwt,np.repeat(D[-1:],4,0)+V(0,0,-.4),wrap=True,name='shoelip',dens=.7)
    def at(U,Q,lift): d=(U-.5)*2;t=d*1.05;z=lerp(-.040,-.112,Q);C_=np.stack([J['ankleA'][0]-z*.10,0*z+.046,z],-1);D=np.stack([np.sin(t),np.cos(t),0*t],-1);return cast(Lg,C_,D,.16,.0190+lift+.004*np.exp(-(d/.2)**2),.004)
    s.sym(s.plate,at,.11,.072,6,3,.0075,st(seed=25,wear=.5),fwt,np.zeros((7,10,3))+V(0,1,-.3),name='footplate',inner=False)
