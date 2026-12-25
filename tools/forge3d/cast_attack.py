from wear import *
def kairo():
    s=Wear(0x7c4728,beard='goatee',brow=1,fierce=1,iris=0x3a2214,mouth='frown',tilt=.05)
    s.pants(0x2b272d,y0=.42,loose=1.15,stripe=0xf0bc26).wraps()
    s.stand=.02;s.vest(0x2a6238,0xe8b830,gap=.070,y0=1.17,paint=lambda x:crest(s.seam(cloth(0x2a6238)(x),x),x,'butterfly',0xf0bc26,(0,1.45),.115)).strap(0x241f22,sg=-1,y=1.56)
    s.belt(0x4a3524,pouches=[(.62,1.175,.018,.050,.018,0x3f3a40),(.86,1.175,.018,.050,.018,0x3f3a40),(-1.75,1.13,.052,.056,.030,0x7a6048,True)])
    s.skirt(1.245,lambda a:.92+.10*np.cos(a*1.0-2.2),lambda u,v,x:cloth(0x2f6a3a)(x),flare=.055,a0=.35,a1=5.6,hem=(0xf0bc26,.030),out=.014,folds=.018,n=8)
    s.panel(.42,.052,1.24,.80,lambda u,v,x:trimmed(kente,0xd9a12a,.10)(u,v,x),fr=0xd9a12a,out=.022,flare=.05)
    s.panel(-.62,.085,1.235,.93,flag('jamaica'),out=.022,flare=.045)
    s.handwrap('AB',0xf0c22c).beads([V(-.105,1.76,-.075),V(-.06,1.70,-.128),V(0,1.672,-.140),V(.06,1.70,-.128),V(.105,1.76,-.075)],.0085,[0xf4ead8,0xd8a83a,0xb03a24,0xf4ead8],n=18)
    # hood lying on the back
    s.m.add(Prims().cone((-.12,1.755,.085),(.12,1.755,.085),.046,.046,k=0).ell((0,1.70,.135),(.12,.085,.05),k=.05),lambda x:mix(cloth(0x2a6238)(x),0xe8b830,(x['P'][:,1]>1.785)),s.torso)
    s.scalp(0x1f1614).locs(66,.66,.0175,0x2e201b,0xe0a830,2,wind=(.10,-.10,1.0),grav=.62,lift=.05,seed=5,front_len=.40).headband(0x1c181c).hoops(r=.022);return s
def zaria():
    s=Wear(0x8a5230,fem=True,brow=.8,iris=0x7a2a1c,mouth='smirk',shadow=0xc0281e,lip=0x9a4438,browc=0x5a1a18)
    s.tight(0x231d20,.98).wraps(0x2a2326,.14,.36,cross=True).greave(0xd8a03a,.33,.64,0x8a5a1c)
    s.crop(0xd8a03a,0x9a6a20,1.475,1.63,off=.018,paint=lambda x:mix(flat(0xe0a83c)(x),0xf6dc8a,(np.hypot(np.abs(x['P'][:,0])-.066,x['P'][:,1]-1.60)<.022)),plunge=.5)
    for sg in(-1,1): s.rope([V(sg*.085,1.63,-.085),V(sg*.10,1.72,-.05),V(sg*.095,1.755,.03),V(sg*.08,1.63,.085)],.0105,0x2a2024,w=s.torso,twist=False)
    s.belt(0x2f2624,pouches=[(-1.35,1.18,.030,.040,.022,0x4a3a34)],gold=0xd8a03a)
    f=flag('trinidad');s.skirt(1.24,lambda a:.86+.16*np.cos(a-.9),lambda u,v,x:mix(f(u*3,v*1.0,x),0xb8222a,(np.abs(u)>.62)),flare=.07,a0=-1.25,a1=1.05,hem=(0xd8a03a,.018),out=.012,folds=.012)
    s.skirt(1.235,lambda a:.60-.12*np.cos(a),lambda u,v,x:cloth(0xb8222a)(x),flare=.12,a0=1.5,a1=4.8,ragged=.05,out=.004,n=8)
    s.panel(1.55,.040,1.23,.55,lambda u,v,x:cloth(0xd2282c)(x),point=.08,flare=.09,out=.01);s.panel(-1.9,.045,1.23,.50,lambda u,v,x:cloth(0xd2282c)(x),point=.08,flare=.10,out=.01)
    s.beads([s.rim(-1.0,1.205,.02),s.rim(-.5,1.165,.03),s.rim(0,1.15,.034),s.rim(.5,1.17,.03),s.rim(.9,1.205,.02)],.013,[0xf4ecdc],'hips',9,shell=True)
    s.armband('AB',.55,.745,0xd8a03a,.014,edge=0x9a6a20,flare=.012).armband('AB',.20,.225,0xe0b040,.006)
    for q,sg in(('A',1),('B',-1)):
        it=[];S=s.J['shoulder'+q]+V(-sg*.02,.02,.0)
        for k in range(3):
            for i in range(9-k): a=lerp(-.55,1.75,i/(8-k));d=V(sg*math.cos(a)*1.0,math.sin(a)*.95+.05,.18-.12*k);it.append((S+d*.015,S+d*(.33-.075*k),.030,.009,V(.0,.15,-1)))
        L=Leaves();[L.add(*i) for i in it];L.done();cs=np.array([C(c) for c in(0xc8231f,0xe84a22,0xf6b02a,0x2a7a9a)])
        def pt(x,L=L):
            d1,d2,i,uv=L.full(x['P']);row=np.where(i<9,0,np.where(i<17,1,2));o=cs[np.where(row==0,np.where(i%4==3,3,0),row)];v=uv[:,1];o=mix(o,0xf8c838,ss(-.1,-.8,v));o=mix(o,o*.55,(np.abs(uv[:,0])<.08));o=mix(o,o*.72,(tri(v*5-np.abs(uv[:,0]))<.16)*.7);return mix(o,INK,np.clip(1-(d2-d1)/.004,0,1)*.8)
        s.m.add(L,pt,lambda P,q=q:s.W(P,**{'clav'+q:.6,'shM_'+q:.4}),soft=False,name='feather')
    s.scalp(0x8a1620,line=0x4a0c12).locs(58,.66,.0165,0xb01e2a,0xe0a83c,2,wind=(0,-.25,.62),grav=1.15,lift=.06,seed=8,front_len=.40).headband(0x9a1a24).hoops(0xe8b83c,.036,.0060);return s
def makoa():
    s=Wear(0x6e3f25,bulk=1.38,sw=.292,arm=1.42,leg=1.16,head=1.10,beard='full',brow=1.1,fierce=1,mouth='frown',iris=0x2a1a10,eh=.080)
    s.pants(0x2f2b35,y0=.40,loose=1.35,cuff=(0xc8921e,0x8a2a1c,0x2a4a6a)).wraps(y1=.42)
    s.vest(0x26436e,0x26436e,off=.026,gap=.125,y0=1.24,vee=.12,fur=0xe4d6b8,paint=lambda x:crest(s.seam(cloth(0x26436e)(x),x),x,'piton',0xe8dcc0,(0,1.50),.135)).strap(0x1f1c22,sg=1,y=1.58,off=.040)
    s.belt(0x3a2f2c,h=.036,pouches=[(.95,1.16,.022,.058,.020,0x6a5a4c),(1.22,1.16,.022,.058,.020,0x6a5a4c),(-1.05,1.10,.060,.064,.034,0x8a7058,True)])
    s.skirt(1.262,1.17,lambda u,v,x:cloth(0x5a9ad8)(x),flare=.03,out=.022,folds=.020,n=11)
    s.skirt(1.235,lambda a:.84+.06*np.cos(a*3),lambda u,v,x:cloth(0x2a2630)(x),flare=.07,a0=1.1,a1=5.2,hem=(0xb8923a,.026),out=.004,n=9)
    s.panel(.40,.062,1.22,.72,lambda u,v,x:trimmed(kente,0xd0a040,.10)(u,v,x),fr=0xd0a040,out=.016,flare=.05);s.panel(-.18,.098,1.21,.60,flag('stlucia'),fr=0xe8c860,out=.040,flare=.06)
    s.beads([V(-.13,1.79,-.09),V(-.09,1.705,-.168),V(0,1.665,-.182),V(.09,1.705,-.168),V(.13,1.79,-.09)],.021,[0xf0e2c0],n=9,shell=True)
    for q,sg in(('A',1),('B',-1)):
        u=s.u*[sg,1,1];S=s.J['shoulder'+q];E=s.J['elbow'+q];K=s.J['knuck'+q];rs=np.random.RandomState(7);T=Prims().cone(E+u*.03,K+u*.0,.100,.142,k=0).ell(K+u*.03,(.150,.122,.142),k=.03)
        for i in range(26): t=rs.rand();a=rs.rand()*6.28;d=V(math.cos(a)*u[1],-math.cos(a)*u[0],math.sin(a));T.ell(E+u*lerp(.0,.50,t)+d*lerp(.070,.124,t),r3((.062,.068,.062))*(.75+.4*rs.rand()),k=.010)
        for i in range(4): T.ell(K+u*.135+V(0,0,(i-1.5)*.066),(.046,.060,.040),k=.008)
        T.ell(K+V(-sg*.07,.0,-.125),(.054,.074,.046),k=.008)
        s.m.add(T,lava(s=12,w=.115),s.armw(q),name='lava')
    s.scalp(0x181214).locs(44,.13,.0150,0x211817,None,0,wind=(0,.1,.5),grav=.25,lift=.12,seed=3,vary=.2,front=.62).headband(0x1c1a20).hoops(r=.018)
    B=s.curlbeard(0x181214,.034);return s
def curlbeard(s,col,size=.03,long_=1.):
    L=Leaves();h=s.hs;r=np.random.RandomState(2)
    for i in range(46): a=r.uniform(-1.25,1.25);y=r.uniform(-.115,-.050)-.02*math.cos(a);p=s.hc+V(math.sin(a)*.080,y,-math.cos(a)*.085-.012)*h;L.add(p,p+V(math.sin(a)*.012,-.045*long_-.02*long_*r.rand()*math.cos(a),-.010),.017,.012,n=V(math.sin(a),0,-math.cos(a)))
    L.done();s.m.add(L,leafpaint(L,[col,mul(col,1.35)],rib=False),s.rigid('head'),fine=True);return s
Wear.curlbeard=curlbeard
def amara():
    s=Wear(0x7a4526,fem=True,brow=.9,iris=0xf0b818,lip=0x5a2a22,mouth='flat',browc=0xd8d0cc,marks=[('claw',0xf4eee4,1)],shadow=0x3a1a28)
    s.tight(0x231d22,.93).wraps(y1=.50);P0=0x5c2468;G=0xe0b450;tr=(0x4a1a58,.050,G)
    s.crop(0x241e24,None,1.40,1.665,off=.012);s.obi(0x2e1f38,1.31,.058).obi(0x8a3a88,1.275,.020,off=.036)
    body=lambda u,v,x:crest(cloth(P0)(x),x,'spiral',G,(0,.92),.15)
    s.skirt(1.28,lambda a:.26+.10*np.cos(a),body,flare=.13,a0=.55,a1=5.75,hem=tr,out=.010,folds=.024,n=10,share=.72)
    s.shell(.026,lambda P:np.maximum.reduce([np.where(P[:,2]<.03,.060+.55*np.maximum(0,P[:,1]-1.45)-np.abs(P[:,0]),-1.),1.25-P[:,1],P[:,1]-(1.62+.0*P[:,0]),np.abs(P[:,0])-.24]),lambda x:mix(cloth(P0)(x),G,1.*(((x['P'][:,2]<.03)&(np.abs(x['P'][:,0])<.080+.55*np.maximum(0,x['P'][:,1]-1.45))&(tri(x['P'][:,1]*16)<.55))|((np.abs(x['P'][:,1]-1.595)<.012)&(x['P'][:,2]>-.03)))))
    s.sleeve('AB',lambda u,v,x:cloth(P0)(x),t0=.13,t1=.66,r0=.078,r1=.150,drop=1.7,hem=tr)
    s.belt(0x6a2a70,y=1.225,h=.016,off=.040,plate_=False);s.badge(V(.06,1.225,-.19),.040,.030,.1,'hips',.35);s.rope([s.rim(-.5,1.24,.02),s.rim(-.2,1.12,.05),s.rim(-.1,.98,.075)],.011,0xb04a9a,w=s.hang('sash',1.24,.2));s.rope([s.rim(.0,1.24,.02),s.rim(.05,1.10,.055),s.rim(.10,.94,.08)],.011,0xb04a9a,w=s.hang('sash',1.24,.2))
    s.panel(.0,.080,1.225,.62,flag('dominicana'),out=.016,flare=.09);s.panel(.52,.045,1.225,.42,lambda u,v,x:zig(0x4a1a58,G,2,4)(u,v),out=.016,flare=.12,point=.05)
    for q,sg in(('A',1),('B',-1)):
        u=s.u*[sg,1,1];W=s.J['wrist'+q];H=s.hand[q];A=s.arm[q];S=s.J['shoulder'+q]
        s.m.add(lambda P,H=H,A=A,S=S,u=u:np.maximum(np.minimum(H(P),A(P))-.005,.60-(P-S)@u),lava(0x2a1c1c,s=26,w=.16,k=1.),s.armw(q),W-V(.14,.20,.10),W+V(.14,.12,.10))
        T=Tubes()
        for i,z in enumerate((-.036,-.012,.012,.034)): b=W+u*.165+V(0,0,z);T.add([b,b+u*.09+V(sg*.012,0,z*.5),b+u*.21+V(-sg*.030,0,z*.8)],[.0125,.0105,.0030],6)
        b=W+u*.085+V(-sg*.03,0,-.060);T.add([b,b+u*.06+V(-sg*.01,0,-.03),b+u*.14+V(-sg*.03,0,-.035)],[.012,.010,.003],6);T.done()
        s.m.add(T,lambda x,T=T:(lambda u_:(mix(fill(len(u_),0xe8501a),0xffd850,ss(.15,.8,u_)),np.full(len(u_),.9)))(T.full(x['P'])[3]),lambda P,q=q:s.W(P,**{'fing'+q:1.}),name='claw')
    s.beads([V(-.055,1.815,-.045),V(0,1.80,-.075),V(.055,1.815,-.045)],.009,[0xe0b040,0x8a2a3a],'neck',12)
    s.scalp(0xd8d2d0,line=0x8a8088).locs(66,.74,.0170,0xebe6e4,0xd8a030,1,wind=(-.12,-.05,.9),grav=.62,lift=.08,seed=11,front_len=.42,stripe=0xc4bcc2).headband(0xe8e2de,tails=False).discs();return s
def diego():
    s=Wear(0x7a4a2c,brow=1,fierce=1,iris=0x6a4a1c,sw=.215,arm=.95,head=1.14,mouth='flat')
    G=0x35662f;Y=0xc8b43a;s.pants(0xd0bfa0,y0=.42,loose=1.2).wraps()
    s.shell(.014,lambda P:np.maximum(1.18-P[:,1],P[:,1]-1.74),cloth(0x2a2a26))
    s.belt(0x5a4028,pouches=[(-1.15,1.15,.052,.050,.030,0x6a5440,True),(1.6,1.16,.034,.044,.024,0x6a5440)]);s.obi(0x35502a,1.285,.036,paint=camo([0x4a6a2c,0x2f4a24,0xb8a83a],16))
    s.skirt(1.24,lambda a:.93+.08*np.sin(a*3),lambda u,v,x:camo([0x35662f,0x274a26,0x5a8a34],9)(x),flare=.06,a0=.6,a1=5.7,ragged=.035,out=.008);s.panel(-.55,.080,1.225,.80,flag('puertorico'),out=.026,flare=.05)
    def tat(c,o): P=c['P'];k=(np.sin(P[:,1]*70+3*np.sin(P[:,2]*40)+P[:,0]*30)>.35)&(np.abs(P[:,0])>.23)&(P[:,1]>1.50)&(P[:,1]<1.68);return mix(o,0x2a1a18,k*.85)
    s.tattoo=tat;s.armband('AB',.205,.225,0xe8e0d0,.007).armband('AB',.232,.262,0x231f22,.008).armband('AB',.50,.64,0x262226,.010).handwrap('AB',0xe0d6c4,.64,.76);s.glove=(0x262226,.075)
    def cp(a,v,x):
        o=camo([G,0x2a5228],6)(x);k=(x['da']>.90)|(x['y']<x.get('hem',1.16));o=crest(o,x,'spiral',0x7ab03a,(0,1.42),.12);return mix(o,Y,(x['da']>.88)|(np.abs(x['P'][:,1]-1.13-.02*np.sin(a*9))<.012))
    s.cape(cp,y1=1.80,y0=1.02,spread=lambda y:2.45-.75*ss(1.60,1.2,y),flare=.10,ragged=.05,n=8,folds=.020)
    s.m.add(Prims().cone((-.10,1.765,.03),(.10,1.765,.03),.085,.085,k=0).ell((0,1.745,-.03),(.16,.055,.13),k=.05),lambda x:mix(camo([G,0x2a5228],6)(x),Y,(np.abs(x['P'][:,1]-1.715)<.010)),s.torso,fine=True,name='collar')
    # the frog hood
    h=s.hs;c=s.hc;H=Prims().ell(c+V(0,.040,.034)*h,r3((.142,.158,.150))*h,k=0).ell(c+V(0,-.075,.055)*h,r3((.135,.10,.105))*h,k=.06);inn=Prims().ell(c+V(0,.020,-.055)*h,r3((.108,.128,.150))*h,k=0)
    fl=lambda P:np.maximum(H(P),-inn(P))
    s.m.add(fl,lambda x:mix(camo([G,0x2a5228],6)(x),Y,(inn(x['P'])<.016)),lambda P:s.W(P,head=ss(1.80,1.90,P[:,1]),neck=1-ss(1.80,1.90,P[:,1])),*H.box(),fine=True,name='hood')
    for sg in(-1,1):
        e=c+V(sg*.088,.168,-.030)*h;E=Prims().ell(e,r3((.046,.050,.046))*h,k=0);n=V(sg*.45,.10,-1.);n/=np.linalg.norm(n)
        def pt(x,e=e,n=n): d=(x['P']-e);d/=np.linalg.norm(d,axis=1)[:,None];k=d@n;o=fill(len(k),G);o=mix(o,INK,(k>.52));o=mix(o,0xf4b81e,(k>.60));return mix(o,INK,((k>.86)&(np.abs(d[:,1]*1.-n[1])<.9)))
        s.m.add(E,pt,s.rigid('head'),fine=True,soft=False)
    s.curls(60,.020,.012,0x17110f,ymin=.12,front=.95,seed=4)
    s.headband(0x24202a,y=.070,tails=False)
    M=s.H;s.m.add(lambda P:np.maximum(M(P)-.012,np.maximum.reduce([P[:,1]-(c[1]-.008*h+.10*np.abs(P[:,0])),(c[1]-.130*h)-P[:,1],P[:,2]-(c[2]-.030)])),lambda x:mix(mix(fill(len(x['P']),0x6fae34),0x3f7a24,(np.abs(x['P'][:,1]-c[1]+.075*h+.30*x['P'][:,0]**2*20*.05)<.006)),0x2f5a20,(np.hypot(np.abs(x['P'][:,0])-.050*h,x['P'][:,1]-c[1]+.055*h)<.010)),s.rigid('head'),c-V(.13,.17,.18)*h,c+V(.13,.03,.0)*h,fine=True,soft=False,name='mask');return s
CAST=dict(kairo=kairo,zaria=zaria,makoa=makoa,amara=amara,diego=diego)
