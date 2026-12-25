"""The healing team: Imani, Celeste, Kwame, Anya, Lucien."""
from suit import *
from attack import gold,GOLD,wrapglove,legang
SILV=lambda bw=.004,**k:steel(0xc4c8d4,0xffffff,bw,wear=0,**k)
def tide(a,b,sz=.050): # triangles and diamonds in rows, printed with a block
    def f(q):
        x,y=q['s']/sz,q['t']/sz;j=np.floor(y);t=tri(x+.5*(j%2));o=fill(len(x),a);k=t>(y%1)*.86+.07;o=mix(o,b,k*1.);k2=t>(y%1)*.86+.40;o=mix(o,a,k2*1.);return mix(o,b,(t>(y%1)*.86+.62)*1.)
    return f
def cargo(col,at=.830,h=.075,w=.056,ln=None): # a big patch pocket on the outside of each leg
    ln=ln or mul(col,.52)
    def f(q):
        P=q['P'];a=(legang(P)-1.45)*.115;y=P[:,1];o=fill(len(y),col);b=np.maximum(np.abs(a)-w,np.abs(y-at)-h);o=mix(o,mul(col,1.13),aaw(b,q));o=mix(o,ln,aaw(np.abs(b)-.0016,q));o=mix(o,ln,aaw(np.maximum(np.abs(np.abs(a)-w*.42)-.0010,np.abs(y-at+.012)-h*.80),q));f_=np.maximum(np.abs(a)-w-.004,np.abs(y-at-h+.012)-.022);o=mix(o,mul(col,1.28),aaw(f_,q));o=mix(o,ln,aaw(np.abs(f_)-.0015,q));return mix(o,0xd8c088,aaw(np.hypot(a,y-at-h+.020)-.0050,q))
    return f
def imani():
    """IMANI, root medicine: a sun-yellow shawl with fringe, moss cargo trousers, vials and herbs on the belt, long locs"""
    SK=0x6e4024;O=0x55692f;Y=0xe8b024;CR=0xfff2cc;DO=0x3a4a24
    def marks(x,y,z,col,A):
        for i in range(3): col=mix(col,0xf6eee0,A(stroke(x,y,[(.036+.004*i,-.012-.0105*i),(.060-.003*i,-.016-.0105*i)],.0020,.0007)))
        return col
    s=Suit(SK,hair=0x271b17,iris=0x8a9a2c,browc=0x1a1210,vis=dict(eh=(.0092,.0062),ew=.0230,tilt=.0070,inner=-.0046,brow=(.0125,.0130,.0430,.0315,.0690,.0270),browh=.0074,jaw=.0675,chin=.0155,lash=.0052,wing=.0080,lips=(.0036,.0048),frown=.0008),face=dict(lip=0x8a4434,marks=marks),fem=True,head=1.13,leg=1.02)
    J=s.J;s.hairset(s.hd(0,.02,.10),s.hd(0,-.30,.17));s.scalp(rows=16,off=.009,paint=s.hairp(0x1f1614,rows=16,hi=1.6));lp=s.locp(0x33241c,tip=0x4a3224)
    kp=lambda n:not(n[0]>.55 and n[2]<.15 and n[1]<.62);s.locs(56,.76,.0185,lp,(.04,-.35,.62),1.35,-.02,.02,.55,14,.30,.05,.28,False,.42,0xd89a34,6,9,m=6,keep=lambda n:kp(n) and (n[2]>-.45 or abs(n[0])>.62));s.locs(18,.34,.0170,lp,(0,-.1,.75),.95,.10,.50,.60,3,.3,.06,.20,True,.2,0xd89a34,6,7,m=4,keep=lambda n:kp(n) and n[2]>.0)
    s.kerchief(madras3(Y,0x3f5226,0xf8e08a,0xc87818),.074,.024,tails=(.26,.20));s.flower(s.hd(.124,.082,-.070),(.60,.25,-.80),.060,0xffd82a,0xc05a18,s.w1(head=1),low=2)
    lf=lambda a,b:lambda q:dict(rgb=mix(lerpc(q,mul(a,.75),b,ss(0,.8,q['v'])),mul(a,1.7),(np.abs(q['u']-.5)<.05)|((tri(q['v']*5-np.abs(q['u']-.5)*2)<.12)*(np.abs(q['u']-.5)<.42))),spec=.3);G1=lf(0x4a8424,0x6cb034);G2=lf(0x3a7a4a,0x62b478)
    for i,(d,l) in enumerate(((V(.35,-.95,.35),.105),(V(.55,-.4,.85),.090),(V(.7,.55,.45),.070))): b=s.hd(.108,.080,-.020);d=norm(d);s.leaf(b,b+d*l,l*.30,G1,s.w1(head=1),n=norm(V(1,.1,-.2)),nu=2,nv=5,key='hl',i=0,m=1)
    s.earrings('hoop',GOLD,.030,.0052)
    # ---- skin, bangles, wraps
    s.bust();s.arms();s.mitts();s.ring(fab(0x3f7a34,trim=Y,tw=.004,folds=.3),.690,.735,.0075,.006,name='cuff');s.ring(rope_paint(0xd8a83a),.745,.762,.0080,.007,name='cord')
    s.pants(cargo(O),.415,1.48,seed=3);s.legring(fab(mul(O,.8),folds=.7),.398,.436,.0215,.010);s.legties(.417,Y,.050);s.legwrap(None,.13,.42);s.sandal(strap=0x4a6a2c)
    # ---- moss top, shells
    s.top(fab(DO,trim=mul(DO,1.5),tw=.008,folds=1.,over=lambda q,o:mix(o,mul(DO,.6),aaw(np.abs(np.abs(q['P'][:,0])-.012)-.0010,q)*(q['P'][:,2]<0))),lambda a:1.430-.012*np.exp(-((np.abs(a)-.38)/.25)**2),lambda a:1.655-.080*np.exp(-(a/.22)**2)-.045*ss(.8,1.9,np.abs(a)),None,.0110,nu=36,nv=8,inner=False,name='croptop')
    # ---- the shawl: a wide cloth over both shoulders, longer behind, clasped with a carved disc
    pr=border(lambda q:mix(tide(Y,CR,.052)(q),mul(Y,.72),(np.abs(q['t']-.006)<.004)),.100,CR);sh=fab(Y,trim=CR,tw=.006,folds=1.3,seed=5,dirs=(.15,1.),over=both_(pr,mark('sun',CR,(0,1.500),.135)),ao=.8);CW=s.capew(lift=.70,t1=.12,r0=.29,r1=.12)
    s.cape(sh,lambda t:1.120+.26*ss(1.9,3.0,np.abs(t-np.pi))+.02*np.cos(t*3),lambda y:2.90-.78*ss(1.62,1.32,y),1.758,.42,.018,9,off=.064,lining=fab(mul(Y,.70),folds=.8),seed=4,nu=50,nv=11,mid=1.575,name='shawl',W=CW);s.fringe(s.last('shawl')['P'][-1],(0xf0bc38,.046),CW,step=.022)
    s.scarf(fab(Y,folds=1.5,stitch=False,seed=8,over=lambda q,o:mix(o,CR,aaw(np.abs(q['v']-.5)*0+np.abs(((q['s']/.052)%1)-.5)*.052-.0016,q)*(np.abs(q['u']-.25)<.10))),.128,.044,1.782,2,.052)
    p,D=s.at(.04,1.665,.085);s.plaque(p,D,.030,.030,CARVED('spiral',0xe0d6c4,0x7a6a58,0xfff8ea),s.w1(chest=1),thick=.010,bw=.006);s.place['cordA']=('chest',p+V(0,-.026,0))
    for i in (-1,0,1): s.beads([p+V(.012*i,-.028,-.004),p+V(.020*i,-.060,-.008)],.0060,[Y,0x3f7a34],s.w1(cordA=1),n=4,skin=False);s.tooth(p+V(.021*i,-.066,-.008),V(.12*i,-1,-.05),.052+.012*(i==0),.0145,0xf4ecd8,s.w1(cordA=1),flat=.5,bend=.04)
    # ---- waist
    s.obi(fab(0x2f3a24,folds=1.2,trim=0x55692f,tw=.004,dirs=(1.,.12)),1.290,.030,.014,thick=.010)
    s.skirt(fab(Y,trim=CR,tw=.006,folds=1.2,seed=7,over=pr),1.246,lambda a:.830+.13*np.cos(a+.8),-2.9,.35,.40,.020,.020,8,nu=26,nv=9,fringe=(0xf0bc38,.044),lining=fab(mul(Y,.68)));s.panel(fab(both_zigy(Y,CR),trim=CR,tw=.006,folds=.8),.10,.082,1.240,.700,.046,.09,lining=fab(mul(Y,.68)),fringe=(0xf0bc38,.044))
    s.belt(0x4a3a2c,1.222,.021,.052);s.buckle(CARVED('sun'),.040,.030,1.222,-.05,.010)
    for i,a in enumerate((.42,.66,.90)):
        q=s.rim(a,1.212,.066);g_=(0x7ac84a,0xf0b030,0x5ab8c8)[i];s.tube([q+V(0,y,0) for y in (-.046,-.042,-.010,.018,.030,.040,.043)],[.012,.019,.020,.020,.011,.010,.012],lambda q_,g_=g_:dict(rgb=mix(mix(fill(len(q_['v']),g_),0xe6f2ea,q_['v']<.42),0xffffff,np.abs(q_['u']-.62)<.05),spec=.8),s.hipw(1.2),8,'metal',name='vial',low=2,caps=(.3,0));s.tube([q+V(0,.040,0),q+V(0,.058,0)],[.0095,.0085],fab(0xa87a4a,folds=0,stitch=False),s.hipw(1.2),6,name='cork',low=1,caps=(0,.3))
    s.strip([(.30,1.0),(.98,1.0)],.001,0x4a3a2c) if 0 else None;P=np.array([[s.rim(a,y,.092) for a in np.linspace(.30,1.02,8)] for y in (1.232,1.214)]);s.sheet(P,.005,fab(0x4a3a2c,folds=0,mat=2),s.hipw(1.2),P-V(0,1.2,0),'leather',name='vialstrap',inner=False,low=2)
    pp=s.pouch(1.45,1.110,.056,.056,.034,0x6a5238,out=.066,W=s.w1(hips=.5,legA=.5));rs=np.random.RandomState(3)
    for i in range(11): d=norm(V(rs.normal(.35,.5),1.1,rs.normal(0,.6)));b=pp+V(rs.uniform(-.02,.02),.050,rs.uniform(-.045,.045));l=.075+.045*rs.rand();s.leaf(b,b+d*l,l*.24,(G1,G2)[i%2],s.w1(hips=.8,legA=.2),n=norm(V(d[2],.3,-d[0])+V(.4,0,0)),nu=2,nv=4,key='hb%d'%(i%2),i=0,m=1,low=2)
    s.pouch(-1.25,1.130,.042,.050,.028,0x6a5238,out=.056,W=s.w1(hips=.5,legB=.5));s.snugrope(0xe8dcc0,1.250,.0090,.034)
    return s
def both_zigy(a,b): return lambda q:mix(fill(len(q['s']),a),b,((q['Lv']-q['t'])<.20)*1.)*0+np.where(((q['Lv']-q['t'])<.20)[:,None],tide(a,b,.050)(q),fill(len(q['s']),a))
def celeste():
    """CELESTE, keeper of the springs: a white gown painted with blue hibiscus, indigo sash, ropes of cowries, hair in long dark waves"""
    SK=0xa86a44;W=0xf4f1f3;B=0x2a45a8;DB=0x232c6e;LB=0x4a6ac8
    s=Suit(SK,hair=0x1f1a22,iris=0x5a7af0,browc=0x1a151b,vis=dict(eh=(.0106,.0070),ew=.0236,tilt=.0054,inner=-.0022,brow=(.0145,.0200,.0430,.0340,.0690,.0265),jaw=.0665,chin=.0148,lash=.0056,wing=.0086,lips=(.0036,.0048)),face=dict(lip=0xa84a4c),fem=True,head=1.13,leg=1.04)
    J=s.J;c=s.hc;s.hairset(s.hd(0,.0,.11),s.hd(0,-.34,.18));hp_=s.hairp(0x231d28,hi=2.6,spec=.42);s.scalp(rows=16,off=.010,paint=s.hairp(0x1c171f,rows=16,hi=2.2))
    s.mane(46,.84,.0305,hp_,(0,-.38,.60),1.30,.042,.03,-.05,.56,8,.24,None,6,.60,6,14,lambda n:n[2]>-.42 or abs(n[0])>.66,.05,.06,3,.46,pts_=11);s.mane(18,.24,.0260,hp_,(0,-.1,.6),.80,.026,.02,.50,.60,5,.3,s.w1(head=1),4,.60,6,8,lambda n:n[2]>-.05,.05,.08,2,None,pts_=7)
    fw=s.frontw()
    for i,(x,ln,sw,r) in enumerate(((-.040,.300,-.062,.0140),(-.022,.130,-.058,.0135),(.024,.140,.058,.0135),(.046,.280,.054,.0140),(.066,.200,.034,.0115),(-.066,.210,-.030,.0115))):
        g_=1 if x>0 else -1;p=s.hd(x*.45,.096,-.064);s.clump([p+V(0,.010,.03),p,p+V(sw*.55,-.018,-.026),p+V(sw+g_*.012,-ln*.34,-.030),p+V(sw*1.05-g_*.012,-ln*.55,-.020),p+V(sw*1.05+g_*.014,-ln*.78,-.026),p+V(sw*1.05,-ln,-.014)],r,hp_,fw,13,6,.60,up=(1,0,0),key='lock',i=i,m=3)
    s.flower(s.hd(.130,.074,-.080),(.58,.25,-.80),.060,0xffffff,0xf0c840,s.w1(head=1),low=2);s.earrings('hoop',0xd4d8e4,.024,.0046);cy=SILV(.002)
    for i,(x,y) in enumerate(((.118,-.02),(-.118,.0))): pass
    # ---- skin, wraps up the legs
    s.bust();s.arms();s.mitts();s.calves(y1=1.02,nv=20);s.tight(W,.955,top=1.24);s.legwrap(0xf4eee6,.13,.585,cross=True);s.sandal(sole=0x8a6a4a,strap=0xf0ebe4);s.ring(SILV(.004,art=lambda q,o:carve(q,o,'wave',0x5a6078)),.655,.725,.0095,.008,mat='metal',name='cuff',flare=.004);s.ring(SILV(.0025),.095,.112,.0065,.006,mat='metal',name='armlet')
    # ---- the bodice
    def bd(q,o): x,y=np.abs(q['P'][:,0]),q['P'][:,1];f=q['P'][:,2]<0;d=np.abs(x-.026-.62*np.maximum(0,y-1.500))-.0016;o=mix(o,LB,aaw(d,q)*f);return mix(o,LB,aaw(np.abs(y-1.505+.35*np.abs(x-.066))-.0014,q)*f)
    s.top(fab(W,trim=B,tw=.0065,folds=1.1,over=bd,ao=.7),1.332,lambda a:1.660-.120*np.exp(-(a/.19)**2)-.060*ss(.75,1.9,np.abs(a)),None,.0120,nu=40,nv=9,inner=False,name='bodice');s.yoke(.104,.013,fab(W,trim=B,tw=.003,folds=.3),.0075,.006,-.72,.30,.086,.080,mat='cloth',name='halterstrap')
    s.beads([V(-.060,1.822,-.046),V(-.035,1.808,-.072),V(0,1.803,-.081),V(.035,1.808,-.072),V(.060,1.822,-.046)],.0095,[0xe4e8f2,0x4a6ac8],s.w1(neck=.8,chest=.2),n=12,skin=False);N1=[s.at(a,h_,.012)[0] for a,h_ in ((.88,1.768),(.60,1.700),(.26,1.625),(0,1.598),(-.26,1.625),(-.60,1.700),(-.88,1.768))];s.beads(N1,.0080,[0xf0ece6,0xc8a880,0xf0ece6,0x4a6ac8],n=30);p,D=s.at(0,1.590,.016);s.tooth(p,V(0,-1,-.1),.050,.0150,0xf4f0e6,s.w1(chest=1),flat=.5,bend=.04)
    # ---- sleeves that hang from a band on the upper arm
    sb=both_(border(tide(W,B,.044),.074,B),blooms((B,LB),heart=0xf4f1f3,leafc=B,sz=.20,r=.044,seed=5,when=lambda q:(q['v']<.62)*1.));lin=fab(0xb8c4ec,folds=.7)
    s.bigsleeve(fab(W,trim=B,tw=.005,folds=1.1,seed=5,ends=True,dirs=(.9,.3),over=sb,ao=.7),.150,.610,.070,.158,2.2,.66,lining=lin,nu=26,nv=12,point=.16,fold=.013);s.ring(fab(B,trim=W,tw=.004,folds=.4),.140,.175,.0110,.008,name='sleeveband')
    # ---- gown and overskirt
    s.tailbone(1.25);fl=blooms((B,LB,B),heart=0xf4f1f3,leafc=0x3a5ac0,sz=.24,r=.066,seed=9,when=lambda q:(q['v']>.38)*1.)
    s.skirt(fab(W,trim=LB,tw=.005,folds=1.2,seed=7,over=fl,ao=.6),1.290,lambda a:.290+.12*np.cos(a-.35),.34,2*np.pi-.34,.60,.004,.022,9,nu=44,nv=16,lining=fab(0xc2cbe8,folds=.7),W=s.robew(1.26),name='gown')
    s.skirt(fab(B,trim=W,tw=.006,folds=1.2,seed=9,over=both_(blooms((W,0xa8bcf0),heart=B,leafc=0x7a94dc,sz=.17,r=.046,seed=4,when=lambda q:(q['Lv']-q['t']>.10)*1.),border(tide(0x3a58bc,W,.050),.070,W)),ao=.8),1.300,lambda a:.560-.16*np.cos(a)-.05*np.cos(a*3),1.02,2*np.pi-.92,.60,.022,.028,8,nu=38,nv=13,lining=fab(DB,folds=.7),W=s.robew(1.26),name='over')
    s.panel(fab(W,trim=B,tw=.006,folds=.8,over=border(tide(W,B,.050),.110,B)),-.40,.075,1.262,.640,.040,.10,.06,lining=fab(0xb8c4ec));s.panel(fab(B,trim=W,tw=.006,folds=.8,over=border(tide(0x3a58bc,W,.040),.060,W)),.36,.050,1.262,.780,.048,.10,.08,lining=fab(DB))
    s.obi(fab(DB,trim=LB,tw=.004,folds=1.1,dirs=(1.,.1)),1.350,.044,.014,thick=.011);s.obi(fab(LB,folds=1.2,stitch=False,dirs=(1.,.12)),1.352,.013,.026,thick=.008);s.obi(fab(0x3a56b8,trim=W,tw=.0035,folds=1.1,dirs=(1.,.12)),1.288,.024,.028,thick=.011);s.buckle(SILV(.005,art=lambda q,o:carve(q,o,'wave',0x4a5488)),.042,.032,1.288,-.02,.006)
    for k,l in enumerate((1.09,1.00)):
        for sg in (1,-1): s.cowries([s.rim(sg*1.35,1.268,.058),s.rim(sg*.95,l+.04,.086+.01*k),s.rim(sg*.45,l,.100+.01*k),s.rim(sg*.10,1.262,.064)],.0145,s.hangw(sg*.6,1.26),n=9 if k else 8,skin=False)
    for sg in (1,-1): q=s.rim(sg*.13,1.250,.070);s.place['cord'+('A' if sg>0 else 'B')]=('hips',q);WQ=s.w1(**{'cord'+('A' if sg>0 else 'B'):1});s.beads([q,q+V(sg*.006,-.055,-.008),q+V(sg*.004,-.110,-.010)],.0070,[0xf0ece6,LB],WQ,n=7,skin=False);s.tube([q+V(sg*.004,-.110+y,-.010) for y in (0,-.010,-.040,-.052)],[.008,.014,.016,.010],SILV(.003),WQ,8,'metal',name='bell',low=2);s.tassel(q+V(sg*.004,-.160,-.010),LB,WQ,l=.070,r=.012)
    return s
def kwame():
    """KWAME, pulse of the pan: a hooded waistcoat cut from the red, black and white, hibiscus on the hem, silver cuffs"""
    SK=0x6a3e24;R0=0xc02430;BK=0x1f1b1f;W=0xf4eee4;Y=0xf0be28;GN=0x2f8a42;TR=0x332c30
    s=Suit(SK,hair=0x241916,iris=0xa83a3a,browc=0x171010,vis=dict(eh=(.0086,.0054),ew=.0214,tilt=.0050,inner=-.0030,brow=(.0130,.0120,.0420,.0310,.0690,.0250),browh=.0100,jaw=.0775,chin=.0220,frown=-.0050,mouth=(-.0695,.0265)),face=dict(beard=(goatee(),),wrinkle=.5),sw=.232,bulk=1.05,arm=1.08,head=1.13)
    J=s.J;s.hairset(s.hd(0,.05,.08),s.hd(0,-.06,.18));s.scalp(rows=14,off=.008,paint=s.hairp(0x1c1412,rows=14,hi=1.6));s.locs(56,.25,.0180,s.locp(0x33231d,tip=0x4a342a),(.05,-.02,.60),.55,.28,.02,.56,21,.30,.06,.17,True,.34,0xc4c8d4,6,7,m=6);s.earrings('hoop',0xd4d8e4,.020,.0050)
    s.bust();s.arms();s.mitts();s.ring(SILV(.006,art=lambda q,o:carve(q,o,'spiral',0x5a5e70)),.605,.735,.0115,.010,mat='metal',name='cuff',flare=.005,n=5);s.ring(fab(BK,trim=R0,tw=.004,folds=.3),.750,.768,.0070,.006,name='wristcord')
    def trs(q): P=q['P'];a=legang(P);y=P[:,1];o=fill(len(y),TR);d=np.abs(y-.640-.050*np.sin(a-.6))-.026;o=mix(o,BK,aaw(d-.005,q));o=mix(o,R0,aaw(d,q));b=np.abs((a-1.45)*.115)-.013;return mix(o,mul(TR,.6),aaw(np.maximum(np.abs(b)-.0012,.70-y),q))
    s.pants(trs,.410,1.42,seed=4);s.legring(fab(BK,folds=.6),.392,.432,.0205,.010);s.legties(.412,R0,.050);s.legwrap(fab(0x2a2428,folds=.8,stitch=False,dirs=(1.,.1)),.13,.290);s.legwrap(0xe0d4c0,.285,.42,name=None) if 0 else s.legwrap(0xe0d4c0,.285,.42);s.legring(rope_paint(0xd8c49a),.278,.296,.0110,.007);s.sandal(strap=0x2a2226)
    # ---- the waistcoat
    bl=blooms((Y,0xf4eee4),heart=0xc8501c,leafc=GN,sz=.155,r=.044,seed=12)
    def vs(q):
        P=q['P'];sgn=np.where(P[:,2]>.03,-1,1);d=np.abs(P[:,0]*.82*sgn+(P[:,1]-1.50))*.77;o=fill(len(d),R0);o=mix(o,W,aaw(d-.054,q));return mix(o,BK,aaw(d-.037,q))
    def fw_(q,o): P=q['P'];sgn=np.where(P[:,2]>.03,-1,1);d=np.abs(P[:,0]*.82*sgn+(P[:,1]-1.50))*.77;m=(d>.062)[:,None];return np.where(m,bl(q,o),o)
    s.top(fab(vs,trim=Y,tw=.012,folds=1.1,seed=6,line=mul(R0,.5),over=fw_),1.215,1.760,lambda h:.52+1.5*np.maximum(0,h-1.62)-.10*ss(1.45,1.27,h),.026,nu=42,nv=13,thick=.013,fold=.006,lining=fab(0x7a1a22,folds=.6),name='vest');s.sleeve(fab(R0,trim=Y,tw=.010,folds=.7,ends=True),-.050,.045,.016,fold=.3,nu=20,nv=5,name='shouldercap');s.hood(fab(R0,trim=Y,tw=.013,folds=.8,seed=8),fab(0x7a1a22,folds=.6))
    N_=[s.at(a,h_,.010)[0] for a,h_ in ((.85,1.765),(.55,1.715),(.20,1.672),(0,1.664),(-.20,1.672),(-.55,1.715),(-.85,1.765))];s.beads(N_,.0088,[0xc8ccd8,0x4a3a34,R0],n=20);p,D=s.at(0,1.652,.016);s.plaque(p+V(0,-.010,0),D,.018,.018,SILV(.004,art=lambda q,o:carve(q,o,'spiral',0x4a4e60)),s.w1(chest=1),low=2)
    # ---- waist
    s.obi(fab(0x2a2226,folds=1.1,trim=0x5a4a50,tw=.004,dirs=(1.,.12)),1.268,.024,.028,thick=.011);s.belt(0x3a2c28,1.222,.022,.052);s.buckle(SILV(.005,art=lambda q,o:carve(q,o,'butterfly',0x3a3e50)),.044,.034,1.222,-.10,.010);lin=fab(0x6a141c,folds=.6)
    s.skirt(fab(R0,trim=Y,tw=.012,folds=1.1,seed=4,over=border(tide(R0,W,.044),.060,W)),1.238,lambda a:.900+.08*np.cos(a*2),.75,2*np.pi-.75,.44,.022,.018,9,nu=32,nv=8,lining=lin)
    s.flagcloth('trinidad',.12,.108,1.230,.740,.050,.08,fr=(R0,.090),trim=W,fringe=(0xf0be28,.046)) if 0 else s.panel(fab(uvp3(flipu(flag('trinidad'))),trim=Y,tw=.007,folds=.8,over=border(tide(R0,W,.048),.100,W)),.14,.108,1.232,.690,.050,.08,lining=lin,fringe=(0xf0be28,.046));s.panel(fab(tide(R0,W,.040),trim=W,tw=.006,folds=.6),-.66,.044,1.232,.800,.052,.08,lining=lin,fringe=(0xf0be28,.036),nu=6)
    s.pouch(1.00,1.135,.050,.056,.032,0x4a3a30,out=.066);s.pouch(1.42,1.030,.048,.060,.032,0x4a3a30,out=.080,W=s.w1(hips=.35,legA=.65));s.tins(s.rim(1.00,1.205,.090),s.hipw(1.2),3,.026,.040,.0115,0x8a6a4a);s.pouch(-1.35,1.130,.040,.050,.028,0x4a3a30,out=.060,W=s.w1(hips=.5,legB=.5));s.snugrope(0xd8c49a,1.246,.0085,.048)
    return s
def iridescent(a,b,c,seed=0): # a hummingbird's feather: the colour turns along the vane
    def f(q):
        v=q['v'];x=np.abs(q['u']-.5)*2;o=lerpc(q,a,b,ss(.05,.50,v));o=o*(1-ss(.50,.92,v))[:,None]+C(c)*ss(.50,.92,v)[:,None];o=o*(1-.22*(tri(v*9-x*1.3)<.20))[:,None];o=mix(o,np.clip(C(c)*1.35+.10,0,1),(np.abs(x-.52)<.10)*(v>.2)*.55);return dict(rgb=mix(o,mul(a,.40),x<.085),spec=.55)
    return f
def anya():
    """ANYA, hummingbird needle: small and quick, a cloud of curls, a cloak of turning feathers, needles along the wrists"""
    SK=0x9a5c34;G=0x3f6a2c;P0=0x6a3478;LG=0x78b840;DO=0x2f3c26
    def marks(x,y,z,col,A):
        for fx,fy in ((.026,-.022),(.034,-.030),(.042,-.021),(.050,-.029),(.038,-.039),(.016,-.027)): col=mix(col,0x6a3418,A(np.hypot(np.abs(x)-fx,y-fy)-.0011)*.8)
        return col
    s=Suit(SK,hair=0x2a1b16,iris=0xc07a1c,browc=0x1c1210,vis=dict(eh=(.0118,.0074),ew=.0240,tilt=.0062,inner=-.0030,brow=(.0135,.0160,.0420,.0345,.0670,.0285),browh=.0078,jaw=.0680,chin=.0150,lash=.0048,lips=(.0030,.0040),frown=-.0044,mouth=(-.0690,.0215)),face=dict(lip=0x8a4434,marks=marks),fem=True,head=1.22,arm=.94)
    J=s.J;s.hairset(s.hd(0,.02,.08),s.hd(0,-.05,.15));s.scalp(rows=8,off=.012);cp=s.locp(0x33211a);s.curls(118,.0170,.044,cp,-.42,.54,2,.026,1.15,s.hairw(),6,7,m=5);s.curls(30,.0150,.074,cp,.10,.60,6,.03,1.1,s.hairw(),5,7,m=4,low=2)
    fw=s.frontw()
    for i,(x,y1,sw,r) in enumerate(((-.046,.030,-.030,.0125),(-.018,.040,-.018,.0125),(.014,.038,.020,.0125),(.044,.028,.030,.0125))): s.clump([s.hd(x*.8,.104,-.070),s.hd(x,.092,-.108),s.hd(x+sw*.7,.066,-.126),s.hd(x+sw,y1+.016,-.116),s.hd(x+sw*.5,y1+.006,-.112)],r,cp,fw,7,6,.8,up=(1,0,0),key='fr',i=i,m=3,prof=([0,.15,.5,.8,1],[.7,1.,1.1,.8,.25]))
    s.flower(s.hd(.136,.076,-.090),(.60,.25,-.80),.058,0xe0282c,0xf8c838,s.w1(head=1),low=2);s.earrings('ring',0xe8d8b0,.013)
    # ---- skin, gauntlets with needles
    s.bust();s.arms();s.mitts(wrapglove(0x26242a));s.ring(fab(0x26242a,folds=.4,trim=0x4a4650,tw=.004,mat=2),.470,.735,.0085,.007,n=6,name='sleevelet');nd_=SILV(.0012);ML=steel(0x7a7e8c,0xd4d8e4,.005,seed=3,art=lambda q,o:mix(o,0x2a2c38,aaw(np.abs(((q['t']/.034)%1)-.5)*.034-.0018,q)*(q['e']>.008)))
    s.aplate(np.pi/2,1.10,lambda d:.485+.016*d*d,lambda d:.690-.020*d*d,.018,7,6,.009,ML,s.w1(elbowA=.5,twA=.5),mat='metal',bw=.006,name='gauntlet')
    def needles():
        for i in range(3): z=(i-1)*.022;b=J['shoulderA']+s.hu*.560+s.hb*.060+s.hf*z;s.shared('needle',i,1,lambda **k:s.tube([b,b+s.hu*.010,b+s.hu*.130,b+s.hu*.185],[.0028,.0044,.0036,.0004],nd_,s.w1(elbowA=.3,twA=.7),5,'metal',name='needle',low=2,**k))
    s.on('AB',needles);s.ring(fab(0x9a2f82,folds=.4,trim=0xd05ab0,tw=.004),.175,.215,.0080,.007,name='armband')
    # ---- trousers: violet, green at the cuff
    def trs(q): P=q['P'];y=P[:,1];a=legang(P);o=fill(len(y),P0);d=y-.545-.020*np.sin(a*3);o=mix(o,LG,aaw(d,q));o=mix(o,mul(P0,.55),aaw(np.abs(d)-.0024,q));b=np.abs((a-1.45)*.115)-.017;o=mix(o,LG,aaw(np.maximum(b,.55-y),q));return mix(o,mul(P0,.55),aaw(np.maximum(np.abs(b)-.0016,.55-y),q))
    s.pants(trs,.465,1.42,seed=8);s.legring(fab(LG,folds=.6),.448,.486,.0205,.010);s.legties(.466,0x3f6a24,.050);s.legwrap(fab(0x26242a,folds=.8,stitch=False,dirs=(1.,.1)),.13,.30);s.legwrap(0xe4dac8,.295,.47);s.sandal(strap=0x2a2628)
    # ---- moss top, green sash, the cloth of Grenada
    s.top(fab(DO,trim=LG,tw=.0055,folds=1.,over=lambda q,o:mix(o,mul(DO,.55),aaw(np.abs(np.abs(q['P'][:,0])-.050)-.0012,q)*(q['P'][:,2]<0))),1.435,lambda a:1.690-.035*np.exp(-(a/.30)**2)-.050*ss(.9,1.9,np.abs(a)),None,.0110,nu=36,nv=8,inner=False,name='croptop')
    s.obi(fab(G,folds=1.3,trim=LG,tw=.004,dirs=(1.,.12)),1.276,.030,.020,thick=.011);s.belt(0x3a2f28,1.232,.020,.050);s.buckle(SILV(.005,art=lambda q,o:carve(q,o,'butterfly',0x3a4030)),.040,.030,1.232,-.05,.008);lin=fab(0x3a1a44,folds=.6)
    s.panel(fab(uvp3(flipu(flag('grenada'))),trim=0xf0c838,tw=.007,folds=.7),.62,.098,1.228,.900,.044,.09,lining=lin);s.panel(fab(LG,trim=0x3f6a24,tw=.008,folds=1.),-.28,.048,1.236,.760,.050,.08,.05,lining=fab(G),nu=6);s.panel(fab(G,trim=LG,tw=.006,folds=1.),-.52,.040,1.236,.830,.042,.08,.05,lining=fab(DO),nu=6)
    s.skirt(fab(G,trim=LG,tw=.009,folds=1.1,seed=5),1.240,lambda a:.990+.04*np.sin(a*3),1.05,2*np.pi-.9,.44,.024,.016,9,nu=28,nv=6,lining=fab(DO),name='sashskirt');s.pouch(1.20,1.120,.050,.052,.032,0x5a8034,out=.062);s.pouch(-1.30,1.130,.040,.048,.028,0x5a4838,out=.058,W=s.w1(hips=.5,legB=.5));s.snugrope(0xd8c49a,1.252,.0080,.040)
    # ---- the cloak: three rows of feathers that hang from the shoulders
    CW=s.capew(1.62,1.10,lift=.42,t1=.12,r0=.26,r1=.10);F1=iridescent(0x2f8a4a,0x5a48b0,0x9a4ad0);F2=iridescent(0x1f7a6a,0x2fb890,0x74e0a0);F3=iridescent(0x4a9a34,0x7ad04a,0xc4f070);F4=iridescent(0x6a3aa8,0x8a4ad0,0x3ac8c8)
    rows=((13,1.600,.60,.046,(F1,F4),.012),(13,1.655,.42,.042,(F2,F1),.026),(12,1.705,.27,.037,(F2,F3),.038),(11,1.745,.15,.031,(F3,F3),.050))
    for r_,(n,y,l,w,pt,o_) in enumerate(rows):
        for i in range(n):
            a=lerp(-1.62,1.62,i/(n-1)) if r_<2 else lerp(-1.95,1.95,i/(n-1));t=np.pi+a;p=s.tor(np.array([t]),np.array([y-.030*abs(a)*(r_<3)]),.030+o_,lambda P:s.Ut(P,.12,.08))[0][0];sx,cz=math.sin(t),-math.cos(t);ll=l*(1+(.30 if r_<2 else .05)*abs(math.sin(a*1.05)))*(1-.07*(i%2));d=norm(V(sx*(.30+.10*(2-min(r_,2))),-1,cz*.30+.10));s.leaf(p,p+d*ll,w*(1+.12*(i%2)),pt[i%2],CW,n=norm(V(sx,.25,cz)),nu=2 if r_ else 4,nv=6 if r_<2 else 4,bend=.10,cup=.24,key='cf%d%d'%(r_,i%2),i=0,m=1,shape=(.42,.85,1.,.90,.05),low=3 if i%2==0 or r_==0 else 2)
    s.scarf(fab(0x3f9a4a,folds=1.4,stitch=False,seed=3,over=lambda q,o:mix(o,0x9ae04a,aaw(np.abs(((q['s']/.030)%1)-.5)*.030+np.abs(((q['t']/.030)%1)-.5)*.030-.0065,q))),.100,.036,1.785,2,.030);s.place['cordA']=('chest',s.at(.10,1.700,.060)[0])
    return s
def lucien():
    """LUCIEN, hand of the quiet moon: silver braids, a midnight coat worked in white thread, a lilac madras at the hip"""
    SK=0x5a3422;N=0x2b2f56;W=0xdcdcea;P0=0x6a3a9a;DN=0x1b1d38;LV=0x8a8ab0
    s=Suit(SK,hair=0xb4aebc,iris=0xb070f0,browc=0xb8b2c0,vis=dict(eh=(.0076,.0056),ew=.0216,tilt=.0050,inner=-.0030,brow=(.0125,.0120,.0420,.0310,.0700,.0250),browh=.0092,jaw=.0765,chin=.0215,frown=.0006),face=dict(beard=((lambda vis,x,y,z,ax,col,A,hr,sk:goatee()(vis,x,y,z,ax,col,A,hr*.70,sk)),),wrinkle=.7),sw=.230,bulk=1.0,head=1.12)
    J=s.J;KN=s.hd(0,.085,.105);s.hairset(s.hd(0,.0,.115),s.hd(0,-.34,.18));s.crown((0,.080,.110),24,s.hairp(0xc8c4d0,rows=24,hi=1.15),.010,.0065);lp=s.hairp(0xdedae4,hi=1.12);rs=np.random.RandomState(6)
    for i in range(17):
        two=i>10;a=lerp(-1.45,1.45,(i%11)/(5. if two else 10.)) if not two else lerp(-.9,.9,(i-11)/5.);dx,dz=math.sin(a),math.cos(a);l=(1.02 if not two else .80)+.20*rs.rand();o_=1.12 if two else 1.;q=[s.hd(dx*.060,.070,.070+dz*.040),s.hd(dx*.108*o_,.0,.045+dz*.112*o_),s.hd(dx*.124*o_,-.10,.055+dz*.128*o_),V(dx*.155,1.60,.150+max(dz,0)*.070),V(dx*.170,1.60-l*.42,.180+max(dz,0)*.055),V(dx*.150+.015*math.sin(i*2),1.82-l,.185+max(dz,0)*.045)];q=[s.free(p_) for p_ in q];s.braid(q,.0210,lp,s.hairw(),(.50+.18*rs.rand(),.90),cuff=0xd8a83a,i=i,m=4,key='lb',nu=5,step=1.6)
    fw=s.frontw()
    for i,sg in enumerate((1,-1)):
        for k,(x,ln,sw) in enumerate(((.052,.300,.050),(.060,.200,.056))): p=s.hd(sg*x*.8,.092,-.060);q=[p+V(0,.01,.03),p,p+V(sg*sw*.6,-.020,-.020),p+V(sg*sw,-ln*.45,-.018+.02*k),p+V(sg*sw*1.02,-ln,-.004+.02*k)];s.braid(q,.0125,lp,fw,(.82,),cuff=0xd8a83a,i=0,m=1,key='fb',nu=5,step=1.6)
    s.earrings('hoop',GOLD,.021,.0050)
    s.bust();s.arms(t0=.25);s.mitts();s.pants(0x2c2e50,.390,1.52,seed=6);s.legring(fab(0x25243a,folds=.6),.372,.412,.0215,.010);s.legties(.392,P0,.050);s.legwrap(fab(0x2a2844,folds=.8,stitch=False,dirs=(1.,.1)),.13,.250);s.legwrap(0xd8d0c4,.245,.40);s.sandal(strap=0x2a2840);s.ring(fab(0x2a2438,trim=0x8a6ab8,tw=.004,folds=.3),.690,.750,.0075,.007,name='cuff')
    # ---- coat: thread-work of flowers and a crescent on the back
    emb=blooms((W,),heart=LV,leafc=W,sz=.150,r=.044,seed=7)
    vine=border(lambda q:mix(mix(fill(len(q['s']),DN),W,aaw(np.abs(q['t']-.028-.010*np.sin(q['s']*70))-.0022,q)),W,aaw(np.hypot(((q['s']*70/np.pi)%1-.5)*np.pi/70,q['t']-.028+.004*np.where((q['s']*70/np.pi)%2>1,1,-1))-.0062,q)),.056,W)
    def fr(q,o): P=q['P'];return np.where((P[:,2]<.03)[:,None],emb(q,o),mark('moon',W,(0,1.500),.120)(q,o))
    s.top(fab(N,trim=W,tw=.0055,folds=1.1,seed=4,over=fr),1.24,1.762,lambda h:.22+.62*np.maximum(0,h-1.36)+1.1*np.maximum(0,h-1.64),.024,nu=42,nv=14,thick=.012,fold=.006,lining=fab(DN,folds=.6),sdf=s.Us,name='coat')
    s.bigsleeve(fab(N,trim=W,tw=.005,folds=1.1,seed=5,ends=True,dirs=(.9,.3),over=both_(emb,vine)),-.045,.500,.092,.138,1.5,.60,lining=fab(0x4a3a78,folds=.7),nu=26,nv=11,point=.08,fold=.011,sdf=None) if 0 else s.bigsleeve(fab(N,trim=W,tw=.005,folds=1.1,seed=5,ends=True,dirs=(.9,.3),over=both_(emb,vine)),-.045,.500,.092,.138,1.5,.60,lining=fab(0x4a3a78,folds=.7),nu=26,nv=11,point=.08,fold=.011)
    s.collar(fab(N,trim=W,tw=.005,folds=.4,over=lambda q,o:mix(o,W,aaw(np.abs(np.abs(((q['s']/.030)%1)-.5)*.030+np.abs(q['t']-q['Lv']*.5)-.012)-.0016,q))),fab(DN,folds=.4),h=.074,r=.094,open_=.42,y=1.768,flare=.014)
    N_=[s.at(a,h_,.010)[0] for a,h_ in ((.85,1.765),(.52,1.690),(.20,1.610),(0,1.590),(-.20,1.610),(-.52,1.690),(-.85,1.765))];s.beads(N_,.0070,[GOLD,0x6a3a9a,GOLD],n=30);p,D=s.at(0,1.580,.016);s.plaque(p+V(0,-.014,0),D,.018,.022,SILV(.004,art=lambda q,o:carve(q,o,'moon',0x4a4a70)),s.w1(chest=1),low=2)
    # ---- skirts of the coat, sash, madras
    s.tailbone(1.24);lin=fab(0x3a2f62,folds=.7);bs=blooms((W,),heart=LV,leafc=W,sz=.21,r=.060,seed=3,when=lambda q:(q['Lv']-q['t']>.09)*1.)
    s.skirt(fab(N,trim=W,tw=.0055,folds=1.1,seed=8,over=both_(bs,vine),ao=.8),1.262,lambda a:.520+.08*np.cos(a),.50,2*np.pi-.50,.52,.016,.026,9,nu=42,nv=13,lining=lin,W=s.robew(1.24),name='coatskirt')
    s.panel(fab(N,trim=W,tw=.0055,folds=.8,over=both_(bs,vine)),.30,.090,1.258,.620,.034,.09,.05,lining=lin);s.panel(fab(P0,trim=W,tw=.005,folds=1.),-.10,.044,1.262,.700,.046,.08,.05,lining=fab(0x3a1f5a),nu=6);s.panel(fab(madras3(0x7a48a8,0x2f2450,0xe8c060,0xf0e4f4),trim=0xe8d8b0,tw=.006,folds=.9,stitch=False),-.62,.100,1.258,.600,.050,.10,lining=fab(0x4a2f6a),fringe=(0xe8d8b0,.050))
    s.obi(fab(P0,trim=0x9a6ac8,tw=.004,folds=1.4,dirs=(1.,.12)),1.300,.036,.030,thick=.012);s.obi(fab(0x8a54b8,folds=1.2,stitch=False,dirs=(1.,.12)),1.298,.012,.043,thick=.008);s.belt(0x3a2f34,1.246,.019,.048);s.buckle(SILV(.005,art=lambda q,o:carve(q,o,'moon',0x3a3a60)),.042,.032,1.246,-.04,.010)
    s.pouch(.85,1.150,.044,.052,.030,0x4a3a34,out=.070);s.tins(s.rim(.85,1.218,.094),s.hipw(1.2),2,.028,.042,.0120,0xb8a8c8);s.pouch(1.32,1.095,.050,.060,.032,0x5a4438,out=.080,W=s.w1(hips=.5,legA=.5))
    return s
CAST=dict(imani=imani,celeste=celeste,kwame=kwame,anya=anya,lucien=lucien)
