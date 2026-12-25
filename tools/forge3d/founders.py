"""The four founders. Toussaint has his own file (hero_toussaint.py); here are Léo Zéklè, Ansèlm and Yana."""
from suit import *
def leo():
    """LÉO ZÉKLÈ, storm runner: black work jacket and hood lined in cane yellow, lightning everywhere, a kente cloth on the hip"""
    K=0x2b2932;K2=0x24232c;Y=0xf2b81f;W=0xe9e4ea;SK=0x8d5a38
    def marks(x,y,z,col,A):
        col=mix(col,0xfff6da,A(bolt(x-.052,y+.030,.0150,.0135)));return mix(col,Y,A(bolt(-(x+.054),y+.027,.0110,.0095)))
    s=Suit(SK,hair=0x211b1e,iris=0xe0a020,vis=dict(eh=(.0092,.0066),ew=.0214,tilt=.0062,inner=-.0040,brow=(.0115,.0100,.0410,.0310,.0690,.0265),browh=.0092,jaw=.0755,chin=.0205,frown=-.0030,mouth=(-.0700,.0250),iris=.0092,lash=.0036),face=dict(marks=marks,wrinkle=.35),sw=.206,bulk=.95,arm=.90,leg=.98,head=1.17,muscle=.9)
    c=s.hc;h=s.hh;J=s.J
    # ---- hair: shaved sides with a bolt cut in, thick locs tied high, a few falling on one side
    def fade(q):
        P=(q['P']-c)/h;n=len(P);x,y,z=P.T;o=fill(n,s.hair)*.5+C(SK)*.5;k=ss(-.09,-.01,y);o=lerpc(q,mul(SK,.80),lerp(C(SK),C(s.hair),.72),k);o=o*(1+.10*np.where((np.floor(q['s']*620)+np.floor(q['t']*620))%2>0,1,-1))[:,None]
        for d in (bolt(z-.048,y-.014,.062,.040)+9*(np.abs(x)<.03),bolt(x+.012,y-.010,.066,.046)+9*(z<.05)): o=mix(o,mul(SK,.55),aaw(np.abs(d)-.0030,q));o=mix(o,Y,aaw(np.abs(d)-.0016,q))
        return dict(rgb=o,ink=.7)
    s.scalp(paint=fade,off=.002)
    def topline(q): r=s.hairp(rows=14)(q);return r
    s.cap(s.vis,[(0,.0725),(.020,.0780),(.045,.0790),(.066,.0700),(.085,.0620),(.110,.0600),(.140,.0640),(.180,.0660),(.240,.0640),(.3142,.0620)],(0,.130,.060),14,topline,.011,.0055,7,name='top')
    KN=s.hd(0,.142,.062);s.hairset(c+V(0,-.02,.10),c+V(0,-.2,.14),KN);rs=np.random.RandomState(4);lp=s.locp();tw=lambda P:(lambda a:np.array([s.w1(head=1)*0])if 0 else (1-a)[:,None]*s.w1(head=1)+a[:,None]*s.w1(hair2=1))(ss(.03,.12,np.linalg.norm(P-KN,axis=1)));cy=steel(Y,0xffe48a,.002,wear=0)
    k=0
    for n_,el,ln,o_ in ((3,1.25,.20,.2),(7,.72,.215,.0),(8,.28,.200,.4)):
        for i in range(n_):
            az=(i+o_)/n_*2*np.pi+rs.uniform(-.12,.12);e=el+rs.uniform(-.08,.08);d=V(math.sin(az)*math.cos(e),math.sin(e),math.cos(az)*math.cos(e));pts=[KN-d*.02,KN+d*.03]
            v=d.copy()
            for j in range(4): v=norm(v+V(0,-.13*(j+.6)*(1.25-e*.6),0)+rs.normal(0,.05,3));pts.append(s.free(pts[-1]+v*ln/4.4,False))
            r=.0165*(1+.15*rs.rand());s.shared('hl',k,5,lambda **q:s.lock(pts,r,lp,tw,7,8,dens=.85,tip=.70,**q))
            if k%2==0: s.shared('hc',0,1,lambda **q:s._cuff(pts,(.60,.78)[k//2%2],r*1.02,cy,tw,l=.024,**q))
            k+=1
    n_=norm(V(0,.9,.35));e1=norm(np.cross(n_,V(1,0,0)));e2=np.cross(n_,e1);s.surf(np.array([[KN+n_*o+(e1*math.cos(x)+e2*math.sin(x))*r_ for x in np.linspace(0,2*np.pi,15)] for o,r_ in ((-.026,.040),(-.022,.047),(-.002,.046),(.003,.038))]),cy,s.w1(hair2=.3,head=.7),KN,'metal',wrap=True,name='tie')
    fw=s.frontw()
    for i,(x,ln,sw) in enumerate(((-.030,.150,-.030),(-.052,.225,-.034),(-.066,.185,-.026),(-.074,.120,-.018),(.036,.075,.030))):
        p=s.hd(x,.088,-.064);pts=[p+V(-x*.4,.012,.03),p,p+V(sw*.55,-.012,-.022),p+V(sw,-ln*.42,-.024),p+V(sw*1.15,-ln*.75,-.018),p+V(sw*1.05,-ln,-.012)];s.shared('hf',i,3,lambda **q:s.lock(pts,.0108-.0008*i,lp,fw,7,10,dens=.9,tip=.6,**q))
    s.earrings('ring',Y)
    # ---- body, hands, feet
    s.arms(t0=.28);s.mitts(0x2f2d3a);s.legring(0x2f2d3a,.10,.42,.0065,nu=16) if 0 else None
    def sock(q): v=q['P'][:,1];o=fill(len(v),0x2d2b38);b=np.minimum(np.abs(v-.352),np.abs(v-.305));return dict(rgb=mix(mix(o,0x15131a,aaw(b-.0155,q)),Y,aaw(b-.0130,q)))
    s.legwrap(sock,.15,.46,.0065)
    def bootart(q,o): P=q['P'];x=P[:,0]-J['ankleA'][0];d=bolt(-(x-.004+.10*P[:,2]),(P[:,2]+.055)*-1.,.050,.036)+9*(q['N'][:,1]<.25);return both_ink(o,d,q,Y,mul(K,.5))
    s.boot(K,Y,top=.200,over=bootart,off=.0115)
    s.legring(fab(K,trim=Y,tw=.006,folds=0),.150,.196,.0230)
    p=lambda sg:s.legc(np.array([.173]))[0]+V(.050,0,-.030);s.on('AB',lambda:s.plaque(cast(s.Lg,s.legc(np.array([.173])),V(.80,0,-.60)[None],.2,.029)[0],V(.80,0,-.60),.013,.017,steel(Y,0xffe48a,.0035,wear=0),s.w1(kneeA=1)))
    # ---- trousers with the storm running down one leg
    def trs(q):
        P=q['P'];n=len(P);a=np.arctan2(P[:,0]-np.interp(P[:,1],[.12,.6,1.12],[.15,.128,.092]),-P[:,2])*.10;y=P[:,1];o=fill(n,K)
        d=bolt(a-.008,y-.800,.110,.115);zz=seg(a,y,(.075,.700),(.060,.655));
        for p0,p1 in (((.060,.655),(.085,.610)),((.085,.610),(.066,.560)),((.066,.560),(.078,.520))): zz=np.minimum(zz,seg(a,y,p0,p1))
        d=np.minimum(d,zz-.0055);d=np.minimum(d,np.maximum(np.abs(y-.640-(a+.2)*.55)-.0055,-(a+.10)));o=mix(o,mul(K,.45),aaw(d-.0026,q));o=mix(o,Y,aaw(d,q));e=np.abs(np.abs(a-.150)-.003)-.0007;return mix(o,mul(K,.55),aaw(e,q))
    s.pants(trs,.415,.95,top=1.270);s.legring(fab(K2,folds=.6),.398,.432,.0170,.008)
    # ---- shirt
    s.top(fab(0x30303f,folds=.9,stitch=False,trim=0x3d3d50,tw=.008,seed=3),1.21,lambda a:1.728+.030*(1-np.cos(a))*.5,None,.007,nu=32,nv=11,inner=False,fold=.003,name='shirt')
    s.throat()
    # ---- the jacket
    def jacket(q,o):
        P=q['P'];x,y,z=P.T;ax=np.abs(x);bk=z>.02
        d=bolt(-(x-.004),y-1.475,.250,.165)+9*(~bk);d=np.minimum(d,bolt(ax-.128,y-1.535,.062,.075)+9*bk);d=np.minimum(d,bolt(ax-.150,y-1.375,.050,.050)+9*bk)
        w=np.maximum(1.668-y,.112-ax);o=both_ink(o,w,q,W,mul(K,.5));o=mix(o,mul(K,.55),aaw(np.abs(np.abs(y-1.655)-.0)-.0009,q)*(ax<.108)*bk);o=mix(o,mul(K,.45),aaw(d-.0032,q));o=mix(o,Y,aaw(d,q));return mix(o,0xffe07a,aaw(np.maximum(d+.004,-(d+.0065)),q)*.8)
    jk=fab(K,trim=Y,tw=.0165,over=jacket,seed=6,folds=1.1);s.top(jk,1.296,1.752,lambda h:.47+2.4*np.maximum(0,h-1.64),.027,nu=40,nv=12,thick=.012,fold=.006,lining=fab(0x24232c,folds=.6,stitch=False),name='jacket',sdf=s.Us)
    s.on('AB',lambda:s.sheet(np.array([[s.at(.455+dx,h_,.034)[0] for dx in (-.022,.022)] for h_ in np.linspace(1.62,1.315,8)]),.004,lambda q:dict(rgb=mix(fill(len(q['v']),0xd8d6da),0x5a5862,tri(q['v']*30)<.35)),s.fig.torso,np.zeros((8,2,3))+V(0,0,-1),'metal',name='zip',inner=False,low=1))
    s.belt(fab(Y,folds=.5,stitch=True),1.250,.017,.046,.013,mat='cloth',nu=36,snug=0,W=s.fig.torso) if 0 else None
    def slv(q):
        P=q['P']-J['shoulderA'];t=P@s.hu;r=P-s.hu*t[:,None];a=np.arctan2(r@s.hb,r@s.hf);X=(a-np.pi/2)*.075;Z=t-.150;o=fill(len(t),K);w=np.maximum(1.668-q['P'][:,1],.112-np.abs(q['P'][:,0]));o=both_ink(o,w,q,W,mul(K,.5));d=np.abs(np.hypot(X,Z)-.037)-.0042;d=np.minimum(d,bolt(X,-Z,.034,.027));return mix(mix(o,mul(K,.45),aaw(d-.0024,q)),Y,aaw(d,q))
    s.sleeve(fab(slv,folds=1.2,stitch=False,dirs=(.95,.3),seed=5),-.040,.350,puff=([-.03,.03,.15,.28,.35],[.002,.008,.020,.036,.040]),nu=22,fold=1.15,open_=False)
    s.ring(fab(Y,folds=.5,trim=mul(Y,.86),tw=.006,seed=2),.300,.372,.054,.014,flare=.004,nu=20,name='cuffturn',inner=True);s.ring(fab(K2,folds=.4),.366,.392,.040,.010,nu=18,name='cuffin')
    s.hood(fab(K,trim=Y,tw=.013,folds=.7,seed=8,over=lambda q,o:both_ink(o,np.minimum(np.abs(q['P'][:,0]+.010)-.0065,np.abs(q['P'][:,0]-.012)-.0045)+9*(q['P'][:,2]<.10),q,Y,mul(K,.5))),fab(Y,folds=.5,seed=9,stitch=False))
    # ---- the pendant
    s.tube(curve([s.at(a,h_,.0045)[0] for a,h_ in ((-.62,1.755),(-.50,1.70),(-.25,1.640),(0,1.612),(.25,1.640),(.50,1.70),(.62,1.755))],22),.0032,steel(Y,0xffe48a,.001,wear=0),s.fig.torso,5,'metal',name='chain',low=2)
    def boltp(p,n,k,W): x=norm(np.cross(V(0,1,0),n));q=np.array([(.16,1.),(-.42,-.06),(-.06,-.02),(-.30,-1.),(.44,.20),(.06,.14),(.46,1.),(.16,1.)])*k;P=[np.array([p+x*a*w+V(0,b*w,0)+n*z for a,b in q]) for w,z in ((.05,-.003),(.94,-.004),(1.,.0),(.94,.004),(.05,.003))];s.surf(np.array(P),steel(0xf6d050,0xfff0b0,.0015,wear=0),W,p,'metal',wrap=True,name='bolt',low=2,N=None)
    p,D=s.at(0,1.600,.010);boltp(p+V(0,-.030,-.002),V(0,0,-1.),.034,s.w1(chest=1))
    # ---- belts, pouches, cloth on the hip
    s.belt(0x35323d,1.262,.020,.036);s.buckle(steel(0xd8b85a,0xfff0b0,.006,wear=.2),.026,.021,1.262,-.05);s.belt(0x35323d,1.205,.0165,.046,tilt=-.030,n=3,nu=36)
    for a in (.42,.62): p=s.rim(a,1.205-.03*math.sin(a),.026);s.solid_box(p,(.011,.021,.008),rot(0,-a,0),fab(Y,folds=0,stitch=False),s.hipw(1.2),'cloth',low=1)
    s.both('cord','hips',s.rim(.52,1.175,.034));boltp(s.rim(.52,1.110,.040),norm(V(.5,0,-.86)),.044,s.w1(cordA=1));s.tube(curve([s.rim(.52,1.190,.036),s.rim(.52,1.165,.044),s.rim(.52,1.150,.040)],4),.0038,steel(Y,0xffe48a,.001,wear=0),s.w1(cordA=1),5,'metal',name='ringlet',low=1)
    lg=s.w1(legA=.75,hips=.25);s.pouch(1.32,1.115,.044,.060,.028,0xe0a81c,trim=0x2b2932,out=.030,stud=0x2b2932,W=lg);L=s.w1(legA=1)
    s.legring(fab(W,trim=0xbdb8c4,tw=.004,folds=.3),.905,.940,.0050,q='A',nu=20,sdf=s.Pn,name='legwhite');s.legring(fab(W,trim=0xbdb8c4,tw=.004,folds=.3),.835,.870,.0050,q='A',nu=20,sdf=s.Pn,name='legwhite');s.legring(fab(0x35323d,folds=0,stitch=True),.872,.903,.0055,q='A',nu=20,sdf=s.Pn)
    p=s.legc(np.array([.880]))[0];s.pouch(1.45,.880,.040,.062,.024,0x34313c,trim=Y,W=L,c=p+V(.150,0,-.018))
    def kc(q):
        x=(q['P'][:,0]+q['P'][:,2])*0+q['s'];y=q['Lv']-q['t'];o=fill(len(x),0xd2921c);z=np.abs(y-.045)-.034;m=z<0;k_=tri(x/.062);tr_=.034+(-.034)*0+.0;d=np.abs((y-.045)/.034-(k_*2-1)*.86)*.017-.0042;o=np.where(m[:,None],mix(fill(len(x),0x4a3218),0xf6e2a8,aaw(d,q)),o);o=mix(o,0xe9b83a,aaw(np.abs(np.hypot((x%.062)-.031,(y-.030))-.0085)-.0025,q)*m);o=mix(o,0x5a3a10,aaw(np.abs(z)-.0016,q));o=mix(o,0xb87a14,(np.abs(np.sin((x+y)*52))<.10)*(z>0));w=np.abs(y-.105-.6*x)-.004;return mix(o,0xf6d468,aaw(w,q)*(z>.006))
    s.skirt(fab(kc,trim=Y,tw=.008,folds=.8,seed=3),1.238,lambda a:.800-.10*ss(-.4,-1.35,a)+.05*ss(-1.5,-2.35,a),-2.35,-.36,.46,.036,.014,7.,nu=22,nv=10,fringe=(Y,.040),lining=fab(0x8a5c14,folds=.4),W=s.hang('hips','flapB',1.225,1.12))
    # ---- wrists
    s.ring(0x2f2d3a,.700,.795,.0075,.005,name='glovecuff')
    for t in (.712,.752): s.ring(fab(Y,folds=0,trim=mul(Y,.8),tw=.003),t,t+.017,.0150,.007,name='wristband')
    s.on('B',lambda:s.ring(fab(Y,folds=0),.782,.800,.0130,.007,q=None)) if 0 else None
    return s
def anselm():
    """ANSÈLM, kenbwazè: indigo robe burning into spirit fire at every hem, prayer beads, drum rope, paper charms, long wild hair in a carved comb"""
    N=0x322a46;N2=0x231d31;L=0xa98bdc;L2=0xcdb8f2;S_=0x8f8a9c;SK=0xcfa68d;PAPER=0xe9dfcb;WOOD=0xa98a72
    def marks(x,y,z,col,A):
        for i in range(3): col=mix(col,0x4a3560,A(stroke(-x,y,[(.052+.0055*i,-.020-.002*i),(.049+.0055*i,-.032-.002*i),(.051+.0055*i,-.042-.001*i)],.0013,.0003)))
        return col
    s=Suit(SK,hair=0x2a2140,iris=0x8c78c8,browc=0x1f1830,vis=dict(eh=(.0076,.0058),ew=.0212,tilt=.0050,inner=-.0030,iris=.0084,brow=(.0125,.0145,.0420,.0275,.0680,.0245),browh=.0066,jaw=.0735,chin=.0185,frown=-.0008,mouth=(-.0700,.0205),nose=(.0088,.0108),bridge=.0078,lash=.0036,wing=.0060),face=dict(marks=marks,wrinkle=.25),sw=.216,bulk=.94,arm=.92,leg=1.,head=1.14,muscle=.8)
    c=s.hc;J=s.J;rs=np.random.RandomState(7)
    # ---- hair
    hp_=s.hairp(hi=2.3,spec=.44);KN=s.hd(0,.138,.050);s.hairset(s.hd(0,-.015,.085),s.hd(0,-.36,.150),KN);s.crown((0,.132,.052),18,s.hairp(rows=18,hi=2.2),.014,.006)
    s.fall(12,1.05,.35,.98,.0440,hp_,.50,.030,.060,.022,1);s.fall(12,1.30,.60,.72,.0430,hp_,.62,.040,.080,.026,2,out=1.05);s.fall(12,1.70,.85,.44,.0410,hp_,.75,.050,.070,.018,3,out=1.10,seg=9,flat=.5);s.fall(12,2.05,1.00,.20,.0390,hp_,.62,.020,.050,.008,4,out=1.12,seg=8,flat=.6);s.fall(9,1.95,1.15,.105,.0340,hp_,.55,.010,.048,.004,5,out=1.15,seg=7,flat=.6)
    tw=lambda P:(lambda a:(1-a)[:,None]*s.w1(head=1)+a[:,None]*s.w1(hair2=1))(ss(.02,.09,np.linalg.norm(P-KN,axis=1)))
    bun=KN+V(0,.062,.004);s.tube([bun+V(0,y,0) for y in (-.062,-.048,-.020,.012,.038,.054,.060)],[.036,.047,.062,.064,.050,.026,.004],s.hairp(rows=7,hi=2.2),s.w1(hair2=1),13,'hair',name='bun',up=(1,0,0),dens=1.1)
    for i in range(9): # flicks that escape from the bun
        a=i/9*2*np.pi+.35;d=V(math.sin(a),0,math.cos(a));l=(.120,.165,.140)[i%3];y=(.0,.030,-.012)[i%3];s.clump([KN+d*.012+V(0,.004,0),KN+d*l*.42+V(0,.018+y,0),KN+d*l*.78+V(0,.006+y,0),KN+d*l*1.05+V(0,.030+y,0)],.0230,hp_,tw,7,6,.5,up=np.cross(d,V(0,1,.1)),key='knot',i=i,m=3,prof=([0,.1,.4,.75,1],[.7,1.,1.1,.75,.04]))
    fw=s.frontw()
    # bangs: they cover his right eye
    for i,(x,x1,y1,z1,r) in enumerate(((.020,.058,-.034,-.118,.0230),(.004,.036,-.036,-.128,.0220),(.034,.076,-.050,-.098,.0220),(.050,.092,-.082,-.070,.0200),(-.012,.010,-.012,-.130,.0165),(-.028,-.052,.012,-.116,.0165),(-.044,-.080,-.040,-.084,.0190),(-.058,-.094,-.090,-.058,.0180),(.062,.104,-.125,-.045,.0170),(-.066,-.104,-.135,-.036,.0165))): s.clump([s.hd(x*.5,.112,-.030),s.hd(x,.108,-.076),s.hd((x+x1)/2+.004*np.sign(x),(.080+y1)/2+.028,z1-.008),s.hd(x1,y1+.018,z1),s.hd(x1*.93,y1-.014,z1+.006)],r,hp_,fw,9,6,.40,up=(1,0,-.1*np.sign(x)),key='bang',i=i,m=4)
    def comb(q): x,v=q['u']*14,q['v'];o=fill(len(v),WOOD);o=mix(o,mul(WOOD,.45),(np.abs(np.hypot((x%1)-.5,(v-.5)*1.5)-.30)<.09)|(np.abs(v-.5)>.36)&(np.abs(v-.5)<.42));return dict(rgb=o)
    n_=norm(V(0,1,.12));e1=norm(np.cross(n_,V(1,0,0)));e2=np.cross(n_,e1);P=np.array([[KN+n_*(o-.012+(.012*max(0,math.cos(x)) if o>0 else 0))+(e1*math.cos(x)-e2*math.sin(x))*r_*1. for x in np.linspace(0,2*np.pi,19)] for o,r_ in ((.026,.0500),(.012,.0505),(-.006,.0500))]);s.sheet(P,.006,comb,s.w1(head=.6,hair2=.4),P-KN,'leather',name='comb',wrap=True,inner=False,dens=1.2)
    bd=lambda q:dict(rgb=lerpc(q,mul(L,.85),L2,tri(q['v']+.2)),spec=.9)
    for sg,l in ((1,.36),(-1,.24)): # ribbons with a bead and a tassel
        p=KN+V(sg*.026,-.010,.050);W=s.hairw();q=[p,p+V(sg*.020,-l*.35,.055),p+V(sg*.030,-l*.8,.085),p+V(sg*.032,-l,.088)];s.clump(q,.0095,fab(L2,folds=0,stitch=False),W,8,4,.25,up=(1,0,0),key='ribbon',i=0,m=1,prof=([0,1],[1,1]),low=2)
        for k in range(2 if sg>0 else 1): s.tube([q[-1]-V(0,.020*t+.032*k,0) for t in (-.9,-.55,0,.55,.9)],[.005,.0135,.0165,.0135,.005],bd,W,8,name='bead',low=2)
        s.tassel(q[-1]-V(0,.022+.032*(1 if sg>0 else 0),0),L2,W,.075,.012,WOOD)
    s.both('ear','head',s.hd(.098,-.034,.004));e0=s.hd(.101,-.060,.002)
    def charm(q):
        o=fill(len(q['u']),PAPER);b,e=ghost(q,0,q['Lv']*.52,q['Lv']*.24,0,0);o=mix(o,0x7a5cae,aaw(b,q));o=mix(o,0x2a1c40,aaw(e,q));return dict(rgb=mix(o,0xc9b48c,aaw(q['e']-.0022,q)))
    def er(): s.plaque(e0+V(0,-.036,0),V(.35,0,-1),.0150,.0360,charm,s.w1(earA=1),thick=.003,mat='cloth',bw=.002,rise=.0,low=2);s.tube([e0+V(0,.020,0),e0+V(0,-.002,0)],.0022,steel(WOOD,wear=0),s.w1(earA=1),5,'metal',name='wire',low=1)
    s.on('AB',er)
    # ---- skin, hands, feet, legs
    s.arms(t0=.40);s.mitts(0x24202e);s.throat(1.74);s.handwrap(0xddd6dc,.690,.735,.7,off=.0105);s.ring(fab(0x24202e,folds=.6),.735,.795,.0080,.005)
    s.legwrap(fab(0x2b2536,folds=.8,stitch=False,dirs=(1.,.1)),.13,.46,.0070)
    def lil(q): return dict(rgb=mix(fill(len(q['v']),L2),mul(L2,.62),tri(q['v']+.5)<.25))
    s.legring(lil,.352,.376,.0125,.005);s.legring(lil,.232,.254,.0125,.005)
    a=np.linspace(-2.2,2.2,13)
    def cr():
        for sg in (1,-1): P=[];ys=.244+.120*(.5+.5*sg*np.linspace(-1,1,13)*1.);C_=s.legc(ys);D=np.stack([np.sin(a),0*a,-np.cos(a)],-1);R=cast(s.Lg,C_,D,.2,.0115);s.sheet(np.stack([R+V(0,.010,0),R,R-V(0,.010,0)]),.004,lil,s.w1(kneeA=1),np.repeat(D[None],3,0),name='crossband',inner=False,low=2)
    s.on('AB',cr)
    s.boot(0x2b2637,0x5b4b7c,top=.185,cuff=0x2f293d);s.pants(0x2b2637,.395,1.25,seed=4)
    s.lplate(1.15,g([0,1],[.930,.930]),g([0,1],[.745,.745]),.012,6,3,.010,fab(0x2f293d,trim=0x6a6480,tw=.012,folds=.3,mat=2),s.w1(legA=1),q='B',c=.35,sdf=s.Pn,name='toolroll',bw=.010,rise=.0)
    s.legring(0x2f293d,.960,.984,.0060,q='B',sdf=s.Pn,nu=20);Kn=V(-.155,.870,-.100);p0,_=s.legr([.90],np.array([.35]),.030,s.Pn);p0=p0[0,0]*[-1,1,1]
    for k in (-.024,.012): # two iron pegs in loops
        p=p0+V(k,.0,.004*(k>0));st=steel(0x8d889b,0xd8d3e4,.002,wear=0);WL=s.w1(legB=1);s.tube([p+V(0,y,0) for y in (.045,.0,-.055,-.085)],[.004,.0055,.0105,.001],st,WL,4,'metal',name='peg',low=2,up=(1,0,0));s.tube([p+V(0,.058,0)+V(math.cos(x)*.012,math.sin(x)*.012,0) for x in np.linspace(0,2*np.pi,9)],.0032,st,WL,5,'metal',name='pegring',low=1)
    # ---- under robe crossed on the chest, silver edges
    def under(q):
        P=q['P'];x,y=P[:,0],P[:,1];o=fill(len(x),N2);fr=P[:,2]<.0
        for sg,k in ((1,.0),(-1,.03)):
            d=np.abs((x*sg+.040)-(y-1.44)*.62)-.0165;on=fr&(y>1.27)&((sg>0)|(x*1>-.5));o=mix(o,mul(N2,.5),aaw(d-.003,q)*on);o=mix(o,0x5a5470 if sg<0 else 0x413a55,aaw(d,q)*on);o=mix(o,S_,aaw(np.abs(d+.004)-.0014,q)*on)
        return o
    s.top(fab(under,folds=.6,stitch=False,seed=2),1.20,1.765,None,.010,nu=36,nv=11,inner=False);s.collar(fab(N2,trim=0x3c3550,tw=.006),h=.070,r=.074,open_=.10,y=1.785,flare=-.006,thick=.006)
    # ---- the robe: jacket, burning sleeves, high winged collar
    s.top(fab(N,trim=S_,tw=.011,folds=1.,seed=5,line=mul(N,.6)),1.292,1.752,lambda h:.36+.9*np.maximum(0,1.50-h)+2.0*np.maximum(0,h-1.60),.026,nu=38,nv=12,thick=.010,lining=fab(mul(L,.55),folds=.5),sdf=s.Us,fold=.007,name='robe')
    fs=flames(N,L,L2,.50,seed=2);s.bigsleeve(fab(fs,trim=L2,tw=.008,folds=.8,seed=7,ends=True,dirs=(.9,.3)),-.045,.545,.092,.150,1.9,.62,lining=fab(mul(L,.62),folds=.6),nu=26,nv=12,point=.11,fold=.012)
    U=np.linspace(-1,1,25);th_=np.pi+U*(np.pi-.52);k=np.abs(U);cx,cz=np.sin(th_),-np.cos(th_);P=[]
    for v in np.linspace(0,1,7): r=.096+.012*(k>2)+v*(.040+.045*k**3);yy=1.775+.012*(1-k**2)-.050*k**3+v*(.120-.045*k**2+.040*k**6);P.append(np.stack([cx*r*1.10,yy,.028+cz*r*(1.02-.08*v)],1))
    s.sheet(np.array(P)[::-1],.010,fab(N,trim=0x6f58a6,tw=.012,folds=.3,seed=9),s.w1(chest=.85,neck=.15),np.array(P)[::-1]-V(0,1.80,.03),name='wingcollar',lining=fab(0x7a62b4,trim=mul(L,.9),tw=.010,folds=.5,seed=3),ldens=.9)
    # ---- beads and the captive spirit
    B=[s.at(a,h_,.050)[0] for a,h_ in ((2.25,1.775),(1.75,1.745),(1.15,1.735),(.78,1.700),(.48,1.655),(.18,1.622),(-.12,1.608),(-.40,1.612))];cv=curve(B,60);L_=np.hstack([0,np.cumsum(np.linalg.norm(np.diff(cv,axis=0),axis=1))]);n=int(L_[-1]/.040);W=s.w1(chest=.8,clavA=.2)
    for i in range(n+1):
        t=i/n*L_[-1];p=np.array([I2(t,L_,cv[:,j]) for j in range(3)]);r=.0205;s.shared('pearl',i,2,lambda **q:s.tube([p+V(0,r*y,0) for y in (-.92,-.7,-.25,.25,.7,.92)],[r*.38,r*.72,r*.97,r*.97,r*.72,r*.38],lambda q_:dict(rgb=lerpc(q_,mul(L,.40),mul(L2,.60),q_['v']),mat=np.full(len(q_['v']),5)),W,9,'leather',caps=(.3,.3),name='pearl',low=3,**q))
    p,_=s.at(-.44,1.560,.046);n_=norm(V(-.35,0,-1))
    def fl(q): z=q['v'];o=lerpc(q,mul(L2,.66),mul(L,.46),ss(.2,.95,z));x=(q['u']*2*np.pi);e=(np.abs(np.abs(np.arctan2(np.sin(x-ph),np.cos(x-ph)))-.42)<.20)&(np.abs(z-.56)<.055);return dict(rgb=mix(o,0x2a1c40,e),mat=np.where(e,1,5))
    up=norm(np.cross(n_,V(0,1,0)));ph=0.;s.tube([p+V(x,y,0) for x,y in ((0,-.040),(0,-.028),(.0,-.004),(.004,.018),(.000,.034),(-.008,.050),(-.004,.066))],[.006,.024,.0315,.026,.0165,.010,.002],fl,s.w1(chest=1),12,name='spirit',up=n_,flat=.8,low=3)
    for dx in (-.008,.010): s.tassel(p+V(dx,-.046-.012*(dx>0),-.002),L,s.w1(chest=1),.060,.0095,WOOD,low=2)
    for sg in (1,-1): # rope loops on the shoulders
        W=s.fig.torso;R=[s.at(sg*a,h_,.040,s.Us)[0] for a,h_ in ((.55,1.700),(.85,1.712),(1.15,1.690),(1.42,1.655),(1.62,1.650),(1.95,1.660),(2.35,1.690),(2.70,1.700))];s.rope(R,.0090,L,lambda P,sg=sg:W(P)*.5+.5*s.fig.armw('A' if sg>0 else 'B')(P),30,name='epaulette',low=2)
    # ---- waist: grey sash, lilac rope, ring, tassels, charms
    s.obi(fab(0x4a4458,folds=1.2,stitch=False,dirs=(1.,.1),seed=3),1.283,.030,.030,thick=.010)
    s.ropebelt(L,1.292,.0150,.036,2,wob=.003,dy=.034,W=s.hipw(1.29));q=V(-.012,1.282,-(s.rz+.040));s.knot(q,(0,0,-1),.0135,L,s.hipw(1.28),1.30)
    s.place['cordA']=('hips',q+V(0,-.03,-.01));Rg=q+V(0,-.108,-.016);W=s.w1(cordA=1);s.tube([Rg+V(math.cos(x)*.034,math.sin(x)*.034,0) for x in np.linspace(0,2*np.pi,17)],.0095,fab(WOOD,folds=0,stitch=False,over=lambda q_,o:mix(o,mul(WOOD,.55),tri(q_['v']*8)<.14)),W,7,name='ring',low=2,up=(0,0,-1));s.rope([q+V(.006,-.02,-.006),q+V(.002,-.055,-.018),Rg+V(0,.026,.010)],.0100,L,W,8,up=(0,0,-1),low=2);s.cordtail(Rg+V(.012,-.030,-.006),(0,0,-1),.050,.0095,L,'cordA',.004,WOOD,.110,L2);s.cordtail(Rg+V(-.012,-.030,-.004),(0,0,-1),.085,.0095,L,'cordA',-.012,WOOD,.110,L2)
    # ---- skirts of the robe: short peplum, long burning tails, the back panel with the spirit
    s.tailbone(1.225);lin=fab(mul(L,.60),folds=.5)
    f1=lambda sd,at=.52:fab(flames(N,L,L2,at,k=.8,seed=sd),trim=mul(L,.85),tw=.007,folds=.9,seed=sd,line=None)
    for a0,a1,y0,sd,o_ in ((.52,2.30,lambda a:.560-.12*np.exp(-((a-.95)/.30)**2),3,.012),(-2.30,-.95,lambda a:.560-.13*np.exp(-((a+1.45)/.30)**2),6,.012)): s.skirt(f1(sd),1.262,y0,a0,a1,.66,o_,.026,10,nu=20,nv=12,lining=lin,seed=sd)
    s.skirt(f1(9,.55),1.258,lambda a:.500-.10*np.exp(-((a-.20)/.20)**2),-.10,.62,.52,.020,.014,8,nu=10,nv=12,lining=lin,W=s.hangw(.3,1.25),name='frontflap')
    def bk(q): o=fill(len(q['v']),N);o=flames(N,mul(L,.62),mul(L,.8),.62,k=.8,seed=11,swirl=False)(q);b,e=ghost(q,0,q['Lv']*.50,.125,0,0);o=mix(o,L2,aaw(b,q)*1.);o=lerpc(q,L,L2,ss(.3,.6,q['v']))*aaw(b,q)[:,None]+o*(1-aaw(b,q))[:,None];return mix(o,0x2b2140,aaw(e,q))
    s.panel(fab(bk,trim=0x7a62b4,tw=.011,folds=.5,line=mul(N,.6)),np.pi,.135,1.262,.545,.030,.16,.150,lining=lin,taper=.55,nu=14,nv=14)
    s.skirt(fab(N2,trim=0x4c4266,tw=.010,folds=.8,seed=12),1.268,lambda a:.985-.06*np.cos(a*6),.62,2*np.pi-.75,.34,.030,.012,9,nu=30,nv=6,lining=fab(N2),name='peplum')
    for a,y,l in ((.80,1.130,.062),(-.62,1.135,.062),(1.45,.960,.056),(-1.50,.960,.054),(2.35,1.120,.058)):
        p=s.rim(a,y,.034+.17*.34*(1.262-y)/.5+.012);n_=norm(V(math.sin(a),.10,-math.cos(a)));W=s.hangw(a,1.25);s.plaque(p,n_,.030,l,charm,W,thick=.004,mat='cloth',bw=.003,rise=0.,bend=.004,low=2);s.tube([p+V(0,l-.006,0)+n_*.006,p+V(0,l+.022,0)+n_*.004,p+V(0,l+.036,0)-n_*.004],.0042,rope_paint(WOOD),W,5,name='charmcord',low=1)
    return s
def yana():
    """YANA, fi Manman Dlo: gold antlers of the sea dragon, white scale silk, a sea-green cloak on one shoulder, long wavy hair"""
    WH=0xeef0f6;SC=0x97a8c8;BL=0x2743ae;GR=0x1f8076;TE=0x1fb5a8;NV=0x27305c;G=0xe2b650;SK=0x7f4d2e;ROPE=0xd9ba7c
    s=Suit(SK,hair=0x1e1a26,iris=0xe8a826,vis=dict(eh=(.0102,.0064),ew=.0232,tilt=.0070,inner=-.0040,brow=(.0140,.0190,.0430,.0335,.0690,.0265),browh=.0058,lash=.0054,wing=.0090,jaw=.0670,chin=.0150,mouth=(-.0690,.0195),nose=(.0090,.0112),lips=(.0030,.0040),frown=-.0010),face=dict(lip=0x5c2834,wrinkle=0.),fem=True,head=1.13,leg=1.02)
    c=s.hc;J=s.J;hp_=s.hairp(hi=3.0,spec=.46);gold=steel(G,0xffe9a8,.0035,wear=0);sc=scales(WH,SC,.034,.0012,fill_=0xd3dbea);gf=lambda col,**k:fab(col,trim=G,tw=.010,**k)
    # ---- hair: swept up, a braid around the back of the head, a long wavy tail that falls on her right
    KN=s.hd(.020,.128,.082);s.hairset(KN+V(.03,-.02,.03),KN+V(.10,-.42,.06));s.crown((.02,.118,.080),20,s.hairp(rows=20,hi=2.3),.011,.006)
    s.tail(KN,(.55,.55,.55),20,1.02,.0360,hp_,.70,(.17,-.15,.14),1.0,.055,.035,3,seg=16,flat=.6,vary=.22,pts=10);s.tail(KN+V(.02,-.03,.01),(.45,-.1,.9),12,.80,.0350,hp_,.60,(.14,-.3,.10),1.1,.055,.03,8,seg=13,flat=.6)
    s.tail(KN+V(0,.012,-.005),(.0,1.,.15),9,.150,.0360,hp_,1.6,(0,-.1,.2),1.5,.012,.03,5,seg=7,flat=.6,W=s.w1(head=.7,hair0=.3),pts=6,key='top')
    a=np.linspace(-1.75,1.75,15);bq=[s.hc+(V(0,.018,.018)+V(math.sin(x)*.112,.022*math.cos(x)+.030,math.cos(x)*.124))*s.hh for x in a];s.braid(bq,.0165,hp_,s.w1(head=1),nu=6,taper=0,tail=0) if 0 else s.rope(bq,.0165,s.hair,s.w1(head=1),30,name='braid',nu=6,twist=16.)
    fw=s.frontw()
    for i,(x,ln,sw,r) in enumerate(((-.052,.235,-.050,.0120),(-.030,.120,-.052,.0125),(.030,.120,.052,.0125),(.054,.215,.044,.0120),(.064,.150,.030,.0100),(-.066,.160,-.026,.0100))):
        g_=1 if x>0 else -1;p=s.hd(x*.45,.094,-.066);s.clump([p+V(0,.010,.03),p,p+V(sw*.55,-.018,-.026),p+V(sw,-ln*.40,-.030),p+V(sw*1.05+g_*.016,-ln*.62,-.024),p+V(sw*1.05-g_*.004,-ln*.82,-.022),p+V(sw*1.05+g_*.016,-ln,-.018)],r,hp_,fw,13,6,.55,up=(1,0,0),key='lock',i=i,m=3)
    # ---- gold: circlet, antlers, pins, hoops
    def circ(q): x=q['P'][:,0];return steel(G,0xffe9a8,.0035,wear=0)(q)
    pk=lambda a:.012+.012*np.abs(np.cos(a*7))**3+.022*np.exp(-(a/.16)**2);aa_=np.linspace(-1.25,1.25,33);O=np.stack([0*aa_,.074+.016*np.cos(aa_*1.2),0*aa_+.012],-1);Dd=np.stack([np.sin(aa_),0*aa_,-np.cos(aa_)],-1);B0=cast(s.vis.H,O,Dd,.24,.017,.002)*s.hh+c;P=np.stack([B0+V(0,1,0)*pk(aa_)[:,None]*1.0+V(0,0,.004),B0+V(0,.006,-.001),B0-V(0,.010,0)]);s.sheet(P,.005,gold,s.w1(head=1),np.repeat(Dd[None],3,0),'metal',name='circlet',inner=False,dens=1.3)
    s.plaque(B0[16]+V(0,.006,-.005),(0,.1,-1),.009,.014,steel(TE,0xaef6ec,.003,wear=0),s.w1(head=1),thick=.006,low=1)
    def horn():
        b=s.hd(.062,.098,-.012);W=s.w1(head=1);pt=lambda q:dict(rgb=mix(lerpc(q,mul(G,.62),0xffe4a0,ss(0,.8,q['v'])),mul(G,.55),(tri(q['v']*7)<.16)*(q['v']<.6)),spec=.6)
        s.tube(curve([b,b+V(.024,.050,.010),b+V(.030,.105,.012),b+V(.012,.150,.002),b+V(.018,.200,-.006)],11),np.array([.0175,.0170,.0155,.0140,.0128,.0118,.0108,.0092,.0072,.0050,.0026,.0008])[:12],pt,W,8,'metal',name='horn',flat=.8,low=3)
        for t,d,l in ((V(.029,.078,.012),V(.55,.80,-.1),.056),(V(.016,.142,.004),V(-.55,.80,0),.036),(V(.022,.036,.008),V(.80,.30,-.30),.030)): p=b+t;d=norm(d);s.tube([p,p+d*l*.5+V(0,.004,0),p+d*l+V(0,.012,0)],[.0095,.0066,.0006],pt,W,6,'metal',name='tine',low=2)
    s.on('AB',horn);s.earrings('hoop',G,.030,.0052)
    def pin():
        e=s.hd(.108,.006,.030);W=s.w1(head=1);s.tube([e+V(-.03,.012,.018),e+V(.010,.0,.0),e+V(.050,-.012,-.018)],.0052,gold,W,6,'metal',caps=(.8,.8),name='pin',low=2);t=e+V(.046,-.014,-.016);s.dome(t+V(0,.003,-.002),(0,0,-1),.010,.006,steel(TE,0xaef6ec,.002,wear=0),W,nu=7);s.tube([t,t+V(0,-.018,0)],.0022,gold,s.w1(earA=1),5,'metal',low=1);s.tassel(t+V(0,-.018,0),TE,s.w1(earA=1),.070,.0100,G)
    s.on('AB',pin)
    # ---- skin, feet, legs
    s.arms(t1=.60);s.legwrap(0xf0ecec,.24,.46,.0060)
    def bt(q,o): P=q['P'];x=np.abs(P[:,0]-J['ankleA'][0]);d=np.abs(np.abs(x-.010)-.0)-.0045;d=d+9*((P[:,2]>.0)|(P[:,1]<.10));o=mix(o,mul(NV,.5),aaw(d-.002,q));o=mix(o,G,aaw(d,q));f=scales(NV,G,.030,.0011);return np.where(((P[:,1]>.215)&(P[:,2]<.02)&(x>.018))[:,None],f(q,o),o)
    s.boot(NV,G,top=.300,over=bt,off=.0105);s.legring(fab(G,folds=0,trim=mul(G,1.2),tw=.003),.140,.156,.0190,.005);s.pants(NV,.415,1.05,seed=3);s.legring(fab(NV,trim=mul(NV,1.5),tw=.004,folds=.4),.405,.440,.0130,.008)
    # ---- silk top with a stand collar, closed on the slant
    def silk(q): return sc(q)
    s.top(fab(silk,folds=.8,stitch=False,line=None,seed=4),1.24,1.768,None,.0120,nu=38,nv=13,inner=False,fold=.0025);s.collar(fab(WH,trim=G,tw=.007,folds=0),h=.074,r=.072,open_=.16,flare=-.008,thick=.007);s.collar(fab(NV,folds=0,stitch=False),h=.088,r=.0655,open_=.02,flare=-.008,thick=.004,name='neckline')
    cl=[(-.02,1.752),(.22,1.700),(.55,1.655),(.95,1.628),(1.42,1.600)];s.strip(cl,.0130,fab(BL,trim=G,tw=.0055,folds=0),.0175,.006)
    for a_,h_ in ((.06,1.738),(.62,1.650)): p,D=s.at(a_,h_,.028);s.tube([p+V(x,.004*math.sin(x*200),0) for x in (-.017,-.010,0,.010,.017)],[.003,.0065,.0085,.0065,.003],gold,s.fig.torso,6,'metal',name='toggle',low=1)
    s.on('AB',lambda:s.sheet((lambda P:P)(np.array([[s.J['shoulderA']+s.hu*(-.030+.012*v)+(s.hf*math.cos(x)+s.hb*math.sin(x))*(.083+.004*v) for x in np.linspace(0,2*np.pi,19)] for v in (0,.5,1)])),.006,fab(NV,trim=G,tw=.004,folds=0),s.fig.torso,np.array([[(s.hf*math.cos(x)+s.hb*math.sin(x)) for x in np.linspace(0,2*np.pi,19)]]*3),name='armhole',wrap=True,inner=False,low=2)) if 0 else None
    # ---- waist
    s.obi(fab(BL,trim=mul(BL,.62),tw=.014,folds=.7,dirs=(1.,.1)),1.322,.050,.018,thick=.011);s.obi(fab(BL,trim=G,tw=.006,folds=.4),1.262,.018,.030,thick=.009,bulge=.002)
    s.ropebelt(ROPE,1.318,.0135,.0,1) if 0 else None
    a=np.linspace(-np.pi,np.pi,49);RP=np.array([s.tor(np.array([x]),np.array([1.318+.004*math.sin(x*3)]),.044)[0][0] for x in a]);RP[-1]=RP[0];s.rope(RP,.0135,ROPE,s.hipw(1.31),raw=True,name='ropebelt')
    q,D=s.at(-.10,1.318,.056);s.knot(q,(0,0,-1),.0130,ROPE,s.hipw(1.31),1.45)
    s.place['cordA']=('hips',q+V(0,-.03,-.01));s.cordtail(q+V(.012,-.030,-.012),(0,0,-1),.150,.0105,ROPE,'cordA',.010,G,.120,TE);s.cordtail(q+V(-.034,-.026,-.010),(0,0,-1),.185,.0105,ROPE,'cordA',-.012,G,.120,TE);s.solid_box(q+V(.014,-.110,-.016),(.017,.017,.010),rot(0,0,math.pi/4),steel(G,0xffe9a8,.004,wear=0),s.w1(cordA=1),low=2)
    # ---- the skirts, from the inside out
    s.tailbone(1.235);wl=fab(0xd6dae6,folds=.6)
    pt_=lambda c_,k,w:(lambda a:k*np.clip(1-np.abs((a-c_)/w),0,1))
    s.skirt(fab(WH,folds=1.,stitch=False,seed=9,trim=0xd0d6e4,tw=.004),1.240,lambda a:.700-pt_(1.75,.180,.55)(a)-pt_(2.75,.10,.40)(a),.85,3.05,.52,.004,.022,8,nu=20,nv=10,lining=wl)
    def bw(q): # blue silk with a gold wave near the hem
        x,y=q['s'],q['Lv']-q['t'];o=fill(len(x),BL);d=np.full(len(x),9.)
        for k,(cx,cy,r) in enumerate(((.05,.055,.026),(.115,.045,.022),(.17,.060,.026),(.23,.045,.022))): dx,dy=x-cx,y-cy;rr=np.hypot(dx,dy);t=np.arctan2(dy,dx)/(2*np.pi);d=np.minimum(d,np.where(rr<r,np.abs(((rr/r*1.6-t)%1)-.5)*r/1.6-.0,np.abs(rr-r)))
        return mix(o,mul(G,.9),aaw(d-.0010,q)*(y<.100))
    for a0,a1,l in ((.42,1.15,.10),(1.55,2.20,.08),(-3.05,-2.35,.09),(-.80,-.40,.05)): s.skirt(gf(bw,folds=.6,seed=int(a0*10)),1.246,lambda a,a0=a0,a1=a1,l=l:.790-l*np.clip((a-a0)/(a1-a0) if a0>0 else (a1-a)/(a1-a0),0,1),a0,a1,.50,.012,.008,8,nu=8,nv=10,lining=fab(mul(BL,.6),folds=.4),name='bluepanel')
    # sea-green layer on her left
    def gw(q): x,y=q['s'],q['Lv']-q['t'];o=fill(len(x),GR);dx,dy=x-.13,y-.085;r=np.hypot(dx,dy);t=np.arctan2(dy,dx)/(2*np.pi);d=np.where(r<.042,np.abs(((r/.024-t)%1)-.5)*.024-.0045,9.);return mix(o,G,aaw(d,q))
    s.skirt(gf(gw,folds=.9,seed=5),1.244,lambda a:.730-pt_(-1.35,.170,.45)(a),-2.30,-.45,.60,.016,.020,8,nu=20,nv=11,lining=fab(mul(GR,.62),folds=.6))
    s.skirt(gf(sc,folds=.6,seed=2),1.250,lambda a:.650-.090*np.clip((a+.30)/.80,0,1)+.0,-.28,.46,.46,.022,.007,8,nu=9,nv=12,lining=wl,W=s.hangw(.2,1.245),name='frontscale')
    s.panel(gf(sc,folds=.6,seed=7),np.pi,.105,1.246,.690,.022,.12,.045,lining=wl,taper=.45,nu=10,nv=12)
    s.skirt(gf(sc,folds=.7,seed=8),1.256,lambda a:1.075-.230*ss(.30,1.30,a)+.06*ss(1.9,2.7,a),.22,2.75,.40,.030,.010,7,nu=20,nv=8,lining=wl,name='hipscale');s.skirt(gf(BL,folds=.7,seed=6),1.254,lambda a:1.040-.10*ss(-.4,-1.2,a),-2.75,-.36,.38,.030,.010,7,nu=18,nv=7,lining=fab(mul(BL,.6)),name='hipblue')
    # ---- the cloak: pinned on her left shoulder, a gold sea dragon down the back
    def dragon(q):
        x,y=-q['P'][:,0]+.035,q['P'][:,1];n=len(x);o=fill(n,GR);bk=q['P'][:,2]>.03;S=curve([(p[0],p[1],0) for p in ((.150,1.235),(.190,1.190),(.185,1.120),(.130,1.060),(.090,.990),(.120,.910),(.190,.860),(.260,.850),(.300,.800))],40)[:,:2];w=np.interp(np.linspace(0,1,41),[0,.12,.45,.75,1],[.018,.026,.034,.022,.004]);d=np.full(n,9.);al=np.zeros(n);L=0;sd=np.zeros(n)
        for i in range(40):
            a_,b_=S[i],S[i+1];e=b_-a_;l=np.hypot(*e);t=np.clip(((x-a_[0])*e[0]+(y-a_[1])*e[1])/(l*l),0,1);dx,dy=x-a_[0]-e[0]*t,y-a_[1]-e[1]*t;r=np.hypot(dx,dy)-(w[i]*(1-t)+w[i+1]*t);m=r<d;d=np.where(m,r,d);al=np.where(m,L+l*t,al);sd=np.where(m,(e[0]*dy-e[1]*dx)/l,sd);L+=l
        body=aaw(d,q)*bk;gx=al/.022;gy=sd/.018;rr=np.floor(gx).astype(int);z=np.hypot((gy+.5*(rr%2))%1-.5,(gx%1)*.8)-.46;o=mix(o,G,body);o=mix(o,mul(GR,.75),aaw(np.abs(z)*.02-.0014,q)*body*(d<-.004));hd_=poly_sd(x,y,[(.165,1.225),(.128,1.262),(.086,1.258),(.060,1.240),(.088,1.232),(.066,1.216),(.100,1.212),(.130,1.196),(.180,1.200)],50);o=mix(o,G,aaw(hd_,q)*bk);o=mix(o,mul(GR,.6),aaw(np.hypot(x-.112,y-1.243)-.0045,q)*bk)
        for pts in ([(.150,1.255),(.185,1.300),(.180,1.345)],[(.165,1.245),(.215,1.280),(.225,1.325)],[(.175,1.232),(.232,1.250),(.258,1.285)],[(.080,1.225),(.050,1.200),(.056,1.160)],[(.092,1.216),(.078,1.180),(.096,1.150)]): o=mix(o,G,aaw(stroke(x,y,pts,.0058,.0008),q)*bk)
        for cx,cy,r in ((.060,.880,.032),(.250,.700,.040)): dx,dy=x-cx,y-cy;rr=np.hypot(dx,dy);t=np.arctan2(dy,dx)/(2*np.pi);o=mix(o,G,aaw(np.where(rr<r,np.abs(((rr/r*1.5-t)%1)-.5)*r/1.5-.0040,9.),q)*bk)
        return o
    s.cape(gf(dragon,folds=1.1,seed=12),lambda t:1.570-.10*ss(-.7,-1.2,t)-.83*ss(-1.30,-2.15,t)+.09*ss(-2.6,-3.4,t),1.48,1.742,.42,.022,7,out=.05,off=.028,thick=.011,lining=fab(mul(GR,.62),folds=.6),seed=2,nu=34,nv=14,c=-2.08,W=s.capew(),reach=.12)
    p,D=s.at(-.46,1.640,.048);W=s.w1(chest=1);s.tube(curve([p+V(x*.9,y*.9,-z) for x,y,z in ((.040,.018,0),(.022,.034,.004),(-.004,.030,.006),(-.012,.008,.006),(.012,-.004,.006),(.020,-.022,.006),(-.002,-.036,.004),(-.030,-.024,0),(-.040,-.004,0))],20),np.interp(np.linspace(0,1,21),[0,.12,.5,1],[.004,.0100,.0085,.0015]),gold,W,7,'metal',name='serpent',up=(0,0,-1));s.dome(p+V(.010,.016,-.006),(0,0,-1),.010,.007,steel(TE,0xaef6ec,.002,wear=0),W);s.tassel(p+V(-.004,-.036,-.004),TE,s.w1(chest=1),.120,.0130,G)
    # ---- arms: bracers of navy and gold, a band on the right arm
    s.ring(steel(G,0xffe9a8,.004,wear=0),.245,.272,.0060,.008,mat='metal',name='armband');s.ring(fab(NV,trim=G,tw=.003,folds=0),.275,.290,.0050,.006,name='armband2')
    def br(q,o): return scales(NV,G,.034,.0011,fade=lambda q_:ss(.95,.70,q_['v'])*ss(0,.12,q_['v']))(q,o)
    s.ring(fab(NV,folds=.5,trim=G,tw=.006,ends=True),.440,.725,.0085,.007,n=6,nu=16,name='bracer',flare=.004)
    s.aplate(np.pi/2,.95,lambda d:.425+.030*d,lambda d:.640-.050*d,.018,6,6,.009,fab(NV,trim=G,tw=.008,over=br,folds=0,stitch=False),s.w1(elbowA=.55,twA=.45),mat='leather',bw=.009,rise=.004,name='bracerplate')
    s.ring(steel(G,0xffe9a8,.004,wear=0),.690,.725,.0170,.008,mat='metal',name='wristband');s.mitts(fab(NV,trim=G,tw=.0045,folds=.4,mat=2));s.throat(1.74)
    return s
CAST=dict(leo=leo,anselm=anselm,yana=yana)
