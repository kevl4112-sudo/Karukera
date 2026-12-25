from wear import *
STONE=dict(cols=(0x3a9a9e,0x2f878e,0x4aaeb0,0x2a7680),edge=0x1c3a40,s=10,w=.07,fleck=0xd8a85a)
def jabari():
    s=Wear(0x5e3320,bulk=1.36,sw=.285,arm=1.36,leg=1.12,head=1.10,beard='full',brow=1.2,fierce=1,mouth='frown',iris=0x2a1a10,eh=.080);st=cells(**STONE)
    s.sandal=0x2c3260;s.pants(0xcdb48c,y0=.40,loose=1.5).wraps(0x2f3566,.135,.30).wraps(0xe0d4c0,.29,.42)
    red=(0xb8322a,.050,0xf0dcb0)
    s.skirt(1.27,.84,lambda u,v,x:mix(cloth(0xd6c4a0)(x),0x2f3f80,(np.abs(u)<.045)),flare=.09,hem=(0xc23a2c,.062,0xf0d8a0),folds=.018,n=8,out=.004)
    for i in range(12):
        a=(i+.5)/12*2*np.pi-np.pi
        if abs(a)<.30: continue
        c=s.rim.__func__ if 0 else None
    s.belt(0x2f3566,h=.030,plate_=False,off=.034)
    for i in range(11):
        a=lerp(.38,2*np.pi-.38,i/10);n=V(math.sin(a),0,-math.cos(a));c=s.rim(a,1.09,.045);s.m.add(boxsdf(c,V(.072,.115,.014),rot(0,-a,0)@rot(.22,0,0),.012),lambda x,c=c:mix(st(x),0xd8c8a0,(np.abs(x['P'][:,1]-c[1]+.098)<.010)),s.skirtw(.6,1.2,.7),soft=False,name='tasset')
    s.obi(0x2f3a7a,1.30,.050).obi(0xb8322a,1.355,.018,off=.030)
    for a in(-.16,.16): s.rope([s.rim(a,1.27,.02),s.rim(a*1.2,1.10,.075),s.rim(a*1.3,.98,.10)],.012,0xe4d2a8,w=s.hang('sash',1.26,.2));s.leaves([(s.rim(a*1.3,1.00,.10),s.rim(a*1.35,.84,.115),.030,.022,(0,0,-1))],[0xf0e6d0],s.hang('sash',1.26,.2),rib=False)
    q=s.rim(0,1.30,.0);s.m.add(Prims().ell(q,(.046,.046,.022),k=0),lambda x:crest(fill(len(x['P']),0xe8dcc8),x,'spiral',0x8a7a6a,(0,1.30),.042,back=False),s.rigid('hips'),soft=False)
    # stone cuirass in slabs
    s.shell(.034,lambda P:np.maximum.reduce([1.42-P[:,1]+.25*np.abs(P[:,0]),P[:,1]-1.79,np.abs(P[:,0])-.235,np.where(P[:,2]<0,P[:,1]-1.735+.0*P[:,0],-1.)]),lambda x:crest(st(x),x,'wave',0xe8dcc0,(0,1.56),.15))
    s.pad('AB',(.125,.095,.125),st,off=(.0,.045,0),cut=-.30,edge=0xd8c8a0,tilt=.30,thick=.016,layers=2,lay=.075)
    s.coral(V(.23,1.80,.0),(.35,1,.10),.30,seed=4,w=lambda P:s.W(P,clavA=.5,shM_A=.5)).coral(V(-.24,1.80,.06),(-.5,.9,.3),.20,seed=9,w=lambda P:s.W(P,clavB=.5,shM_B=.5))
    s.badge(V(-.10,1.70,-.21),.050,.036,-.15);s.armband('AB',.60,.665,0xe0d4c0,.010).armband('AB',.655,.755,0x2f3566,.012).handwrap('AB',0x2f3566,.745,.84,.8)
    def tat(c,o): P=c['P'];k=(np.sin(P[:,1]*62+2.4*np.sin(P[:,2]*32+P[:,0]*18))>.45)&(np.abs(P[:,0])>.33)&(P[:,1]>1.47)&(P[:,1]<1.70);return mix(o,0x24161a,k*.85)
    s.tattoo=tat
    # the spiral shell shield on the left forearm
    u=s.u*[-1,1,1];E=s.J['elbowB']+u*.17;n=np.cross(u,V(0,0,1));n=n if n[0]<0 else -n;c=E+n*.115;R=np.stack([u,V(0,0,1),n],1);S1=Prims().ell(c,(.265,.245,.075),R,k=0).ell(c+n*.055,(.150,.145,.060),R,k=.03).ell(c+n*.095,(.075,.072,.045),R,k=.02)
    def sh(x):
        q=(x['P']-c)@R;d=np.hypot(q[:,0]/.265,q[:,1]/.245);t=np.arctan2(q[:,1],q[:,0]);o=np.where((d>.62)[:,None],np.where((np.sin(t*1.0+.6)>-.35)[:,None],st(x),mix(fill(len(d),0xd8c4a0),0x8a7258,(np.sin(q[:,0]*120)*np.sin(q[:,1]*110)>.5))),fill(len(d),0xe6b890));sp=(np.log(np.maximum(d,.02))*1.35-t/(2*np.pi))%1;o=mix(o,0xf4dcc0,((np.abs(sp-.5)<.22)&(d<.62))*.8);o=mix(o,0x6a3f30,((sp<.07)&(d<.62)));o=mix(o,0xb87a58,((tri(t*7)<.16)&(d<.62)&(d>.12))*.55);return mix(o,INK,(np.abs(d-.62)<.018))
    s.m.add(S1,sh,lambda P:s.W(P,elbowB=1.),soft=False,name='shield')
    for k,(a,b) in enumerate(((.75,.9),(-2.2,1.0),(1.35,.7))): p=c+R@V(math.cos(a)*.21,math.sin(a)*.20,.03);s.coral(p,R@V(math.cos(a)*.8,math.sin(a)*.8,.7),.15*b,seed=20+k,r=.012,w=lambda P:s.W(P,elbowB=1.))
    s.scalp(0x17110f,back=-.05).locs(38,.30,.0160,0x211817,0xc88a3a,1,wind=(0,.05,.9),grav=.45,lift=.04,seed=3,front=.35,ymin=.10).hoops(r=.020).curlbeard(0x17110f,1.55);return s
def darius():
    s=Wear(0x6e3f26,beard='goatee',brow=1.1,fierce=1,iris=0x2a1a10,mouth='flat',arm=1.08,sw=.236)
    s.pants(0x37302f,y0=.40,loose=1.1).wraps(y1=.41);G=0x24663a;steel=lambda x:mix(fill(len(x['P']),0x8a8c96),0x5c5e68,(tri(x['P'][:,1]*13)<.13))
    s.greave(0x8a8c96,.46,.70,0x4a4650,off=.052)
    def lam(x): P=x['P'];o=fill(len(P),0x8c8e98);r=(P[:,1]*15)%1;c_=(P[:,0]*13+np.floor(P[:,1]*15)%2*.5)%1;o=mix(o,0x35323a,((r<.12)|((c_<.10))));return mix(o,0xd8dae0,((np.abs(r-.75)<.08)&(np.abs(c_-.3)<.14))*.8)
    s.shell(.010,lambda P:np.maximum(1.2-P[:,1],P[:,1]-1.76),cloth(0x2a2628));s.shell(.028,lambda P:np.maximum.reduce([1.36-P[:,1],P[:,1]-1.69,np.abs(P[:,0])-.20]),lam)
    s.belt(0x4a3628,plate_=False,off=.030);s.rope([s.rim(a,1.255+.014*math.sin(a*3),.020) for a in np.linspace(0,2*np.pi,24)],.017,0xd8c08a,'hips',n=60)
    for a in(.10,.26): s.rope([s.rim(a,1.24,.03),s.rim(a*1.1,1.05,.06),s.rim(a*1.1,.90,.075)],.0135,0xd8c08a,w=s.hang('sash',1.24,.2));s.leaves([(s.rim(a*1.1,.93,.075),s.rim(a*1.1,.80,.08),.024,.020)],[0xd8c08a],s.hang('sash',1.24,.2))
    s.panel(.62,.098,1.235,.72,lambda u,v,x:zig(0x24663a,0xf0c22c,1.4,2.2,.34)(u,v),fr=0xe8b82a,out=.014,flare=.05)
    for i in range(3): c=s.rim(-.95,1.16-.085*i,.030+.012*i);s.m.add(boxsdf(c,V(.088,.052,.012),rot(0,.95,0)@rot(.15,0,0),.010),lambda x:mix(steel(x),0xc8cad0,(tri(x['P'][:,0]*9)<.10)*.5),s.hang('flapB',1.2,.25),soft=False)
    s.pouch(1.5,1.13,.045,.060,.028)
    s.armband('AB',.47,.70,0x8a8c96,.018,edge=0x4a4650,flare=.02,soft=False).handwrap('AB',0xe0d4c0,.69,.77).armband('AB',.20,.25,0xc8b490,.010)
    def cp(a,v,x):
        o=cloth(G)(x);o=mix(o,0x1c5230,(np.sin(a*7+2*np.sin(x['y']*5))>.75)*.8);o=crest(o,x,'butterfly',0xf0c22c,(0,1.32),.16);return mix(o,0x5a9a3a,(x['y']<.62+.05*np.sin(a*9))*.6)
    s.cape(cp,y1=1.80,y0=.40,spread=lambda y:2.62-.95*ss(1.66,1.35,y),flare=.17,ragged=.13,n=9,folds=.030)
    s.m.add(Prims().cone((-.13,1.775,-.01),(.13,1.775,-.01),.070,.070,k=0).ell((0,1.755,-.03),(.18,.050,.14),k=.05),cloth(G),s.torso,fine=True,name='collar')
    q=V(-.055,1.735,-.170);s.m.add(Prims().ell(q,(.040,.040,.018),k=0),lambda x:crest(fill(len(x['P']),0xe8e0d0),x,'spiral',0x7a7068,(-.055,1.735),.036,back=False),s.rigid('chest'),soft=False)
    s.rope([V(-.05,1.73,-.175),V(.04,1.66,-.17),V(.11,1.73,-.13)],.010,0xd8c08a,'chest')
    s.scalp(0x1a1312,back=-.07,rows=22).locs(34,.30,.0165,0x241a18,None,0,wind=(.2,.55,.7),grav=.10,lift=.05,seed=6,ymin=.45,front=.95,top=True).hoops(r=.018)
    c=s.hc+V(0,.150,.055)*s.hs;s.m.add(Prims().cone(c-V(0,.018,0),c+V(0,.018,.006),.045,.045,k=0),lambda x:mix(fill(len(x['P']),0xd0b070),0x7a5a30,(tri(x['P'][:,1]*70)<.3)),s.rigid('head'),fine=True);return s
def kalina():
    s=Wear(0x9a5a34,fem=True,brow=1.,iris=0x4a2a14,lip=0x9a4a3a,mouth='flat',fierce=1);G=0x1f6b42;Y=0xd8a83c
    s.tight(0x231f22,.86).wraps(y1=.36).greave(G,.42,.60,Y,side='B');s.pouch(-1.4,.80,.034,.052,.020,bone='legB',c=(-.245,.86,.0))
    sc=lambda x:mix(cloth(G)(x),0x2f8a58,(tri(x['P'][:,1]*11+np.abs(x['P'][:,0])*4)<.22))
    s.shell(.010,lambda P:np.maximum(1.22-P[:,1],P[:,1]-1.46),cloth(0x2a2226));s.crop(G,Y,1.455,1.70,off=.022,paint=lambda x:crest(sc(x),x,'butterfly',Y,(0,1.60),.075),tw=.018)
    s.pad('AB',(.090,.070,.095),sc,off=(.0,.028,0),cut=-.1,edge=Y,tilt=.30,thick=.011);s.badge(V(0,1.66,-.16),.050,.028)
    s.belt(0x4a3022,pouches=[]);s.stand=.03
    for i in range(3):
        for a in(.85,1.55,-1.5): c=s.rim(a,1.17-.088*i,.026+.020*i);s.m.add(boxsdf(c,V(.080,.052,.012),rot(0,-a,0)@rot(.20,0,0),.010),lambda x,c=c:mix(fill(len(x['P']),G),Y,(np.abs(np.abs(x['P'][:,1]-c[1])-.043)<.008)),s.skirtw(.75,1.2,.8),soft=False)
    s.skirt(1.235,lambda a:.80,lambda u,v,x:cloth(0x1b5a38)(x),flare=.06,a0=1.9,a1=4.4,hem=(Y,.03,0x8a2a1c),out=.006)
    s.panel(-.20,.115,1.225,.56,lambda u,v,x:trimmed(flag('guyana'),Y,.06)(u,v,x),out=.018,flare=.08,point=.16,bone='sash');s.panel(2.9,.10,1.225,.50,lambda u,v,x:trimmed(zig(G,Y,2,3),Y,.09)(u,v,x),out=.016,flare=.09,point=.12,bone='flapB')
    s.armband('AB',.19,.215,Y,.008).crystals('AB');
    for q in 'AB': s.m.parts=[p for p in s.m.parts if p.name!='hand'+q];sg=1 if q=='A' else -1;s.m.add(s.hand[q],lambda x:(mix(fill(len(x['P']),0x2fc890),0xb8ffe0,(np.sin(x['P'][:,1]*90+x['P'][:,2]*70)>.55)),np.full(len(x['P']),.30)),s.armw(q),name='hand'+q)
    s.scalp(0x17141a,line=0x0c0a10,back=-.09);h=s.hs;c=s.hc;pa=[]
    for i in range(46):
        a=lerp(-2.35,2.35,(i%23)/22);k=.0 if i<23 else .012;dx,dz=math.sin(a),math.cos(a);l=1.05+.05*math.sin(i*2.3);pa.append(([c+V(dx*.03,.128+k,.02+dz*.03)*h,c+V(dx*.100,.070,.02+dz*.115)*h,c+V(dx*.112,-.08,.035+dz*.13)*h,V(dx*.135,1.60,.10+max(dz,-.2)*.115),V(dx*.145,1.35,.13+max(dz,0)*.09),V(dx*.115,l,.14+max(dz,0)*.07)],[.010,.021,.023,.023,.020,.005]))
    s.strands(pa,None,0x1e1a22,0x5a5468).hoops(0xe0b040,.028,.0055).armband('A',.205,.21,Y,.008);return s
def baptiste():
    s=Wear(0x5a3322,brow=1,iris=0x9affea,sw=.232,head=1.12);N=0x35345a;s.pants(0x2b2938,y0=.36,loose=.9).wraps(y1=.38,y0=.14)
    s.shell(.018,lambda P:np.maximum(1.15-P[:,1],P[:,1]-1.80),cloth(0x2a2a48));s.belt(0x4a3628,pouches=[(.75,1.15,.050,.056,.030)]);T=lambda x:mix(cloth(N)(x),0x4a4978,(np.sin(x['P'][:,0]*22+x['P'][:,1]*9+3*np.sin(x['P'][:,1]*7))>.72)*.8)
    s.skirt(1.26,.30,lambda u,v,x:T(x),flare=.14,ragged=.10,n=9,folds=.030,out=.002,share=.7);s.skirt(1.25,.62,lambda u,v,x:mix(T(x),0x2a294a,.25*np.ones(len(u))),flare=.10,ragged=.12,n=11,folds=.026,out=.022,a0=.5,a1=5.78,seed=4)
    s.belt(0x4a3628,off=.052);s.panel(-.10,.125,1.215,.70,flag('usvi'),out=.040,flare=.07,ragged=.05,bone='sash')
    s.rope([V(-.17,1.74,-.10),V(-.02,1.50,-.175),V(.15,1.28,-.14)],.020,0xcfc0a4,w=s.torso)
    def cp(a,v,x): return crest(T(x),x,'eye',0x4fe8d0,(0,1.42),.13)
    s.cape(cp,y1=1.82,y0=.92,spread=lambda y:3.0-.5*ss(1.70,1.3,y),flare=.14,ragged=.14,n=10,folds=.030,r=(.02,.02))
    s.m.add(Prims().cone((-.12,1.790,.0),(.12,1.790,.0),.082,.082,k=0).ell((0,1.76,-.03),(.20,.060,.16),k=.05),T,s.torso,fine=True,name='collar')
    s.beads([V(.02,1.70,-.200),V(-.03,1.60,-.215),V(-.02,1.50,-.215)],.020,[0xf0e6d0],n=4,shell=True)
    s.armband('AB',.44,.74,0xe0d4c0,.010,paint=lambda x,t:mix(fill(len(t),0xe0d4c0),0x8a7a66,((t*30)%1<.14)))
    s.m.parts=[p for p in s.m.parts if p.name!='handA'];s.m.add(s.hand['A'],lambda x:(mix(fill(len(x['P']),0x2fb8b0),0xb8fff0,(np.sin(x['P'][:,1]*80+x['P'][:,2]*60)>.5)),np.full(len(x['P']),.8)),s.armw('A'),name='handA')
    # carved mask
    h=s.hs;c=s.hc;H=s.H;M=Prims().ell(c+V(0,.0,-.030)*h,r3((.088,.120,.098))*h,k=0).cone(c+V(0,.045,-.120)*h,c+V(0,-.055,-.142)*h,.012*h,.020*h,k=.03*h).cone(c+V(0,-.10,-.085)*h,c+V(0,-.128,-.075)*h,.036*h,.024*h,k=.03*h)
    def mk(x):
        P=x['P'];u=(P[:,0])/(.1*h);v=(P[:,1]-c[1])/(.1*h);b=np.abs(u);o=fill(len(u),0xa8743a);o=mix(o,0x7a4e24,(tri(v*2.2+b*1.6+.25*np.sin(u*5))<.18));o=mix(o,0x5a3618,(np.abs(b-.10-.10*v)<.022));o=mix(o,0x5a3618,((np.abs(np.hypot(b-.52,v+.28)-.17)<.03)|(np.hypot(b-.52,v+.28)<.06)));o=mix(o,0x5a3618,(np.abs(v+.72-.35*(b<.3)*(.3-b))<.022)*(b<.34));w=(v-.22-.28*(b-.4));e=(np.abs(w)<.105*np.clip(1-((b-.42)/.26)**2,0,1))&(P[:,2]<c[2]);k=(np.abs(w)<.105*np.clip(1-((b-.42)/.26)**2,0,1)+.045)&(b>.12)&(b<.74);o=mix(o,INK,k);o=mix(o,0xd8fff4,e);return o,e*1.
    s.m.add(lambda P:np.maximum(M(P),P[:,2]-c[2]-.012),mk,s.rigid('head'),*M.box(),fine=True,soft=False,name='mask')
    # wrapped head
    W=Prims().ell(c+V(0,.040,.026)*h,r3((.112,.120,.126))*h,k=0).ell(c+V(0,-.05,.05)*h,r3((.106,.12,.10))*h,k=.05);s.m.add(lambda P:np.maximum(W(P),-(M(P)-.004)),T,lambda P:s.W(P,head=ss(1.80,1.90,P[:,1]),neck=1-ss(1.80,1.90,P[:,1])),*W.box(),fine=True,name='wrap')
    s.headband(0x8a8690,y=.085,off=.030,h_=.022).locs(24,.26,.0165,0x241a18,0xc88a3a,1,wind=(.35,.35,.7),grav=.2,lift=.03,seed=6,ymin=.35,front=.9)
    for sg in(-1,1): s.rope([c+V(sg*.108,.02,-.03)*h,c+V(sg*.125,-.09,-.045)*h,c+V(sg*.12,-.18,-.05)*h],.010,0x2a2028,w=s.hairw());s.leaves([(c+V(sg*.12,-.13-.05*i,-.05)*h,c+V(sg*(.125+.02*i),-.215-.05*i,-.055)*h,.016,.012) for i in range(2)],[0xf0e6d0,0xb8522c],s.hairw(),fine=True,rib=False)
    return s
def taneisha():
    s=Wear(0x7c4628,fem=True,brow=.9,iris=0x3a2214,lip=0x8a3f30,mouth='flat',arm=1.22,leg=1.12,sw=.195,muscle=1.1);G=0x3f6b3a;B=0xd8c896;he=cells((0x3f6e3c,0x35602f,0x4c7e46),B,9,.13,8)
    s.tight(0x2a2426,.90).wraps(y1=.32).greave(G,.36,.66,B,paint=he)
    s.shell(.010,lambda P:np.maximum(1.22-P[:,1],P[:,1]-1.45),cloth(0x3a2a24));s.crop(G,B,1.425,1.69,off=.024,paint=lambda x:crest(he(x),x,'turtle',B,(0,1.57),.10),tw=.018);s.badge(V(0,1.645,-.17),.050,.030)
    s.pad('AB',(.125,.120,.130),he,off=(.018,.015,0),cut=-.45,edge=B,tilt=.62,thick=.015)
    s.belt(0x4a3a28,plate_=False)
    for i in range(3):
        for a in(.75,1.35,1.95,2.6,-.85,-1.45,-2.05,-2.7): c=s.rim(a,1.165-.092*i,.026+.024*i);s.m.add(boxsdf(c,V(.074,.056,.013),rot(0,-a,0)@rot(.24,0,0),.012),lambda x,c=c:mix(he(x),B,(np.abs(np.abs(x['P'][:,1]-c[1])-.046)<.009)),s.skirtw(.75,1.2,.8),soft=False)
    s.panel(-.05,.098,1.235,.66,lambda u,v,x:trimmed(flag('bvi'),0xe8e0cc,.05)(u,v,x),out=.018,flare=.06);s.pouch(2.2,1.20,.05,.05,.03,0x7a5c3a);s.beads([s.rim(.45,1.22,.04),s.rim(.5,1.08,.07),s.rim(.5,.95,.085)],.017,[0xf0e6d0],w=s.hang('sash',1.24,.2),n=4,shell=True)
    s.armband('AB',.46,.68,G,.018,paint=lambda x,t:mix(he(x),B,(tri(t*9)<.15)),edge=B,flare=.012,soft=False).handwrap('AB',0xe6dccb,.68,.76).armband('AB',.17,.21,0x3a2c26,.007)
    s.beads([V(-.09,1.79,-.05),V(-.045,1.725,-.115),V(0,1.70,-.13),V(.045,1.725,-.115),V(.09,1.79,-.05)],.012,[0xe8dcc0,0x8a5a34],n=12)
    s.scalp(0x1c1413,rows=24,back=-.09);h=s.hs;c=s.hc+V(0,.115,.115)*h;rs=np.random.RandomState(3)
    for i in range(16): a=i*2.4;y=1-2*(i+.5)/16;q=c+V(math.cos(a)*math.sqrt(1-y*y)*.070,y*.070,math.sin(a)*math.sqrt(1-y*y)*.062)*h;d=np.cross(q-c,V(.3,.6,.2));d/=np.linalg.norm(d);n=(q-c)/np.linalg.norm(q-c);s.braid([q-d*.07,q+n*.030,q+d*.07],.024,0x261b19,0xd8a83a,[.5] if i%2 else [],tail=0,w=lambda P:s.W(P,head=.6,hair2=.4))
    for sg in(-1,1): s.braid([c+V(sg*.03,-.03,.05),c+V(sg*.07,-.16,.09),c+V(sg*.08,-.30,.085),c+V(sg*.075,-.42,.07)],.018,0x261b19,0xd8a83a,[.3,.62,.9])
    s.hoops(0xe0b040,.026,.0060);return s
CAST=dict(jabari=jabari,darius=darius,kalina=kalina,baptiste=baptiste,taneisha=taneisha)
