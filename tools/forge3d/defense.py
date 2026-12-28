"""The defense team: Jabari, Darius, Kalina, Baptiste, Taneisha."""
from suit import *
from attack import gold,GOLD,wrapglove
IRON=0x8d8f9a
def iron(bw=.007,seed=0,**k): return steel(IRON,0xd0d2da,bw,seed=seed,wear=.8,**k)
def groove(n=2,col=0x4c4e5a,rv=True): # forged plate: horizontal channels and rivets
    def f(q,o):
        o=mix(o,col,aaw(np.abs((q['t']/q['Lv']*n+.5)%1-.5)*q['Lv']/n-.0016,q)*(q['e']>.010));o=mix(o,0xe4e6ee,aaw(np.abs((q['t']/q['Lv']*n+.5)%1-.5-.0)*q['Lv']/n-.0042,q)*(q['e']>.010)*(((q['t']/q['Lv']*n+.5)%1)<.5)*.55)
        if rv: r=np.hypot(np.abs(q['x'])-q['Lu']*.5+.017,np.abs(q['t']-q['Lv']*.5)-q['Lv']*.5+.017);o=mix(o,col,aaw(r-.0062,q));o=mix(o,0xe4e6ee,aaw(r-.0040,q))
        return o
    return f
def jabari():
    """JABARI, shell of the reef: slabs of blue stone grown over with coral, a nautilus the size of a door on one arm"""
    SK=0x5e3320;NV=0x2c3468;CR=0xcdb48c;SA=0xd8c8a0;RE=0xb8322a;BL=0x3a9a9e
    s=Suit(SK,hair=0x17110f,iris=0x5a3214,browc=0x120d0c,vis=dict(eh=(.0072,.0054),ew=.0200,tilt=.0030,inner=-.0046,brow=(.0085,.0070,.0420,.0250,.0690,.0215),browh=.0128,jaw=.0860,chin=.0310,nose=(.0132,.0150),bridge=.0104,mouth=(-.0710,.0260),frown=.0046,lips=(.0026,.0034)),face=dict(beard=(fullbeard(.002,.004),),wrinkle=1.),bulk=1.36,sw=.284,arm=1.36,leg=1.12,head=1.11)
    J=s.J;s.scalp(rows=12,off=.006,paint=s.hairp(rows=12,hi=1.6));s.locs(38,.27,.0175,s.locp(0x221916),(0,-.02,.95),.62,.05,.05,.35,3,.30,.05,None,False,.16,0xc88a3a,7,8,m=5);s.beard(0x1a1311,46,.036,.0155);s.earrings('hoop',GOLD,.021,.0046)
    st=slabs(seed=2);stone=lambda sd=1,bw=.010,sz=.085:steel(BL,SA,bw,mat=2,wear=0,dark=.45,art=slabs(sz=sz,seed=sd))
    def tat(q,o,part):
        if part!='arm': return o
        P=q['P'];t=(P-J['shoulderA'])@s.hu;r=P-J['shoulderA']-s.hu*t[:,None];a=np.arctan2(r@s.hb,r@s.hf);d=np.full(len(t),9.)
        for i in range(3): d=np.minimum(d,np.abs(t-.150-.034*i+.012*np.sin(a*3+i*.6))-.0042*np.clip(1.3-np.abs(a-1.45)/1.15,0,1.2))
        return mix(o,0x2a1a18,aaw(d,q)*(np.abs(a-1.45)<1.5)*.9)
    s.ink_=tat;s.bust();s.arms();s.handwrap(0xe4dacb,.585,.690,.6);s.ring(fab(NV,folds=.7,stitch=False,dirs=(1.,.1),trim=mul(NV,1.5),tw=.004),.670,.770,.0120,.007,n=4,name='wristcloth');s.mitts(fab(NV,trim=mul(NV,1.5),tw=.004,folds=.4,mat=2))
    # ---- legs
    s.pants(CR,.400,1.55,seed=4);s.legring(fab(mul(CR,.92),folds=.7),.385,.425,.0220,.010,nu=20);s.legwrap(0xe4dacb,.27,.41,nu=18);s.legwrap(fab(NV,folds=.9,stitch=False,dirs=(1.,.1)),.13,.29,.0105,nu=18);s.sandal(sole=0x1f2238,strap=NV)
    # ---- slabs of stone over the chest
    s.top(fab(0x2f2a30,folds=.7,trim=0x5a4a44,tw=.007),1.40,lambda a:1.735-.045*np.exp(-(a/.3)**2),None,.010,nu=34,nv=8,inner=False,name='under')
    s.obi(fab(0xcdb68a,folds=0,stitch=False,over=lambda q,o:mix(mix(o,mul(0xcdb68a,.45),(tri(q['t']/.021)<.20)*1.),mul(0xcdb68a,1.22),tri(q['s']/.026+q['t']/.042)>.78)),1.382,.040,.016,thick=.010,sdf=s.B)
    for i,(c,w,y1,y0,sd) in enumerate(((.36,.33,1.700,1.560,1),(-.36,.33,1.705,1.565,2),(.34,.31,1.548,1.425,3),(-.34,.31,1.552,1.425,4),(1.04,.30,1.655,1.445,5),(-1.04,.30,1.655,1.445,6))): s.tplate(c,w,lambda d,y1=y1:y1-.012*np.abs(d),lambda d,y0=y0:y0+.010*np.abs(d),.030+.004*(i%2),5,4,.018,stone(sd),bw=.011,rise=.005,ridge=0.)
    for i,(c,w,y1,y0) in enumerate(((2.72,.36,1.745,1.590),(-2.72,.36,1.745,1.590),(2.74,.34,1.576,1.425),(-2.74,.34,1.576,1.425),(1.92,.36,1.690,1.440),(-1.92,.36,1.690,1.440))): s.tplate(c,w,y1,y0,.030+.004*(i%2),5,4,.018,stone(i+8),bw=.011,rise=.005)
    s.yoke(.128,.022,fab(0x4a3428,trim=0x7a5a40,tw=.005,folds=0,mat=2),.018,.011,-.62,.66,.105,.115)
    p,D=s.at(-.30,1.672,.052);s.plaque(p,D,.044,.030,steel(0xe0d0b0,0xfff2d8,.006,wear=0,mat=2,art=lambda q,o:_spiralart(q,o,0x7a5a44)),s.w1(chest=1),thick=.009,bw=.006)
    s.pauldron(stone(21,.012,.10),2,'B',1.06,1.18,grow=.012,thick=.016,nu=8,mat='leather');s.pauldron(stone(22,.012,.10),3,'A',1.18,1.42,grow=.020,thick=.017,nu=9,mat='leather')
    S=J['shoulderA'];WA=s.w1(clavA=.42,shM_A=.58);s.coral(S+V(-.045,.110,.015),(.10,1,.15),.200,0xe2523a,WA,3,.0135);s.coral(S+V(.030,.112,-.030),(.55,.9,-.25),.130,0xe2523a,WA,8,.0115,depth=2);s.coral(V(-S[0]+.035,S[1]+.105,S[2]+.02),(-.35,1,.2),.110,0xe2523a,s.w1(clavB=.42,shM_B=.58),5,.0115,depth=2)
    # ---- the nautilus on the left forearm
    m=V(-1,1,1);u=s.hu*m;n=norm(s.hb*m+u*.05);c=J['shoulderB']+u*.60+n*.120;R=np.stack([u,norm(np.cross(n,u)),n],1);WS=s.w1(elbowB=.55,twB=.45);nr,na=19,48;rr=np.linspace(0,1,nr);th=np.linspace(0,2*np.pi,na+1);TH,RR=np.meshgrid(th,rr);turn=lambda r,t:(np.log(np.maximum(r,.03)/.60)*1.18+t/(2*np.pi));T_=turn(RR,TH);sp=T_%1
    rim=1+.045*np.sin(TH*5+.6)+.030*np.sin(TH*9+2);r_=.262*RR*np.where(RR>.7,1+(rim-1)*(RR-.7)/.3,1.);z=.090*np.sqrt(np.clip(1-(RR*.98)**2,0,1))+np.where(RR<.60,.030*np.sin(np.pi*sp)**.7+.030*(1-RR/.60),.0)+np.where(RR>.62,.010+.006*np.sin(TH*11+RR*30),0);P=c+(np.stack([np.cos(TH)*r_*1.02,np.sin(TH)*r_*.96,z],-1)@R.T);P[:,-1]=P[:,0]
    sl=slabs(sz=.080,seed=31)
    def sh(q):
        X=(q['P']-c)@R;x,y=X[:,0]/1.02,X[:,1]/.96;r=np.hypot(x,y)/.262;t=np.arctan2(y,x);T1=turn(r,t%(2*np.pi));f=T1%1;o=lerpc(q,0xe9b98e,0xfbe6cc,ss(.15,.6,f));o=mix(o,0xb06a48,(tri(t*5.5+np.floor(T1)*.3)<.20)*(f>.16)*(r>.07)*.75);o=mix(o,0x8a4a38,ss(.92,1.,f)*.9);o=mix(o,0x4a2620,aaw((np.minimum(f,1-f)-.045)*.05,q));out=aaw((.60-r)*.262,q);so=sl(dict(q,x=x+.4,s=x+.4,t=y+.4),o);pt=(np.sin(t+.9)<-.25);h=(np.sin(x*95+2*np.sin(y*60))*np.sin(y*88+1.7*np.sin(x*50)));sd=mix(fill(len(r),0xdcc79e),0x7a5c40,h>.42);sd=mix(sd,0xb79a70,(h>.25)&(h<=.42));so=np.where(pt[:,None],sd,so);o=o*(1-out[:,None])+so*out[:,None];o=mix(o,0x35201c,aaw(np.abs((r-.60)*.262)-.0036,q));return dict(rgb=o,spec=.35)
    s.surf(P[::-1],sh,WS,c-n*.2,'leather',wrap=True,name='shield',low=3,dens=1.05);bk=np.stack([P[-1],c+(P[-1]-c)*.90-n*.018,c+(P[-1]-c)*.40-n*.006,c+(P[-1]-c)*.02-n*.004]);s.surf(bk,fab(0x6a5038,folds=0,stitch=False),WS,c+n*.3,'leather',wrap=True,name='shieldback',low=3,dens=.3)
    for k,(a,b,sd) in enumerate(((1.05,.150,21),(4.2,.140,22),(.35,.095,23))): p=c+R@V(math.cos(a)*.205,math.sin(a)*.195,.060);s.coral(p,R@V(math.cos(a)*.75,math.sin(a)*.75,.55),b,0xe2523a,WS,sd,.0125,depth=2)
    for t in (-.09,.10): s.tube([c+R@V(t,y,z_) for y,z_ in ((-.085,-.006),(-.072,-.070),(0,-.125),(.072,-.070),(.085,-.006))],.0130,fab(0x4a3428,folds=0,stitch=False),WS,5,'leather',flat=.5,up=u,name='grip',low=1)
    # ---- waist and skirt of stones
    s.obi(fab(NV,folds=1.2,stitch=False,dirs=(1.,.1),trim=mul(NV,1.5),tw=.005),1.302,.040,.030,thick=.013);s.obi(fab(RE,folds=.6,stitch=False,trim=0xf0dcb0,tw=.004),1.338,.010,.038,thick=.008);s.obi(fab(RE,folds=.6,stitch=False,trim=0xf0dcb0,tw=.004),1.262,.010,.044,thick=.008)
    pat=zigm(RE,0xf0d8a0,.045);s.skirt(fab(0xd2bf98,folds=1.,seed=5,trim=RE,tw=.006,over=border(lambda q:_tri3(q),.060,RE)),1.258,.800,.42,5.86,.44,.018,.020,9,nu=34,nv=8,lining=fab(0x8a7450))
    for i,a in enumerate((.72,1.28,1.84,2.40,-.72,-1.28,-1.84,-2.40,3.02)): s.tasset(a,.265,1.250,.185,.050+.004*(i%2),.36,stone(40+i,.009,.075),nu=4,nv=4,thick=.015,mat='leather',rise=.004)
    for i,a in enumerate((1.0,1.56,2.12,-1.0,-1.56,-2.12)): s.tasset(a,.255,1.085,.150,.110,.38,stone(60+i,.009,.075),nu=4,nv=3,thick=.014,mat='leather',rise=.004,W=s.flapw(1.22,.16))
    s.panel(fab(NV,folds=.8,trim=0x8fa0d8,tw=.006,over=lambda q,o:mix(o,0x5a6cb8,aaw(np.abs(q['x']+.02*np.sin(q['t']*14))-.0030,q))),0.,.062,1.250,.660,.040,.10,.05,lining=fab(mul(NV,.6)))
    q,D=s.at(0,1.300,.052);s.dome(q,(0,0,-1),.048,.020,lambda q_:_disc(q_,q),s.hipw(1.3),nu=16) if 0 else s.plaque(q,(0,0,-1),.046,.046,steel(0xeadcc4,0xfff4e0,.006,wear=0,mat=2,art=lambda q_,o:_spiralart(q_,o,0x8a5a44)),s.hipw(1.3),thick=.012,bw=.007)
    s.place['cordA']=('hips',q+V(0,-.03,-.01))
    for dx,l in ((-.026,.110),(.028,.150)): s.cordtail(q+V(dx,-.030,-.008),(0,0,-1),l,.0110,0xe0cda2,'cordA',dx*.4,SA,.130,0xeee2c8)
    return s
def _tri3(q): # reef triangles: cream and turquoise on red
    x,y=q['s']/.050,q['t']/.058;t=tri(x);o=fill(len(x),0xb8322a);o=mix(o,0xf0dcb0,(t>np.abs(y-.5)*1.7+.10));return mix(o,0x2f7f88,(t>np.abs(y-.5)*1.7+.46))
def _spiralart(q,o,line): x,y=q['x'],q['t']-q['Lv']*.5;r=np.hypot(x,y);k=min(q['Lu'],q['Lv'])*.40;t=np.arctan2(y,x)/(2*np.pi);return mix(o,line,aaw(np.where(r<k,np.abs(((r/k*2.1-t)%1)-.5)*k/2.1-.0024,9.),q))
def darius():
    """DARIUS, hammer of the hills: iron lames over a black coat, a torn green cloak roped at the collar"""
    SK=0x6e3f26;G=0x24663a;DG=0x173f28;CH=0x35302f;RP=0xd8c08a;ST=0x4a4650
    s=Suit(SK,hair=0x1d1513,iris=0x7a4216,browc=0x130e0d,vis=dict(eh=(.0078,.0058),ew=.0210,tilt=.0062,inner=-.0052,brow=(.0095,.0055,.0420,.0275,.0700,.0250),browh=.0112,jaw=.0790,chin=.0240,nose=(.0108,.0130),frown=.0024,mouth=(-.0700,.0230)),face=dict(beard=(goatee(),),wrinkle=.8),arm=1.08,sw=.236,bulk=1.08)
    KN=s.hd(0,.146,.055);s.hairset(KN+V(0,.02,.05),KN+V(0,-.1,.2),KN);s.crown((0,.140,.055),20,s.hairp(rows=20,hi=1.7),.010,.006);lp=s.locp(0x2a1e1b)
    top=lambda P:(lambda a:(1-a)[:,None]*s.w1(head=1)+a[:,None]*s.w1(hair2=1))(ss(.02,.10,np.linalg.norm(P-KN,axis=1)))
    s.tail(KN,(.10,.85,.45),30,.275,.0165,lp,1.25,(.10,-.10,.30),.62,.0,.05,5,W=top,seg=7,flat=.95,vary=.35,pts=6,prof=([0,.1,.85,1],[.8,1.05,.95,.45]),key='tl',m=6)
    n_=norm(V(0,.9,.35));e1=norm(np.cross(n_,V(1,0,0)));e2=np.cross(n_,e1);a=np.linspace(0,2*np.pi,15)
    for o in (-.006,.012): s.rope([KN+n_*o+(e1*math.cos(x)+e2*math.sin(x))*.037 for x in a],.0095,RP,s.w1(hair2=.3,head=.7),raw=True,name='tie')
    s.earrings('ring',GOLD)
    # ---- skin, vambraces, legs
    s.arms(t0=.10);s.throat(1.70);s.ring(rope_paint(RP),.225,.250,.0080,.007,name='armcord');s.handwrap(0xe0d6c6,.665,.765,.6)
    s.ring(fab(ST,folds=.4,trim=0x6a6472,tw=.004,mat=2),.455,.700,.0085,.006,n=5,name='armguard');s.aplate(np.pi/2,1.25,lambda d:.450+.020*d,lambda d:.690-.020*d,lambda t:.018+.05*np.clip(.56-t,0,.2),8,6,.012,iron(.008,3,art=groove(3)),s.w1(elbowA=.6,twA=.4),bw=.009,rise=.004,name='vambrace');s.mitts(wrapglove(0x2a2628));[s.ring(fab(0x3a2c26,folds=0,mat=2),t,t+.022,.026,.005,name='strap') for t in (.490,.640)]
    s.pants(CH,.415,1.20,seed=2);s.legring(fab(mul(CH,1.25),folds=.5),.400,.432,.0190,.009);s.legwrap(None,.13,.42);s.sandal();s.legring(fab(ST,folds=0,mat=2),.300,.330,.0145,.006)
    s.lplate(1.05,g([0,.5,1],[.655,.640,.585]),g([0,.6,1],[.455,.470,.520]),.036,8,7,.013,iron(.009,5,art=groove(2)),ridge=.012,name='kneeplate',bw=.010,rise=.0045,sdf=s.Pn);s.lplate(.95,g([0,1],[.300,.290]),g([0,1],[.175,.195]),.018,6,4,.010,iron(.007,6,art=groove(2,rv=False)),name='shin',bw=.008) ;s.legring(fab(0x3a2c26,folds=0,mat=2),.505,.530,.024,.006,sdf=s.Pn,nu=20)
    # ---- coat and breastplate
    s.top(fab(0x2c282b,folds=.9,trim=0x4e4852,tw=.007,seed=2),1.21,1.745,None,.0095,nu=34,nv=12,inner=False,name='coat',sdf=s.Us);s.sleeve(fab(0x2c282b,folds=.8,trim=0x4e4852,tw=.006,ends=True),-.03,.110,.012,fold=.5,nu=18)
    for i,(y1,y0) in enumerate(((1.690,1.590),(1.605,1.505),(1.520,1.420),(1.435,1.345))):
        for sg in (1,-1): s.tplate(sg*.36,.355-.012*i,lambda d,y1=y1:y1-.012*d*0-.010*np.abs(d),lambda d,y0=y0:y0+.008*np.abs(d),.034-.005*i,5,3,.012,iron(.007,10+i*2+(sg>0),art=groove(1)),bw=.008,rise=.004)
        s.tplate(sg*1.05 if 0 else 1.03,.31,y1-.012,y0,.030-.005*i,4,3,.011,iron(.007,30+i,art=groove(1)),mirror=True,bw=.008,rise=.004) if i>0 else None
    # ---- waist
    s.belt(fab(0x4a3628,trim=0x7a5a40,tw=.004,folds=0,mat=2),1.292,.030,.030,.010);s.ropebelt(RP,1.262,.0165,.036,2,wob=.004,dy=.034,W=s.hipw(1.26));q=V(.055,1.262,-(s.rz+.046));s.knot(q,(0,0,-1),.0150,RP,s.hipw(1.26),1.35);s.place['cordA']=('hips',q+V(0,-.03,-.01));s.cordtail(q+V(.018,-.030,-.012),(0,0,-1),.170,.0130,RP,'cordA',.010,mul(RP,.7),.130);s.cordtail(q+V(-.022,-.028,-.010),(0,0,-1),.265,.0130,RP,'cordA',-.012,mul(RP,.7),.130)
    s.skirt(fab(0x2f2a2c,folds=1.1,trim=0x554c50,tw=.007,seed=6),1.240,lambda a:.790+.05*np.sin(a*4),.45,5.80,.42,.014,.022,9,nu=30,nv=9,ragged=.022,lining=fab(0x1f1b1e));zz=zigm(G,0xf0c22c,.070)
    s.panel(fab(both_zig(zz,0x1d1b1c),trim=0xf0c22c,tw=.007,folds=.8),.52,.105,1.236,.720,.040,.10,lining=fab(0x6a5418),fringe=(0xe8b82a,.050));s.tailbone(1.225)
    for i,(a_,y1) in enumerate(((-.92,1.235),(-.92,1.140),(-.92,1.045))): s.tasset(a_,.40+.03*i,y1,.110,.052+.030*i,.30,iron(.008,40+i,art=groove(1)),nu=6,nv=3,thick=.012);
    s.pouch(1.45,1.130,.040,.062,.028,0x6a4e38,out=.050,W=s.w1(hips=.4,legA=.6))
    # ---- the torn cloak
    def tear(q,o): o=mix(o,DG,(tri(q['s']*6.3+.35*np.sin(q['t']*9+q['s']*14)+.3)<.14+.10*np.sin(q['t']*11+q['s']*23))*.7);d=q['Lv']-q['t'];o=mix(o,0x5a9a3a,ss(.16,.02,d+.05*np.sin(q['s']*40))*.75);o=mix(o,mul(G,1.25),(tri(q['s']*7+.3*np.sin(q['t']*6))<.10)*.5);return crest(o,q,'butterfly',0xf0c22c,(0,1.360),.135)
    ck=fab(G,trim=None,folds=1.3,seed=8,over=tear,stitch=False);s.cape(ck,lambda t:.545+.10*np.cos(t*5+.5)-.05*np.cos(t-np.pi),lambda y:2.62-1.05*ss(1.64,1.32,y),1.768,.44,.030,8,ragged=.060,off=.047,lining=fab(DG,folds=.8),seed=3,nu=48,nv=13,mid=1.55)
    s.scarf(fab(ck and G,folds=1.3,stitch=False,seed=9,over=lambda q,o:mix(o,DG,(noise(q['P'],11,4)>.62)*.7)),.122,.046,1.776,2,.036)
    p,D=s.at(-.24,1.700,.080);R_=[s.at(a_,h_,.078)[0] for a_,h_ in ((.95,1.738),(.62,1.712),(.25,1.690),(-.10,1.690),(-.45,1.708),(-.90,1.738))];s.rope(R_,.0095,RP,s.w1(chest=1),20,name='cloakrope');s.plaque(p+V(0,.004,-.008),D,.034,.034,steel(0xe6dcc8,0xfff6e8,.005,wear=0,art=lambda q_,o:carve(q_,o,'butterfly',0x5a4a3a)),s.w1(chest=1),thick=.010,bw=.005)
    s.place['cordB']=('chest',p+V(.01,-.02,-.01));s.cordtail(p+V(.012,-.028,-.004),(0,0,-1),.080,.0080,RP,'cordB',.004,mul(RP,.7),.075)
    return s
def both_zig(z,b): return lambda q:mix(z(q),b,aaw(np.abs(q['t']-q['Lv']*.72)-.010,q)+aaw(np.abs(q['t']-q['Lv']*.80)-.003,q))
def kalina():
    """KALINA, emerald of the river: lacquered green plates edged in gold, forearms grown into crystal, a curtain of black hair"""
    SK=0x9a5a34;G=0x1f6b42;Y=0xd8a83c;DK=0x26212a
    s=Suit(SK,hair=0x1b171f,iris=0x5a3418,browc=0x15111a,vis=dict(eh=(.0098,.0062),ew=.0234,tilt=.0064,inner=-.0042,brow=(.0135,.0150,.0430,.0315,.0690,.0265),browh=.0062,jaw=.0672,chin=.0155,lash=.0056,wing=.0090,lips=(.0034,.0042),nose=(.0088,.0108)),face=dict(lip=0x8a3c34),fem=True,head=1.13,leg=1.03)
    c=s.hc;J=s.J;hp_=s.hairp(hi=2.6,spec=.50);s.hairset(s.hd(0,-.02,.085),s.hd(0,-.45,.14));s.scalp(rows=16,off=.010,paint=s.hairp(rows=16,hi=2.2))
    s.fall(13,1.15,.55,1.10,.0450,hp_,.18,.040,.028,.010,1,flat=.34,vary=.08,seg=10);s.fall(13,1.40,.90,1.00,.0440,hp_,.20,.045,.026,.010,2,out=1.05,flat=.34,vary=.12,seg=10);s.fall(13,1.62,1.20,.62,.0430,hp_,.20,.040,.004,.006,3,out=1.10,flat=.36,seg=8);s.fall(12,1.85,1.36,.235,.0400,hp_,.10,.006,.0,.003,4,out=1.13,flat=.45,seg=7)
    fw=s.frontw()
    for i,(x,x1,y1,z1,r,ln) in enumerate(((.012,.070,-.060,-.086,.0200,.0),(.026,.092,-.125,-.052,.0200,.0),(.040,.104,-.235,-.040,.0190,.0),(-.004,-.050,-.020,-.108,.0170,.0),(-.018,-.084,-.095,-.066,.0200,.0),(-.032,-.102,-.215,-.040,.0190,.0),(.004,.036,.018,-.122,.0130,.0))): s.clump([s.hd(x*.5,.122,-.020),s.hd(x,.112,-.066),s.hd((x+x1)/2+.010*np.sign(x),(.100+y1)/2+.030,z1-.004),s.hd(x1,y1+.030,z1),s.hd(x1*.96,y1-.02,z1+.010)],r,hp_,fw,9,6,.36,up=(1,0,-.1*np.sign(x)),key='bang',i=i,m=3)
    s.earrings('hoop',GOLD,.030,.0050);p=cast(s.vis.H,V(0,.078,.012)[None],V(0,0,-1)[None],.24,.024,.002)[0]*s.hh+c;s.band(gold(.0030),.076,.0052,.024,.10,mat='metal',thick=.004,name='circlet',dens=1.);s.gem(p+V(0,-.004,-.002),(0,.15,-1),(0,1,0),.011,.017,.009,gold(.002),crystalp(),s.w1(head=1),core_mat='leather')
    # ---- crystal arms
    AR=crystalp()
    def grow(q,o,part):
        if part!='arm': return o
        t=(q['P']-J['shoulderA'])@s.hu;e,i,_=cr(dict(q,x=q['s']));k=ss(.40,.52,t+.03*np.sin(q['u']*31));z=hsh(i,3);k_=(z<k*1.02)&(k>.02);x=lerpc(q,0x0f6a50,0x36d897,ss(.1,.9,hsh(i,7)));x=mix(x,0xc8ffe6,aaw(e-.0014,q));return mix(o,x,k_*1.)
    cr=cellmap(.026);s.ink_=grow;s.bust(sdf=None);s.arms();s.mitts(skin=lambda q:dict(rgb=facet(q),spec=.95))
    rs=np.random.RandomState(4)
    def shards():
        W=s.w1(elbowA=.45,twA=.55);S=J['shoulderA'];u=s.hu
        for i in range(17): t=lerp(.47,.755,(i%6)/5.)+.012*(i%3);a=[-.35,.75,1.85,2.75][i%4]+.35*(i//6)+rs.uniform(-.2,.2);d=s.hf*math.cos(a)+s.hb*math.sin(a);k=.55+.45*math.sin(math.pi*np.clip((t-.42)/.36,0,1));s.shard(S+u*t+d*.034,d*.50-u*.55+rs.normal(0,.08,3) if t<.60 else d*.42+u*.62+rs.normal(0,.08,3),(.105+.035*(i%3))*k*1.05,.0235*k+.004,AR,W,i,4)
        K=J['knuckA'];[s.shard(K-u*.03+s.hf*(1.5-i)*.021+s.hb*.014,s.hb*.75-u*.45,.050+.012*(i%2),.0110,AR,s.w1(handA=1),i+20,3,key='kshard') for i in range(4)]
    s.on('AB',shards);s.ring(gold(.004),.405,.430,.0105,.008,mat='metal',name='elbowband');s.ring(gold(.003),.200,.222,.0060,.007,mat='metal',name='armlet');s.ring(gold(.0025),.180,.189,.0055,.005,mat='metal',name='armlet2')
    # ---- legs
    s.calves(y1=1.02,nv=20);s.tight(DK,.900,.007,trim=0x4a4250,tw=.008);s.legwrap(None,.13,.36);s.sandal();s.legring(fab(0x4a3022,trim=0x7a563c,tw=.003,folds=0,mat=2),.185,.215,.0135,.007);lac=lambda sd,**k:steel(G,0xffe0a0,.008,seed=sd,wear=.25,mat=2,rim_=0) if 0 else steel(G,Y,.0075,seed=sd,wear=.3,mat=2,dark=.55,**k)
    s.lplate(1.05,g([0,.5,1],[.600,.585,.545]),g([0,.6,1],[.385,.410,.450]),.016,8,6,.011,lac(2,art=chev),ridge=.010,name='greave',q='B',bw=.009);[s.legring(fab(0x4a3022,folds=0,mat=2),y,y+.022,.0100) for y in (.420,.545)];p,_d=s.legr(np.array([.50]),np.array([1.35]),.010);c_=p[0,0]
    s.pouch(0,0,.030,.044,.022,0x6a4a34,W=s.w1(kneeA=1),c=c_,yaw=1.35);[s.legring(fab(0x4a3022,trim=0x7a563c,tw=.003,folds=0,mat=2),y,y+.022,.0100,q='A') for y in (.800,.870)];p,_d=s.legr(np.array([.835]),np.array([1.40]),.014);s.pouch(0,0,.036,.056,.026,0x6a4a34,W=s.w1(legA=1),c=p[0,0],yaw=1.40)
    # ---- cuirass
    s.top(fab(DK,folds=.8,trim=0x4a4250,tw=.006),1.23,1.52,None,.008,nu=32,nv=7,inner=False,name='waistcloth');s.top(fab(DK,folds=.4),1.45,1.745,None,.009,nu=32,nv=7,inner=False,name='undervest')
    s.top(lac(5,art=lambda q,o:chest_(q,o,G,Y)),lambda a:1.488-.020*np.exp(-((np.abs(a)-.38)/.24)**2)+.02*ss(1.,2.2,np.abs(a)),lambda a:1.690-.050*np.exp(-(a/.24)**2)-.020*ss(.9,2.2,np.abs(a)),None,.0150,nu=40,nv=8,mat='leather',fold=0,name='breastplate',inner=False,thick=.012)
    for i,(y1,y0) in enumerate(((1.505,1.435),(1.450,1.380),(1.395,1.325))): s.top(lac(6+i,art=None),lambda a,y0=y0:y0-.018*np.exp(-(a/.5)**2),lambda a,y1=y1:y1-.012*np.exp(-(a/.5)**2),None,.0185-.0035*i,nu=34,nv=3,mat='leather',fold=0,name='lame',inner=False,thick=.009)
    s.yoke(.098,.017,fab(0x4a3022,trim=Y,tw=.004,folds=0,mat=2),.014,.009,-.70,.74,.078,.085)
    s.collar(lac(9),h=.050,r=.080,open_=.32,flare=.012,thick=.009,name='gorget') ;p,D=s.at(0,1.640,.030);s.gem(p,D,(0,1,0),.020,.026,.013,gold(.003),crystalp(),s.w1(chest=1),core_mat='leather')
    s.pauldron(lac(11,art=chev),3,'AB',.98,1.28,grow=.012,thick=.010,bw=.0095,mat='leather')
    # ---- waist
    s.belt(fab(0x4a3022,trim=0x8a6440,tw=.005,folds=0,mat=2),1.262,.026,.034,.011);s.buckle(gold(.006),.046,.034,1.262,0,.004);p=s.rim(0,1.262,.060);s.gem(p,(0,0,-1),(0,1,0),.014,.018,.009,gold(.002),crystalp(),s.hipw(1.2),core_mat='leather')
    for i in range(3): s.tasset(1.02,.44+.03*i,1.245-.088*i,.105,.036+.026*i,.28,lac(20+i),nu=7,nv=3,mirror=True,mat='leather',cut=.10);s.tasset(2.02,.42+.03*i,1.245-.088*i,.105,.036+.026*i,.28,lac(24+i),nu=6,nv=3,mirror=True,mat='leather',cut=.10)
    s.tailbone(1.225);zz=zigm(0x8a2a1c,Y,.045);s.skirt(fab(0x1b5a38,folds=1.,trim=Y,tw=.006,seed=6,over=border(zz,.040,Y)),1.236,lambda a:.800-.05*np.cos((a-3.14)*2),2.0,4.28,.46,.020,.020,8,nu=18,nv=9,lining=fab(0x123a26),W=s.robew(1.24))
    f=flag('guyana');s.panel(fab(uvp3(flipu(f)),trim=Y,tw=.008,folds=.8,seed=4,over=border(zz,.055,Y)),-.12,.118,1.236,.600,.046,.10,.14,lining=fab(0x123a26),nu=12,nv=14);s.panel(fab(zigm(G,Y,.07),trim=Y,tw=.008,folds=.8),2.90,.090,1.236,.560,.046,.12,.12,lining=fab(0x123a26))
    s.beads([V(-.058,1.812,-.046),V(-.034,1.790,-.072),V(0,1.782,-.082),V(.034,1.790,-.072),V(.058,1.812,-.046)],.0062,[Y,0x2fc890],s.w1(neck=.8,chest=.2),n=15,skin=False)
    return s

def facet(q): e,i,d=cellmap(.021,5)(dict(q,x=q['s']));o=lerpc(q,0x0f6a50,0x2ed08e,ss(.1,.9,hsh(i,7)));o=mix(o,0x9af4cc,hsh(i,9)>.80);return mix(o,0xd4ffee,aaw(e-.0011,q))
def chev(q,o): d=np.abs(((q['t']+np.abs(q['x'])*.55)/.042)%1-.5)*.042-.0014;return mix(o,mul(0xd8a83c,.85),aaw(d,q)*(q['e']>.014))
def chest_(q,o,G,Y): x,y=np.abs(q['P'][:,0]),q['P'][:,1];d=np.abs(y-1.600+.55*np.abs(x-.075)-.0)-.0022;d=np.minimum(d,np.abs(y-1.572+.55*np.abs(x-.075))-.0014);f=q['P'][:,2]<0;o=mix(o,mul(G,1.28),aaw(y-1.572+.55*np.abs(x-.075),q)*f*.6);return crest(mix(o,Y,aaw(d,q)*f),q,'butterfly',Y,(0,1.590),.070)
def baptiste():
    """BAPTISTE, the mask that watches: a carved face, a cloak worn to ribbons, a hand of cold fire"""
    SK=0x5a3322;N=0x363560;N2=0x26254a;RP=0xcfc0a4;GH=0x3fe0c8;W0=0xe2d8c4
    s=Suit(SK,hair=0x1f1716,iris=0x9affea,vis=dict(eh=(.0084,.0062),ew=.0214,tilt=.005),sw=.234,bulk=1.06,arm=1.04,head=1.13);J=s.J;c=s.hc;h=s.hh
    def rag(q,o): o=mix(o,N2,(tri(q['s']*6.3+.35*np.sin(q['t']*9+q['s']*14)+.3)<.16+.10*np.sin(q['t']*11+q['s']*23))*.75);o=mix(o,0x4d4c80,(tri(q['s']*9+.5*np.sin(q['t']*7))<.10)*.6);d=q['Lv']-q['t'];return mix(o,0x1d1c38,ss(.12,.0,d+.04*np.sin(q['s']*55))*.7)
    # ---- the head: cloth wound over the skull, locs, the wooden face
    s.scalp(rows=12,off=.004);s.locs(34,.30,.0150,s.locp(0x2a1f1c),(.25,.05,.75),.66,.04,.05,.45,6,.35,.06,None,False,.22,0xc88a3a,7,8,m=5)
    s.band(fab(N,folds=1.2,stitch=False,dirs=(1.,.1),over=rag),.088,.030,.017,.10,thick=.010,bulge=.010,name='headcloth',nu=34);s.band(fab(0x6a6472,trim=0x9a96a4,tw=.004,folds=0,mat=2),.088,.0150,.032,.10,thick=.006,name='browband');s.cowries([(cast(s.vis.H,V(0,.088,.012)[None],norm(V(math.sin(a),0,-math.cos(a)))[None],.24,.040,.002)[0]*h+c) for a in (-.36,-.12,.12,.36)],.0125,s.w1(head=1),n=4,raw=True,skin=False,col=0xd8ece2)
    # mask: planes cut into wood
    nu,nv=28,21;U=np.linspace(-1,1,nu+1);Vv=np.linspace(0,1,nv+1);X=[];
    for v in Vv:
        y=lerp(.052,-.142,v);w=np.interp(v,[0,.18,.45,.70,.88,1],[.082,.092,.088,.068,.044,.022]);x=U*w;b=np.abs(x);z=-.118+np.interp(v,[0,.5,.8,1],[.004,-.004,.0,.014])+(b/.092)**2*.060+(b/.092)**5*.022
        z=z-.024*np.exp(-(b/.010)**2)*np.interp(y,[-.075,-.058,-.050,.030,.050],[0,.3,1.25,.55,0.]);bl=.020+.34*np.clip(b-.012,0,.1);z=z-.011*np.exp(-((y-bl)/.010)**2)*ss(.004,.016,b);ex=(b-.043)/.026;ey=(y-(.002+.28*(b-.030)))/.011;z=z+.014*np.exp(-(ex**4+ey**2));z=z-.010*np.exp(-(((b-.040)/.018)**2+((y+.048)/.016)**2));z=z-.008*np.exp(-((y+.096)/.007)**2-(b/.030)**4)-.007*np.exp(-((y+.118)/.007)**2-(b/.022)**4)+.008*np.exp(-((y+.107)/.0035)**2-(b/.030)**4);X.append(np.stack([x,0*x+y,z],1))
    X=np.array(X);ins=np.abs(X[...,0])<.080;O=X*[1,1,0]+V(0,0,-.02);zf=cast(s.vis.H,O.reshape(-1,3),np.repeat(V(0,0,-1)[None],X[...,0].size,0),.2,.0,.002)[:,2].reshape(X.shape[:2]);X[...,2]=np.where(ins&(zf<-.021),np.minimum(X[...,2],zf-.0065),X[...,2]) # the wood always clears the face behind it
    M=c+X*h
    def mk(q):
        L=(q['P']-c)/h;x,y=L[:,0],L[:,1];b=np.abs(x);n=len(x);px=dict(px=q['px']/float(np.mean(h)));o=fill(n,0xa8743a);gr=tri(y*34+1.6*np.sin(b*38)+.5*np.sin(y*21));o=mix(o,0x8a5a2c,(gr<.24));o=mix(o,0xc08c4c,(gr>.82)*.8);D=0x4a2a16
        u=np.clip((b-.016)/.058,0,1);ey=-.0035+.42*(b-.018);yu=ey+.0098*np.interp(u,[0,.12,.40,.62,.86,1],[0,.50,1.,.92,.50,0]);yl=ey-.0060*np.interp(u,[0,.30,.66,.88,1],[0,.55,1.,.62,0]);e=np.maximum(np.maximum(y-yu,yl-y)*.92,np.abs(b-.045)-.029);o=mix(o,D,aaw(np.maximum(np.maximum(y-yu-.0062*(.35+.65*u),yl-y-.0030*(.4+.6*u))*.92,np.abs(b-.047)-.034),px)) # cut with two strokes of the knife: a long slanted slit
        for pts,w in (([(.014,.028),(.040,.046),(.078,.044)],.0020),([(.020,.050),(.046,.066),(.070,.066)],.0016),([(.064,-.020),(.074,-.052),(.056,-.084)],.0020),([(.076,-.014),(.084,-.045)],.0014),([(.016,-.066),(.034,-.082),(.040,-.104)],.0018)): o=mix(o,D,aaw(stroke(b,y,pts,w,w*.4),px))
        rr=np.hypot(b-.058,y+.046);t=np.arctan2(y+.046,b-.058)/(2*np.pi);o=mix(o,D,aaw(np.where(rr<.015,np.abs(((rr/.0090-t)%1)-.5)*.0090-.0012,9.),px));rr=np.hypot(x,y-.036);o=mix(o,D,aaw(np.abs(rr-.0085)-.0013,px));o=mix(o,0x2fae9c,aaw(rr-.0050,px));o=mix(o,D,aaw(np.maximum(np.abs(y+.107)-.0026,b-.026),px));o=mix(o,0xe8dcc0,aaw(np.abs(b-.0835*np.interp(y,[-.14,-.1,-.05,.05],[.28,.60,.98,1.]))-.0011,px)*.55)
        eye=aaw(e+.0010,px);o=mix(o,0x9afbe8,eye);o=mix(o,0x0f3a3a,aaw(np.maximum(np.abs(b-.043)-.0024,e+.0008),px));return dict(rgb=o*(1-.35*eye)[:,None],mat=np.where(eye>.5,5,2),spec=.35)
    s.sheet(M,.010,mk,s.w1(head=1),np.zeros_like(M)+V(0,0,-1),'leather',name='mask',inner=True,dens=2.6,low=3)
    for sg in (1,-1): # shells tied beside the mask
        p=s.hd(sg*.100,.030,-.030);s.tube([p,p+V(sg*.012,-.05,-.006),p+V(sg*.010,-.125,-.010)],.0048,0 or fab(RP,folds=0,stitch=False),s.hairw(),5,name='cord',low=2);[s.tooth(p+V(sg*(.010+.003*k),-.075-.036*k,-.010),V(sg*.10,-1,-.05),.040,.0110,0xf0e6d0,s.hairw(),flat=.6,bend=.05) for k in range(3)]
    # ---- body: dark coat, wraps, the hand of cold fire
    s.arms(t1=.62);s.handwrap(W0,.440,.760,.6);s.throat(1.70)
    def hot(q): e,i,_d=cellmap(.024,8)(dict(q,x=q['s']));o=lerpc(q,mul(0x1f9a92,.62),mul(GH,.66),ss(.0,.8,hsh(i,2)));o=mix(o,mul(0xc8fff4,.72),aaw(e-.0016,q));return dict(rgb=o,mat=np.full(len(e),5))
    base=wrapglove(W0);s.mitts(q='B');s.mitts(q='A',skin=hot)
    def wisps():
        S,u=J['shoulderA'],s.hu;W=s.w1(twA=.5,handA=.5)
        for i in range(6): a=i*1.05+.4;d=s.hf*math.cos(a)+s.hb*math.sin(a);p=S+u*(.735+.02*(i%2))+d*.040;l=(.105,.075)[i%2];s.shared('wisp',i,3,lambda **k:s.tube([p-u*.01,p+d*.018-u*l*.35,p+d*.040-u*l*.75+s.hf*.008,p+d*.034-u*l*1.10],[.0110,.0150,.0085,.0006],ember(0xa8fff0,0x1f9a92),W,5,'glow',flat=.5,up=d,name='wisp',low=2,**k))
    wisps();s.pants(0x2b2938,.400,1.0,seed=3);s.legring(fab(0x3a3850,folds=.4),.385,.415,.0160,.008);s.legwrap(None,.13,.41);s.sandal(strap=0x26254a,sole=0x1d1c30)
    s.top(fab(0x2b2a48,folds=1.1,stitch=False,seed=3,trim=0x4a4874,tw=.007),1.20,1.760,None,.011,nu=34,nv=11,inner=False,name='coat',sdf=s.Us);s.ring(fab(0x2b2a48,folds=.9,trim=0x4a4874,tw=.005),.0,.120,.006,.006,name='shortsleeve')
    # ---- ragged skirts
    s.tailbone(1.235);lin=fab(N2,folds=.8);rg=lambda sd,**k:fab(N,folds=1.3,stitch=False,seed=sd,over=rag,ao=.75,**k)
    s.skirt(rg(3),1.250,lambda a:.330+.06*np.sin(a*3),.26,6.02,.40,.012,.030,9,nu=50,nv=14,ragged=.062,lining=lin,W=s.robew(1.24),seed=2,name='rag1');s.skirt(rg(5),1.254,lambda a:.560+.07*np.sin(a*2+1),.42,5.90,.46,.022,.028,10,nu=46,nv=11,ragged=.060,lining=lin,W=s.robew(1.24),seed=5,name='rag2');s.skirt(rg(7),1.258,lambda a:.830+.05*np.sin(a*3),.62,5.60,.52,.038,.022,11,nu=40,nv=8,ragged=.050,lining=lin,seed=8,name='rag3')
    s.obi(fab(N2,folds=1.2,stitch=False,dirs=(1.,.1)),1.300,.036,.024,thick=.011);s.belt(fab(0x4a3628,trim=0x7a5a40,tw=.005,folds=0,mat=2),1.246,.024,.054,.011);s.buckle(CARVED('eye'),.042,.032,1.246,-.05,.004)
    s.panel(fab(usvi,trim=mul(W0,.8),tw=.004,folds=.7,seed=3),-.05,.112,1.236,.700,.060,.09,lining=fab(0x8a8068),ragged=.030,nu=14,nv=12);p=s.pouch(.72,1.120,.052,.058,.032,0x5a4434,out=.070,W=s.w1(hips=.4,legA=.6));q=s.rim(.30,1.236,.066);[s.tooth(q+V(.020*k,-.02-.006*k,0),V(.05*k,-1,-.1),.052,.0125,0xf0e6d0,s.hipw(1.2),flat=.5,bend=.08) for k in (-1,0,1)]
    R_=[s.at(a_,h_,.034)[0] for a_,h_ in ((-.30,1.560),(-.05,1.490),(.20,1.430),(.55,1.360),(.95,1.290))];s.rope(R_,.0150,RP,s.fig.torso,26,name='sashrope')
    # ---- the cloak
    def eye(q,o): return crest(rag(q,o),q,'eye',GH,(0,1.535),.100)
    ck=fab(N,folds=1.3,stitch=False,seed=11,over=rag,ao=.8);CW=s.capew(lift=.68,t1=.12,r0=.29,r1=.12);s.cape(ck,lambda t:.900+.10*np.cos(t*4+.7),lambda y:2.88-.85*ss(1.62,1.28,y),1.752,.46,.030,9,ragged=.066,off=.036,lining=lin,seed=6,nu=54,nv=12,mid=1.55,W=CW);s.cape(fab(N,folds=1.3,stitch=False,seed=13,over=eye,ao=.8),lambda t:1.330+.05*np.cos(t*5),lambda y:2.98-.25*ss(1.62,1.35,y),1.760,.42,.018,11,ragged=.050,off=.050,lining=lin,seed=9,nu=54,nv=9,mid=1.58,name='mantle',W=CW)
    s.scarf(fab(N,folds=1.4,stitch=False,seed=12,over=rag),.140,.054,1.798,2,.026);p,D=s.at(.02,1.690,.112);s.dome(p,D,.020,.012,CARVED('spiral',0xe0d2b8,0x7a6248,0xf6ecd8),s.w1(chest=1),nu=10);s.place['cordA']=('chest',p+V(0,-.01,0));s.beads([p+V(0,-.015,-.004),p+V(.006,-.075,-.010),p+V(-.002,-.150,-.008)],.0085,[0xf0e6d0,0x6a4a34],s.w1(cordA=1),n=7,skin=False);s.tooth(p+V(-.002,-.155,-.008),V(0,-1,-.1),.050,.0130,0xf0e6d0,s.w1(cordA=1),flat=.5)
    return s
def usvi(q): # eagle, shield and arrows, drawn anew
    x,y=q['x'],(q['Lv']*.46-q['t']);b=np.abs(x);o=fill(len(x),0xeae0cc);Y=0xe0ac2c
    w=np.minimum(poly_sd(b,y,[(.010,.030),(.030,.062),(.068,.078),(.060,.052),(.052,.040),(.046,.022),(.036,.018),(.028,.002),(.010,.000)]),np.maximum(np.hypot(x-.002,y-.056)-.0105,-9));w=np.minimum(w,poly_sd(b,y,[(0,-.022),(.020,-.046),(.010,-.066),(0,-.060)]));o=mix(o,mul(Y,.55),aaw(w-.0022,q));o=mix(o,Y,aaw(w,q));o=mix(o,mul(Y,.6),aaw(np.abs(((b*.8+y*.6)/.012)%1-.5)*.012-.0010,q)*aaw(w+.003,q)*(b>.020))
    sh=poly_sd(b,y,[(0,.030),(.020,.030),(.020,-.004),(0,-.026)]);o=mix(o,0x33304a,aaw(sh-.0018,q));o=mix(o,0xf4ece0,aaw(sh,q));o=mix(o,0xc8303a,aaw(sh,q)*(tri(x/.0114)<.5)*(y<.016));o=mix(o,0x33509c,aaw(sh,q)*(y>=.016));o=mix(o,0x3f7a4a,aaw(stroke(x,y,[(-.020,-.040),(-.046,-.030),(-.058,-.012)],.0030,.0010),q));o=mix(o,0x33509c,aaw(stroke(x,y,[(.020,-.040),(.046,-.032),(.058,-.014)],.0018,.0010),q))
    for pts in ([(-.096,.030),(-.086,.002),(-.076,.030)],[(.086,.030),(.086,.002)]): o=mix(o,0x33509c,aaw(stroke(x,y,pts,.0034,.0034),q))
    return mix(o,0xb8aa8c,(noise(q['P'],26,3)<.24)*.5)
def taneisha():
    """TANEISHA, spear of the turtle: scutes of green shell rimmed in bone, a great knot of braids"""
    SK=0x7c4628;G=0x3f6b3a;B=0xd8c896;NV=0x2f3f7a
    s=Suit(SK,hair=0x211715,iris=0x6a3a1a,browc=0x17100e,vis=dict(eh=(.0094,.0060),ew=.0230,tilt=.0066,inner=-.0044,brow=(.0125,.0115,.0430,.0300,.0700,.0255),browh=.0074,jaw=.0668,chin=.0158,lash=.0052,wing=.0080,lips=(.0040,.0050),nose=(.0104,.0122)),face=dict(lip=0x7c3830),fem=True,arm=1.20,leg=1.10,sw=.198,muscle=1.1,head=1.12)
    J=s.J;KN=s.hd(0,.128,.085);s.hairset(KN+V(0,.02,.04),KN+V(0,-.36,.12));s.crown((0,.112,.085),24,s.hairp(rows=24,hi=1.8),.010,.007);lp=s.locp(0x2a1e1b);cy=gold(.002);rs=np.random.RandomState(3)
    K=KN+V(0,.050,.050);WK=lambda P:(lambda a:(1-a)[:,None]*s.w1(head=1)+a[:,None]*s.w1(head=.5,hair0=.5))(ss(.03,.12,np.linalg.norm(P-KN,axis=1)))
    s.tube([K+V(0,y,0) for y in (-.090,-.070,-.030,.020,.055,.075,.082)],[.030,.066,.086,.084,.058,.026,.004],s.hairp(rows=9,hi=1.5),WK,12,'hair',name='bun',up=(1,0,0),flat=.95)
    for i in range(13): # braids wound around the knot
        a=i*2.4;y=1-2*(i+.5)/13;n=V(math.cos(a)*math.sqrt(1-y*y),y,math.sin(a)*math.sqrt(1-y*y));t=norm(np.cross(n,V(.3,.6,.2)));e=np.cross(n,t);R=.096;pts=[K+(n*math.cos(x)+t*math.sin(x))*R*np.array([1,.95,1]) for x in np.linspace(-.95,.95,6)];s.braid(pts,.0225,s.hairp(0x2a1e1b,hi=1.9),WK,(.5,) if i%3==0 else (),taper=0,tail=0,i=i,m=3)
    s.rope([KN+V(math.cos(x)*.062,.012+.012*math.sin(x),math.sin(x)*.050+.010) for x in np.linspace(0,2*np.pi,19)],.0125,0xd8a83a,s.w1(head=1),raw=True,name='bunrope')
    for i,(x,l,z) in enumerate(((.052,.50,.075),(-.060,.44,.070),(.085,.33,.040),(-.030,.56,.095))): q=[s.free(p_) for p_ in (KN+V(x*.6,-.02,.05),KN+V(x*1.5,-.13,z+.03),KN+V(x*1.9,-.28,z+.04),KN+V(x*1.8,-l,z+.05))];s.braid(q,.0155,s.hairp(0x2a1e1b,hi=1.9),s.hairw(),(.35,.72),i=i,m=2,key='lb')
    fw=s.frontw();[s.shared('fb',i,2,lambda **k:s.lock([s.hd(x*.8,.092,-.060),s.hd(x,.086,-.078),s.hd(x+sw*.6,.060,-.094),s.hd(x+sw,-.005,-.090),s.hd(x+sw*1.05,-ln,-.080)],.0068,lp,fw,6,9,tip=.6,dens=.9,**k)) for i,(x,sw,ln) in enumerate(((-.052,-.040,.105),(.054,.038,.085)))];s.earrings('hoop',GOLD,.032,.0056)
    he=scute(rim=B,sz=.078);shell=lambda sd=1,bw=.0095,sz=.078:steel(G,B,bw,mat=2,wear=0,dark=.45,art=scute(rim=mul(B,.86),sz=sz,seed=sd))
    # ---- skin, wraps, legs
    s.bust();s.arms();s.mitts();s.handwrap(0xe6dccb,.670,.765,.6);s.ring(fab(0x3a2c26,trim=0x6a5042,tw=.003,folds=0,mat=2),.190,.225,.0060,.006,name='armstrap');s.ring(fab(0x3a2c26,folds=.3,mat=2),.440,.680,.0070,.005,n=4,name='braceunder')
    s.aplate(np.pi/2,1.30,lambda d:.430+.025*d,lambda d:.560-.010*d,lambda t:.020,7,4,.012,shell(3,.008,.062),s.w1(elbowA=.6,twA=.4),mat='leather',bw=.009,name='bracer');s.aplate(np.pi/2,1.25,lambda d:.545+.010*d,lambda d:.680-.020*d,lambda t:.014,7,4,.011,shell(4,.008,.062),s.w1(elbowA=.5,twA=.5),mat='leather',bw=.009,name='bracer2')
    s.calves(y1=1.03,nv=20);s.tight(0x2a2426,.930,.007,trim=0x4e4246,tw=.008);s.legwrap(None,.13,.34);s.sandal();s.legring(fab(0x3a2c26,trim=0x6a5042,tw=.003,folds=0,mat=2),.835,.862,.0065,q='A');s.legring(fab(0x3a2c26,trim=0x6a5042,tw=.003,folds=0,mat=2),.785,.808,.0065,q='A')
    [s.legring(fab(0x3a2c26,folds=0,mat=2),y,y+.024,.0100) for y in (.375,.560)];s.lplate(1.18,g([0,.5,1],[.500,.490,.465]),g([0,.6,1],[.340,.360,.395]),.015,8,5,.012,shell(5,.009,.066),name='greave',bw=.010);s.lplate(1.10,g([0,.5,1],[.640,.620,.575]),g([0,.6,1],[.480,.490,.515]),.022,8,5,.012,shell(6,.009,.066),ridge=.010,name='kneeshell',bw=.010)
    # ---- shell cuirass
    s.top(fab(0x3a2a26,folds=.6,trim=0x6a5042,tw=.006,mat=2),1.24,1.46,None,.008,nu=32,nv=6,inner=False,name='waist');s.top(shell(8,.009),lambda a:1.462-.020*np.exp(-((np.abs(a)-.38)/.24)**2)+.02*ss(1.,2.2,np.abs(a)),lambda a:1.692-.055*np.exp(-(a/.24)**2)-.025*ss(.9,2.2,np.abs(a)),None,.0165,nu=40,nv=8,mat='leather',fold=0,name='breastplate',inner=False,thick=.014)
    # the carapace on her back
    s.tplate(np.pi,.80,lambda d:1.712-.050*d**2,lambda d:1.405+.075*d**2,.040,10,9,.018,shell(9,.012,.095),ridge=.0,bw=.013,rise=.006,name='carapace')
    for i in range(2): s.top(shell(10+i,.007,.060),1.375-.070*i,1.445-.070*i,None,.0175-.004*i,nu=32,nv=3,mat='leather',fold=0,name='lame',inner=False,thick=.010)
    s.yoke(.102,.018,fab(0x4a3628,trim=B,tw=.004,folds=0,mat=2),.014,.010,-.70,.74,.080,.088)
    N_=[s.at(a_,h_,.010)[0] for a_,h_ in ((.80,1.762),(.50,1.722),(.20,1.692),(0,1.684),(-.20,1.692),(-.50,1.722),(-.80,1.762))];s.beads(N_,.0085,[0xe8dcc0,0x8a5a34,0x2f8a80],n=24);p,D=s.at(0,1.672,.030);s.tooth(p,V(0,-1,-.1),.046,.0150,0xf0e6d0,s.w1(chest=1),flat=.4)
    s.pauldron(shell(12,.013,.098),3,'AB',1.22,1.46,grow=.026,thick=.015,bw=.013,rise=.005,mat='leather',nu=11)
    # ---- waist and hips
    s.belt(fab(0x4a3a28,trim=0x7a6040,tw=.005,folds=0,mat=2),1.258,.028,.034,.012);s.buckle(CARVED('turtle',0xb89a68,0x3a4a2a,0xe0cc98),.048,.036,1.258,0,.004)
    for i in range(3):
        for a_ in (.92,1.78,2.62): s.tasset(a_,.42,1.240-.090*i,.112,.038+.032*i,.34,shell(20+i*3+int(a_),.009,.066),nu=6,nv=4,mirror=True,mat='leather',cut=.18,thick=.013)
    def bw(q): # waves and the turtle on navy
        x,y=q['x'],q['Lv']-q['t'];o=fill(len(x),NV);[None for _i in ()]
        for k in (.225,.255,.285): o=mix(o,0xe8e4d8,aaw(np.abs(y-k-.010*np.sin(x*62))-.0040,q))
        u,v=x/.056,(y-.118)/.056;b=np.abs(u);t=np.minimum(np.hypot(u/.62,v/.80)-1,np.minimum(np.hypot(u,v-1.02)-.24,np.minimum(np.hypot((b-.80)/.42,(v-.45)/.20)-1,np.hypot((b-.62)/.30,(v+.70)/.18)-1)));o=mix(o,0xe8e4d8,aaw(t*.02,q));return mix(o,NV,aaw(np.abs(((b*1.3)%1)-.5)*.02-.0024,q)*(np.hypot(u/.5,v/.68)<1))
    s.tailbone(1.225);s.panel(fab(bw,trim=0xe8e0cc,tw=.007,folds=.8),0.,.100,1.240,.590,.040,.07,.10,lining=fab(mul(NV,.6)),nu=12,nv=13);s.panel(fab(NV,trim=0xe8e0cc,tw=.007,folds=.9,seed=5),np.pi,.105,1.240,.640,.040,.12,.10,lining=fab(mul(NV,.6)))
    s.pouch(1.30,1.150,.046,.052,.030,0x7a5c3a,out=.085,W=s.w1(hips=.5,legA=.5));q=s.rim(-.42,1.245,.052);s.place['cordB']=('hips',q);s.cowries([q+V(-.002*k,-.022-.030*k,-.004-.002*k) for k in range(5)],.0135,s.w1(cordB=1),n=5,raw=True,skin=False);s.tooth(q+V(-.008,-.160,-.012),V(0,-1,-.1),.050,.0140,0xf0e6d0,s.w1(cordB=1),flat=.5)
    return s
CAST=dict(jabari=jabari,darius=darius,kalina=kalina,baptiste=baptiste,taneisha=taneisha)
