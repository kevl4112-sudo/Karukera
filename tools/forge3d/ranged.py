"""The ranged team: Nyla, Malik, Solène, Rafael, Aaliyah."""
from suit import *
from attack import gold,GOLD,wrapglove,legang
def waterp(base=0x7cc4ee,deep=0x4a9ade,line=0xf2fdff,sz=.12,seed=3):
    """a cloth of sea water: pale, crossed by bright caustics, lit from inside along the lines"""
    c=cellmap(sz,seed)
    def f(q):
        w=.018*np.sin(q['t']*31+q['x']*17);e,i,d=c(dict(q,x=q['x']+w,s=q['s']+w,t=q['t']+.014*np.sin(q['x']*39)));o=fill(len(e),base)*(.90+.18*hsh(i))[:,None];o=mix(o,deep,(np.sin(q['t']*16+3*np.sin(q['x']*13))>.45)*.55);k=aaw(e-.0018,q);o=mix(o,lerp(C(base),C(line),.5),aaw(e-.0060,q)*.6);o=mix(o,line,k);sp=noise(q['P'],170,seed)>.93;o=mix(o,line,sp*1.);return dict(rgb=o*np.where((k>.5)|sp,.72,1.)[:,None],mat=np.where((k>.5)|sp,5,1),ink=.5,ao=.35)
    return f
def nyla():
    """NYLA, voice of the cowries: teal braids strung with shells, a veil of sea water, navy trousers with the tide at the hem"""
    SK=0x7a4a2e;A=0x1f8a8e;Y=0xe0b83a;W=0xf2eee4;NV=0x2f3048;TB=0x1d7f88
    def marks(x,y,z,col,A_):
        for i in range(3): col=mix(col,0xaef4f0,A_(np.hypot(np.abs(x)-.050-.0085*i,y+.024+.0035*i)-.0021+.0003*i))
        return mix(col,0xaef4f0,A_(np.hypot(x,y-.044)-.0024))
    s=Suit(SK,hair=0x176a74,iris=0x3a9a9a,browc=0x123c44,vis=dict(eh=(.0100,.0066),ew=.0234,tilt=.0062,inner=-.0030,brow=(.0140,.0180,.0430,.0330,.0690,.0265),jaw=.0672,chin=.0150,lash=.0054,wing=.0088,lips=(.0036,.0046)),face=dict(lip=0x8a3e3e,marks=marks),fem=True,head=1.13,leg=1.02)
    J=s.J;c=s.hc;KN=s.hd(0,.122,.082);s.hairset(KN+V(0,-.02,.05),KN+V(0,-.42,.12));s.crown((0,.112,.080),22,s.hairp(0x18707a,rows=22,hi=1.9),.010,.006);lp=s.hairp(0x1f8a92,hi=1.9);cy=steel(0xeee6d6,0xffffff,.002,wear=0,mat=2);rs=np.random.RandomState(1)
    K=KN+V(0,.040,.040);WK=lambda P:(lambda a:(1-a)[:,None]*s.w1(head=1)+a[:,None]*s.w1(head=.5,hair0=.5))(ss(.03,.12,np.linalg.norm(P-KN,axis=1)));s.tube([K+V(0,y,0) for y in (-.060,-.045,-.015,.022,.045,.055)],[.030,.054,.066,.056,.030,.004],s.hairp(0x166069,rows=9,hi=1.5),WK,10,'hair',name='bun',up=(1,0,0))
    for i in range(9): a=i*2.4;y=1-2*(i+.5)/9;n=V(math.cos(a)*math.sqrt(1-y*y),y,math.sin(a)*math.sqrt(1-y*y));t=norm(np.cross(n,V(.3,.6,.2)));s.braid([K+(n*math.cos(x)+t*math.sin(x))*.072*np.array([1,.92,1]) for x in np.linspace(-.95,.95,6)],.0200,lp,WK,(),taper=0,tail=0,i=i,m=3)
    for i in range(5): a=i*1.25+.5;s.tooth(K+V(math.sin(a)*.072,.012*(i%2),math.cos(a)*-.064),V(math.sin(a)*.3,1,-math.cos(a)*.3),.034,.0095,W,WK,flat=.6,bend=.05)
    for i in range(15):
        a=lerp(-1.55,1.55,(i%8)/7.)+(.2 if i>7 else 0);sx,cz=math.sin(a),math.cos(a);l=(.98 if i<8 else .74)+.14*rs.rand();o_=1. if i<8 else 1.10;q=[KN+V(sx*.035,-.01,.02),s.hd(sx*.106*o_,.035,.030+cz*.112*o_),s.hd(sx*.128*o_,-.085,.045+cz*.125*o_),V(sx*.165,1.62,.115+max(cz,0)*.075),V(sx*.180,1.62-l*.40,.150+max(cz,0)*.060),V(sx*.165+.012*math.sin(i*2),1.80-l,.160+max(cz,0)*.045)];q=[s.free(p_) for p_ in q];s.braid(q,.0185,lp,s.hairw(),(.45+.2*rs.rand(),.86),cuff=0xeee6d6,i=i,m=4,key='lb',nu=5,step=1.7)
    fw=s.frontw()
    for i,(x,ln,sw) in enumerate(((-.040,.250,-.056),(-.058,.170,-.040),(.042,.220,.054),(.060,.150,.038))): p=s.hd(x*.7,.098,-.062);q=[p+V(0,.01,.03),p,p+V(sw*.6,-.020,-.022),p+V(sw,-ln*.45,-.026),p+V(sw*1.05,-ln,-.012)];s.shared('fb',i,2,lambda **k:s.lock(q,.0092,s.locp(0x1f8a92),fw,6,9,tip=.6,dens=.9,**k));s.shared('fc',0,1,lambda **k:s._cuff(q,.72,.0092,cy,fw,l=.022,**k))
    s.cowries([(cast(s.vis.H,V(0,.080,.012)[None],norm(V(math.sin(a),0,-math.cos(a)))[None],.24,.022,.002)[0]*s.hh+c) for a in np.linspace(-1.2,1.2,11)],.0115,s.w1(head=1),n=10,raw=True,skin=False);s.both('ear','head',s.hd(.098,-.034,.004));e0=s.hd(.101,-.040,.002);s.on('AB',lambda:s.tooth(e0,V(.1,-1,-.05),.062,.0165,W,s.w1(earA=1),flat=.55,bend=.05))
    # ---- skin, wraps, trousers with the tide
    s.bust();s.arms();s.mitts();s.legwrap(0xece4d6,.14,.42);s.sandal(sole=0x6a4a2a,strap=0xc89a3a)
    def trs(q):
        P=q['P'];a=legang(P);y=P[:,1];o=fill(len(y),NV);x=a*1.27;d=np.full(len(y),9.)
        for j,(yy,r) in enumerate(((.560,.026),(.612,.020))): u=((x*.9+.5*j)%1-.5)*.175;v=y-yy-.014;rr=np.hypot(u,v);t=np.arctan2(v,u)/(2*np.pi);d=np.minimum(d,np.where(rr<r,np.abs(((rr/(r*.45)-t)%1)-.5)*r*.45-.0023,9.));d=np.minimum(d,np.abs(np.maximum(np.abs(rr-r*1.0),-(v+.4*r)))-.0021);d=np.minimum(d,np.abs(y-yy+.018-.007*np.sin(x*12.56))-.0019)
        d=np.minimum(d,np.abs(y-.655-.005*np.sin(x*25))-.0012);return mix(o,0x66d8d0,aaw(d,q))
    s.pants(trs,.455,1.45,seed=2);s.legring(fab(mul(NV,.85),folds=.6),.440,.472,.0205,.009)
    # ---- white halter, shells
    s.top(fab(W,trim=0xcfc6b8,tw=.0055,folds=1.1,dirs=(1.,.2)),lambda a:1.462-.014*np.exp(-((np.abs(a)-.38)/.25)**2),lambda a:1.640-.105*np.exp(-(a/.16)**2)-.045*ss(.7,1.9,np.abs(a)),None,.0110,nu=38,nv=8,inner=False,name='halter');s.yoke(.108,.012,fab(W,trim=0xcfc6b8,tw=.003,folds=.3),.0060,.005,-.74,.60,.090,.095,mat='cloth',name='halterstrap')
    N1=[s.at(a,h_,.012)[0] for a,h_ in ((1.05,1.772),(.80,1.715),(.48,1.640),(.16,1.580),(0,1.570),(-.16,1.580),(-.48,1.640),(-.80,1.715),(-1.05,1.772))];s.cowries(N1,.0135,n=17);N2_=[s.at(a,h_,.010)[0] for a,h_ in ((.80,1.768),(.50,1.728),(.20,1.700),(0,1.693),(-.20,1.700),(-.50,1.728),(-.80,1.768))];s.beads(N2_,.0075,[W,Y,0x3aa8a8],n=24)
    # ---- the veil of water: from the elbows, and from the shoulders down the back
    wp=waterp();s.bigsleeve(wp,.150,.590,.070,.155,2.3,.60,lining=waterp(0x9ad8f6,0x6ab4ea,seed=5),nu=22,nv=11,point=.16,fold=.016,name='veilsleeve');s.cape(waterp(seed=7),lambda t:.415+.08*np.cos(t*5),lambda y:1.42-.10*ss(1.6,1.2,y),1.735,.62,.036,7,ragged=.030,off=.020,thick=.006,lining=waterp(0x9ad8f6,0x6ab4ea,seed=8),seed=3,nu=30,nv=12,name='veil')
    for q in (0,): s.ring(fab(W,folds=.4),.640,.672,.0110,.007,name='cuffshell');s.ring(gold(.003),.690,.710,.0080,.007,mat='metal',name='bangle');s.ring(gold(.003),.722,.738,.0070,.006,mat='metal',name='bangle2');s.ring(gold(.0025),.120,.135,.0060,.006,mat='metal',name='armlet')
    # ---- waist: wraps of teal, bands of gold, strings of cowries
    s.tailbone(1.225);lin=fab(0x12555c,folds=.6)
    s.skirt(fab(A,trim=Y,tw=.009,folds=1.2,seed=4,over=both_(ripple(A,0x9aece4,.055),lambda q,o:o)),1.252,lambda a:.800+.15*np.cos(a+.9),.20,4.30,.46,.012,.022,8,nu=28,nv=10,lining=lin);s.skirt(fab(0x24a09c,trim=Y,tw=.010,folds=1.1,seed=6),1.258,lambda a:1.020-.12*np.sin(a*1.0),-1.9,1.3,.40,.024,.014,9,nu=24,nv=7,lining=lin,name='shortwrap')
    s.obi(fab(A,trim=Y,tw=.006,folds=1.2,dirs=(1.,.15)),1.275,.030,.026,thick=.012);s.belt(fab(0x4a3428,trim=0x7a5a40,tw=.004,folds=0,mat=2),1.238,.018,.050,.010);s.buckle(CARVED('wave',0xe8dcc4,0x3a7a80,0xfff4e0),.042,.030,1.240,.10,.004);s.pouch(-.92,1.150,.050,.052,.030,0x5a4434,out=.052,W=s.w1(hips=.5,legB=.5))
    s.panel(fab(both_zig2(A,Y),trim=Y,tw=.008,folds=.9),.44,.062,1.250,.760,.040,.06,.10,lining=lin)
    for k,(y,o_) in enumerate(((1.105,.060),(1.040,.072),(.975,.086))): s.cowries([s.rim(-.95+.08*k,1.215,.066),s.rim(-.62,(1.215+y)/2-.02,o_+.010),s.rim(-.18,y,o_+.020),s.rim(.26,(1.215+y)/2-.01,o_+.010),s.rim(.55-.08*k,1.215,.066)],.0135,s.hangw(.1,1.23),n=13-k,skin=False)
    for a in (.34,-.20): s.tooth(s.rim(a,1.205,.072),V(0,-1,-.1),.055,.0170,W,s.hipw(1.2),flat=.5)
    return s
def both_zig2(a,b): return lambda q:mix(ripple(a,0xb8f4ec,.060)(q,fill(len(q['s']),a)),b,aaw(np.abs(q['t']-q['Lv']*.80)-.008,q))
def malik():
    """MALIK, trident archer: a navy field jacket, straps and pouches, a quiver of blue fletching, locs dipped in gold"""
    SK=0x7c4a2a;N=0x2c3154;K=0x1f2238;Y=0xf2c02a;LE=0x5a4632
    def marks(x,y,z,col,A): col=mix(col,0xd09070,A(stroke(x,y,[(.030,.064),(.040,.040),(.046,.026)],.0016,.0006)));return mix(col,0xd09070,A(stroke(x,y,[(.052,-.010),(.055,-.026)],.0014,.0005)))
    s=Suit(SK,hair=0x201715,iris=0x4a6ad0,browc=0x140f0e,vis=dict(eh=(.0080,.0058),ew=.0212,tilt=.0062,inner=-.0050,brow=(.0095,.0065,.0420,.0285,.0700,.0255),browh=.0104,jaw=.0775,chin=.0220,frown=.0018,mouth=(-.0700,.0225)),face=dict(beard=(goatee(),),marks=marks,wrinkle=.7),sw=.226,bulk=1.0,head=1.13)
    J=s.J;KN=s.hd(0,.146,.052);s.hairset(KN+V(0,.02,.05),KN+V(0,-.1,.2),KN);s.crown((0,.140,.052),22,s.hairp(rows=22,hi=1.6),.009,.006);top=lambda P:(lambda a:(1-a)[:,None]*s.w1(head=1)+a[:,None]*s.w1(hair2=1))(ss(.02,.10,np.linalg.norm(P-KN,axis=1)))
    lp=s.locp(0x2a1e1a,tip=0xe8bc48,ts=(.52,.66));s.tail(KN,(.12,.85,.40),32,.285,.0162,lp,1.35,(.12,-.05,.30),.42,.0,.05,5,W=top,seg=7,flat=.95,vary=.35,pts=6,prof=([0,.1,.85,1],[.8,1.05,.95,.45]),key='tl',m=6)
    n_=norm(V(0,.9,.35));e1=norm(np.cross(n_,V(1,0,0)));e2=np.cross(n_,e1);s.surf(np.array([[KN+n_*o+(e1*math.cos(x)+e2*math.sin(x))*r_ for x in np.linspace(0,2*np.pi,15)] for o,r_ in ((-.018,.036),(-.014,.043),(.006,.042),(.011,.034))]),fab(Y,folds=.5,stitch=False),s.w1(hair2=.3,head=.7),KN,'cloth',wrap=True,name='tie');s.earrings('ring',GOLD,.017)
    # ---- arms, legs
    s.arms(t0=.22);s.throat(1.74);s.ring(fab(0x2a2a34,folds=.4,trim=0x4c4c5c,tw=.004,mat=2,over=lambda q,o:mix(o,0x7a5e40,aaw(np.abs((q['t']/.046)%1-.5)*.046-.0050,q))),.445,.735,.0090,.007,n=7,name='bracer');s.mitts(wrapglove(0x2a2a34))
    def trs(q): P=q['P'];a=(legang(P)-1.45)*.11;y=P[:,1];o=fill(len(y),N);bx=np.maximum(np.abs(a)-.046,np.abs(y-.850)-.062);o=mix(o,mul(N,1.16),aaw(bx,q));o=mix(o,K,aaw(np.abs(bx)-.0015,q));o=mix(o,mul(N,1.30),aaw(np.maximum(np.abs(a)-.050,np.abs(y-.898)-.017),q));o=mix(o,K,aaw(np.abs(np.maximum(np.abs(a)-.050,np.abs(y-.898)-.017))-.0014,q));o=mix(o,Y,aaw(np.hypot(a,y-.890)-.0045,q));return mix(o,K,aaw(np.abs(np.abs(a-.085)-.0)-.0010,q))
    s.pants(trs,.400,1.10,seed=5);s.legring(fab(K,folds=.5),.385,.418,.0180,.009);s.legring(fab(Y,folds=.2,trim=mul(Y,1.2),tw=.003),.352,.374,.0135,.006);s.legties(.363,K,.036);s.legwrap(fab(0x353c66,folds=.9,stitch=False,dirs=(1.,.1)),.13,.375);s.sandal(sole=0x1c2036,strap=0x2a3054)
    s.lplate(1.0,g([0,.5,1],[.650,.635,.590]),g([0,.6,1],[.470,.485,.520]),.034,7,6,.013,steel(0x5a607a,0x9aa2c0,.009,seed=2),q='B',ridge=.010,name='kneeplate',bw=.010,sdf=s.Pn);[s.legring(fab(LE,trim=0x86694a,tw=.003,folds=0,mat=2),y,y+.026,.0075,q=q,sdf=s.Pn,nu=20) for y,q in ((.800,'A'),(.900,'A'),(.880,'B'))];p,_=s.legr(np.array([.835]),np.array([1.45]),.018,s.Pn);s.pouch(0,0,.042,.060,.028,0x5a4a3c,W=s.w1(legA=1),c=p[0,0]*V(1,1,1) if 0 else V(-1,1,1)*0+p[0,0],yaw=1.45)
    # ---- jacket
    def jk(q,o):
        P=q['P'];x,y=P[:,0],P[:,1];fr=P[:,2]<.02;o=mix(o,K,aaw(np.abs(x+.010)-.0016,q)*fr);o=mix(o,mul(N,1.35),aaw(np.abs(np.abs(x+.010)-.012)-.0008,q)*fr)
        for y_ in (1.66,1.58,1.50,1.42,1.34): o=mix(o,0xa8adc8,aaw(np.hypot(x+.010,y-y_)-.0048,q)*fr)
        for sg in (1,-1): b=np.maximum(np.abs(x-sg*.088)-.038,np.abs(y-1.520)-.032);o=mix(o,mul(N,1.15),aaw(b,q)*fr);o=mix(o,K,aaw(np.abs(b)-.0014,q)*fr);b=np.maximum(np.abs(x-sg*.088)-.041,np.abs(y-1.545)-.012);o=mix(o,mul(N,1.30),aaw(b,q)*fr);o=mix(o,K,aaw(np.abs(b)-.0013,q)*fr)
        o=mix(o,K,aaw(np.abs(y-1.625+.10*np.abs(x))-.0012,q)*(~fr));return crest(o,q,'trident',Y,(0,1.470),.110)
    s.top(fab(N,trim=mul(N,1.45),tw=.008,folds=1.1,seed=4,over=jk),1.16,1.768,None,.018,nu=40,nv=13,inner=False,thick=.010,fold=.006,sdf=s.Us,name='jacket');s.sleeve(fab(N,trim=Y,tw=.007,folds=1.1,ends=True,seed=3),-.03,.215,.014,fold=.5,nu=20);s.ring(fab(mul(N,1.2),folds=.4,trim=Y,tw=.005),.175,.225,.0250,.008,name='rolled')
    s.scarf(fab(0x343a66,folds=1.2,stitch=False,seed=5),.098,.040,1.792,2,.030)
    s.yoke(-.105,.0165,fab(LE,trim=0x86694a,tw=.004,folds=0,mat=2),.030,.008,-1.15,1.25,.060,.045,q='A',n=22);s.obi(fab(LE,trim=0x86694a,tw=.004,folds=0,mat=2),1.402,.013,.026,thick=.008,sdf=s.Us)
    p,D=s.at(-.10,1.612,.050,s.Us);s.plaque(p,D,.020,.024,steel(0x6a6f88,0xc8cce0,.005,wear=.2),s.w1(chest=1),low=1);p,D=s.at(-.46,1.600,.030,s.Us);s.plaque(p,D,.026,.017,steel(0xe0bc4a,0xffeaa0,.004,wear=0,mat=3,art=lambda q,o:carve(q,o,'trident',0x5a4416)),s.w1(chest=1),low=2)
    # ---- the quiver
    a_=V(.150,1.255,.200);b_=V(-.085,1.745,.225);d=norm(b_-a_);L=np.linalg.norm(b_-a_);W=s.w1(chest=1);s.tube([a_+d*L*t for t in (0,.02,.10,.5,.90,.97,1.)],[.030,.046,.050,.056,.062,.066,.062],fab(0x4a3626,folds=0,stitch=False,mat=2,over=lambda q,o:mix(mix(o,0x7a5c3c,aaw(np.abs(((q['v']*4)%1)-.5)*.13-.012,q)),Y,aaw(np.abs(q['v']-.93)*L-.012,q))),W,12,'leather',caps=(.6,0),name='quiver',low=3);s.surf(np.array([[b_+(norm(np.cross(d,V(0,0,1)))*math.cos(x)+np.cross(d,norm(np.cross(d,V(0,0,1))))*math.sin(x))*r for x in np.linspace(0,2*np.pi,13)] for r in (.060,.001)]),fab(0x1a1412,folds=0,stitch=False),W,b_-d,'leather',wrap=True,name='quivermouth',low=1)
    e1=norm(np.cross(d,V(0,0,1)));e2=np.cross(d,e1);rs=np.random.RandomState(2);ft=featherp(0x3a62e0,0x5a8af8,0xa8c8ff)
    for i in range(7):
        x=i*2.4;o=(e1*math.cos(x)+e2*math.sin(x))*(.034 if i else 0);l=.115+.045*rs.rand();s.tube([b_+o-d*.05,b_+o+d*l],.0042,fab(0x2a2430,folds=0,stitch=False),W,5,name='shaft',low=2);t=b_+o+d*(l-.075)
        for k in range(3): u=e1*math.cos(k*2.09+i)+e2*math.sin(k*2.09+i);s.leaf(t,t+d*.085+u*.012,.0190,ft,W,n=np.cross(d,u),nu=2,nv=4,bend=.0,cup=.0,key='fl',i=0,m=1,low=2)
    # ---- belt, pouches, the cloth of Barbados
    s.belt(fab(LE,trim=0x86694a,tw=.005,folds=0,mat=2),1.205,.026,.052,.012,sdf=s.Us);s.buckle(steel(0x6a6f88,0xc8cce0,.006,wear=.2,art=lambda q,o:carve(q,o,'trident',0x2a2e40)),.044,.032,1.205,0,.010)
    s.pouch(.80,1.150,.038,.044,.026,0x5a4a3c,out=.060);s.pouch(1.35,1.125,.044,.060,.030,0x5a4a3c,out=.060,W=s.w1(hips=.5,legA=.5));s.pouch(-.85,1.150,.040,.048,.028,0x5a4a3c,out=.060);s.pouch(-1.55,1.125,.046,.060,.030,0x5a4a3c,out=.060,W=s.w1(hips=.5,legB=.5));s.pouch(2.55,1.150,.052,.046,.030,0x5a4a3c,out=.050)
    s.flagcloth('barbados',.0,.074,1.200,.760,.060,.06,trim=0xf0e8d8,point=.05);s.skirt(fab(N,trim=mul(N,1.45),tw=.008,folds=.8,seed=9),1.215,1.075,.40,5.88,.36,.016,.010,9,nu=30,nv=5,lining=fab(K),name='jackethem')
    return s
def citadel(q):
    """the front cloth: lace above, a palm over the walls of a hill fort below"""
    o=lacep(0xefe8dc,0xc8bcd4,.030)(q);x=(q['u']-.5)*q['Lu'];y=q['Lv']-q['t']-.075;I=C(0x342a80);o=mix(o,0xefe8dc,aaw(np.maximum(np.abs(x)-.082,np.abs(y-.115)-.125),q));d=np.maximum(np.abs(np.abs(x)-.0)-.078,np.abs(y-.012)-.012)
    for cx,w,h in ((-.055,.016,.062),(0,.024,.046),(.055,.016,.062)): b=np.maximum(np.abs(x-cx)-w,np.abs(y-h/2)-h/2);c=np.maximum(np.abs(x-cx)-w-.003,np.abs(y-h-.004)-.004);b=np.minimum(b,np.maximum(c,.0022-np.abs(((x-cx)/.012)%1-.5)*.012));d=np.minimum(d,b)
    d=np.maximum(d,-np.maximum(np.abs(x)-.007,np.abs(y-.012)-.016));o=mix(o,I,aaw(d,q));tx=.012*np.sin((y-.03)*14)-.002;o=mix(o,I,aaw(np.maximum(np.abs(x-tx)-.0050+.012*(y-.04)*.3,np.abs(y-.105)-.065),q));cx,cy=.010,.170;dx,dy=x-cx,y-cy;R_=np.hypot(dx,dy);A=np.arctan2(dy,dx);d=np.full(len(x),9.)
    for a in (.15,.75,1.45,2.15,2.85,3.55,-.45): aa=(A-a+np.pi)%(2*np.pi)-np.pi+np.sign(math.cos(a))*R_*7.*abs(math.cos(a));d=np.minimum(d,np.maximum(np.abs(aa)*R_-.0085*np.sin(np.clip(R_/.066,0,1)*np.pi)**.6*(1-.35*(tri(R_*160)<.45)),R_-.066))
    return mix(o,I,aaw(d,q))
def solene():
    """SOLÈNE, seer of nine mirrors: an indigo head wrap, a robe of white embroidery and red cord, one long braid"""
    SK=0x7a4426;P0=0x3a2f7e;W=0xefe8dc;R0=0xc02a34;DP=0x241c56
    def marks(x,y,z,col,A): col=mix(col,0xf0e4e0,A(stroke(np.abs(x),y,[(.049,-.018),(.049,-.052)],.0013,.0005)));return mix(col,0xf0e4e0,A(np.hypot(np.abs(x)-.049,y+.058)-.0018))
    s=Suit(SK,hair=0x1f1614,iris=0x8a6ad8,browc=0x17100e,vis=dict(eh=(.0088,.0060),ew=.0232,tilt=.0060,inner=-.0030,brow=(.0140,.0180,.0430,.0325,.0690,.0255),jaw=.0668,chin=.0150,lash=.0058,wing=.0092,lips=(.0036,.0046)),face=dict(lip=0x7a2c36,marks=marks),fem=True,head=1.13)
    J=s.J;c=s.hc;h=s.hh
    # ---- the head wrap: a printed band, folds that rise and cross into a high knot
    s.scalp(rows=10,off=.004);wr=fab(P0,folds=1.6,stitch=False,seed=4,over=lambda q,o:mix(o,DP,(tri(q['s']*21+.5*np.sin(q['t']*22))<.16)*.8));WH=s.w1(head=1)
    s.hats([(.124,.0),(.146,.012),(.158,.045),(.158,.090),(.142,.135),(.105,.168),(.055,.185),(.004,.190)],wr,s.hd(0,.084,.034),(-.34,0,.05),WH,nu=24,shape=lambda x,i:1.0+.030*math.sin(x*5+i*.9)+.06*max(0,-math.cos(x))*(i>1),thick=.004,name='wrap',inner=False)
    s.band(fab(zigm(0x5a3a9a,0xd8486a,.030),trim=0xd8486a,tw=.004,folds=.3),.078,.024,.020,.22,thick=.009,bulge=.006,name='printband',nu=34)
    rolls=[([(-.112,.075,-.050),(-.070,.150,-.075),(.010,.205,-.050),(.085,.215,.020),(.100,.170,.090)],.036),([(.112,.075,-.050),(.070,.140,-.082),(-.015,.190,-.070),(-.085,.205,.010),(-.100,.165,.085)],.036),([(-.100,.120,.070),(-.050,.215,.050),(.020,.250,.020),(.070,.225,-.010)],.034),([(.080,.170,.080),(.030,.245,.070),(-.040,.255,.040),(-.080,.215,.0)],.032)]
    for i,(q,r) in enumerate(rolls): s.tube(curve([s.hd(*p) for p in q],12),r*np.array([.35,.8,1,1.05,1.1,1.1,1.1,1.05,1.05,1.,.95,.75,.35])*h[1] if hasattr(h,'__len__') else r,wr,WH,9,up=(0,1,.2),flat=.72,name='roll',caps=(.4,.4),shape=lambda v,b:1+.09*np.cos(b*4+v*7))
    s.tube([s.hd(*p) for p in ((-.030,.232,-.050),(.0,.262,-.030),(.035,.270,.0),(.050,.250,.040),(.030,.225,.070))],np.array([.012,.030,.036,.030,.012])*1.1,wr,WH,9,flat=.8,name='topknot',caps=(.4,.4))
    fw=s.frontw();s.earrings('hoop',GOLD,.036,.0058)
    s.hairset(s.hd(0,-.05,.115),V(.03,1.42,.20));B=[s.hd(0,-.005,.120),V(.012,1.735,.165),V(.040,1.56,.190),V(.062,1.34,.215),V(.066,1.12,.262),V(.055,.93,.300)];s.braid(B,.0400,s.hairp(0x271c19,hi=1.9),s.hairw(),(.42,.58,.74,.90),tail=.14,taper=.35,nu=7,step=1.2)
    # ---- skin, trousers
    s.bust(lo=1.5);s.arms(t0=.25);s.mitts();s.pants(0xe8e0d4,.400,1.62,seed=3);s.legring(fab(W,trim=0xb8aec4,tw=.004,folds=.7),.385,.425,.0220,.009,nu=20);s.legwrap(None,.13,.40);s.sandal(strap=0x4a3020)
    # ---- the robe
    def bd(q,o):
        P=q['P'];x,y=P[:,0],P[:,1];fr=P[:,2]<0;v=np.abs(x)-.020-.36*np.maximum(0,y-1.44)
        for sg,k in ((1,0),(-1,1)):
            d=(x*sg+.050)-(y-1.42)*.52;on=(fr&(y>1.26))*1.;b=np.abs(d)-.024;o=mix(o,W,aaw(b,q)*on);o=mix(o,R0,aaw(np.abs(np.abs(d)-.018)-.0024,q)*on);o=mix(o,0x3a3a9a,aaw(np.abs(((y+x*sg)/.026)%1-.5)*.026-.0035+99*(np.abs(d)>.010),q)*on)
        return crest(o,q,'hibiscus',0xd8404a,(0,1.480),.125)
    s.top(fab(P0,folds=1.1,trim=R0,tw=.006,seed=3,over=bd),1.24,lambda a:1.745-.055*np.exp(-(a/.30)**2),None,.013,nu=40,nv=13,inner=False,sdf=s.Us,name='bodice')
    slv=both_(blooms((0xc8323a,0xc8323a,0x3a3a9a),sz=.115,r=.040,seed=6),border(lambda q:lacep()(q),.045,0x8a80a8));s.bigsleeve(fab(W,trim=0xb8aec4,tw=.005,folds=.9,seed=5,ends=True,dirs=(.9,.3),over=slv),-.045,.600,.088,.165,1.9,.66,lining=fab(0x4a3f92,folds=.7),nu=26,nv=12,point=.12,fold=.011);s.ring(fab(W,folds=.3),.655,.690,.0070,.006,name='cuff');s.ring(gold(.003),.705,.722,.0070,.006,mat='metal',name='bangle')
    # ---- skirts: white lace under indigo, a flag at the front
    s.tailbone(1.24);lin=fab(0x2a2160,folds=.6);red=border(lambda q:mix(fill(len(q['s']),0xd8dcf0),R0,(tri(q['s']/.040)>np.abs(q['t']/.050-.5)*1.6+.18)),.050,R0)
    s.skirt(fab(lacep(sz=.030),trim=0xb8aec4,tw=.005,folds=1.,seed=7,ao=.7),1.262,lambda a:.640-.06*np.cos(a*2),.30,5.98,.40,.006,.018,9,nu=32,nv=11,lining=fab(0xc8bfd0),W=s.robew(1.24),name='lace')
    s.skirt(fab(P0,trim=R0,tw=.007,folds=1.2,seed=9,over=both_(blooms((0xc8323a,0xe8dcd8),leafc=0x6a5cc0,sz=.19,r=.050,seed=3,when=lambda q:(q['Lv']-q['t']>.075)*1.),red),ao=.8),1.268,lambda a:.420-.07*np.cos(a*2),.78,2*np.pi-.78,.56,.024,.030,9,nu=40,nv=14,lining=lin,W=s.robew(1.24),name='over')
    s.skirt(fab(P0,trim=R0,tw=.007,folds=1.,seed=10),1.272,lambda a:1.010-.05*np.cos(a*3),.55,2*np.pi-.55,.42,.036,.014,9,nu=30,nv=6,lining=lin,name='peplum')
    s.obi(fab(R0,folds=1.4,stitch=False,dirs=(1.,.12),trim=0x7a141e,tw=.004),1.325,.040,.020,thick=.013);s.obi(fab(0xd84450,folds=1.1,stitch=False,dirs=(1.,.12)),1.275,.018,.032,thick=.010)
    s.panel(fab(citadel,trim=R0,tw=.012,folds=.7,seed=2,over=border(zigm(R0,W,.030),.034,P0)),-.05,.108,1.262,.560,.050,.10,lining=lin,nu=12,nv=14)
    a=np.linspace(-np.pi,np.pi,49);RP=np.array([s.tor(np.array([x]),np.array([1.318+.004*math.sin(x*3)]),.040)[0][0] for x in a]);RP[-1]=RP[0];s.rope(RP,.0110,0xe0505a,s.hipw(1.31),raw=True,name='cord');q,D=s.at(.36,1.318,.052);s.knot(q,D,.0110,0xe0505a,s.hipw(1.31),1.25);s.place['cordA']=('hips',q+V(0,-.02,-.01));s.cordtail(q+V(.014,-.024,-.010),D,.190,.0100,0xd04040,'cordA',.010,GOLD,.110,R0);s.cordtail(q+V(-.018,-.022,-.010),D,.270,.0100,0xd04040,'cordA',-.010,GOLD,.110,R0)
    q,D=s.at(-.48,1.318,.052);s.place['cordB']=('hips',q+V(0,-.02,-.01));s.cordtail(q,D,.230,.0100,0xd04040,'cordB',-.008,GOLD,.110,R0)
    s.pouch(1.05,1.130,.040,.048,.026,0x4a4450,out=.090);s.pouch(1.50,1.110,.036,.052,.026,0x4a4450,out=.095,W=s.w1(hips=.5,legA=.5))
    for (pts,r,pal,n) in (([(.90,1.768),(.62,1.690),(.28,1.615),(0,1.590),(-.28,1.615),(-.62,1.690),(-.90,1.768)],.0085,[0xe8b840,0xd8d0c0,0x7a3a2a],30),([(.80,1.772),(.50,1.730),(.20,1.700),(0,1.694),(-.20,1.700),(-.50,1.730),(-.80,1.772)],.0075,[0xc8323a,0x4a62c0,0xe8b840],26)): s.beads([s.at(a_,h_,.026)[0] for a_,h_ in pts],r,pal,n=n,skin=False)
    return s
def straw(q): # woven palm: rings of plait, each strand slanted the other way
    a=q['u'];w=q['t']/.0165;i=np.floor(w);z=(a*46+(i%2)*.5+(w%1)*np.where(i%2>0,.9,-.9))%1;o=fill(len(a),0xd0a45a)*(.92+.16*hsh(np.floor(a*46)+i*7,3))[:,None];o=mix(o,0x9a6a30,np.abs(z-.5)>.40);o=mix(o,0x8a5c28,(w%1)<.13);return mix(o,0xf0d08a,(np.abs(z-.36)<.09)*((w%1)>.35)*.8)
def rafael():
    """RAFAEL, cutter of the cane: straw hat, red scarf, a work jacket the vines have started to climb"""
    SK=0xa8683e;O=0x55602f;Br=0x4a3426;CR=0xe8dcc4;R0=0xb8242c
    s=Suit(SK,hair=0x17110f,iris=0x6a8a2c,browc=0x120d0c,vis=dict(eh=(.0084,.0058),ew=.0212,tilt=.0046,inner=-.0026,brow=(.0125,.0135,.0420,.0300,.0690,.0250),browh=.0096,jaw=.0770,chin=.0215,frown=-.0034,mouth=(-.0700,.0240)),face=dict(beard=(goatee(),),wrinkle=.6),sw=.230,bulk=1.02,head=1.13)
    J=s.J;c=s.hc;s.scalp(rows=10,off=.004);s.curls(52,.0185,.018,s.locp(0x211815),-.10,.55,4,.0,1.0,s.hairw(),6,7,ymax=.02);fw=s.frontw()
    for i,(x,y1,sw,r) in enumerate(((-.050,.020,-.026,.0135),(-.026,.032,-.022,.0140),(.004,.030,.018,.0135),(.034,.024,.026,.0135),(.060,-.002,.024,.0125),(-.068,-.006,-.016,.0125))): s.clump([s.hd(x*.8,.092,-.070),s.hd(x,.078,-.104),s.hd(x+sw*.6,.056,-.120),s.hd(x+sw,y1+.014,-.112),s.hd(x+sw*.55,y1+.002,-.108)],r,s.hairp(0x211815),fw,7,6,.7,up=(1,0,0),key='fr',i=i,m=3,prof=([0,.15,.5,.8,1],[.7,1.,1.1,.8,.25]))
    # ---- the hat
    HC=s.hd(0,.072,.034);tl=(.26,0,.09);wv=lambda x,i:1+(.022*math.sin(x*3+1)+.012*math.sin(x*7))*(i<4)+(.016*math.sin(x*29)*(i==0));pr=[(.345,-.030),(.300,-.012),(.240,.004),(.180,.014),(.150,.020),(.146,.040),(.143,.085),(.128,.128),(.095,.152),(.050,.162),(.003,.165)]
    s.hats(pr,lambda q:dict(rgb=straw(q),mat=np.full(len(q['u']),2),ao=.6),HC,tl,nu=34,shape=wv,thick=.007,lining=lambda q:dict(rgb=straw(q)*.62,mat=np.full(len(q['u']),2),ao=.4),name='hat',ldens=.7,fine=True);s.hats([(.156,.022),(.157,.030),(.155,.052),(.152,.056)],fab(R0,folds=.8,stitch=False,dirs=(1.,.1)),HC,tl,nu=26,thick=.003,name='hatband',inner=False)
    # ---- skin and legs
    s.arms(t0=.34);s.mitts();s.throat(1.70);s.ring(fab(0x3a2820,trim=0x6a5042,tw=.003,folds=0,mat=2),.655,.690,.0070,.006,name='cuffA');s.ring(rope_paint(0xc8a868),.705,.728,.0070,.007,name='cuffB')
    def trs(q): P=q['P'];a=(legang(P)-1.45)*.115;y=P[:,1];o=fill(len(y),Br);bx=np.maximum(np.abs(a)-.054,np.abs(y-.830)-.072);o=mix(o,mul(Br,1.14),aaw(bx,q));o=mix(o,mul(Br,.55),aaw(np.abs(bx)-.0016,q));f=np.maximum(np.abs(a)-.058,np.abs(y-.892)-.020);o=mix(o,mul(Br,1.28),aaw(f,q));o=mix(o,mul(Br,.55),aaw(np.abs(f)-.0015,q));return mix(o,0xd0a45a,aaw(np.hypot(a,y-.884)-.0050,q))
    s.pants(trs,.410,1.32,seed=6);s.legring(fab(mul(Br,.85),folds=.7),.394,.430,.0200,.009);s.legwrap(0xdccdae,.13,.42);s.sandal(strap=0x3a2820)
    # ---- shirt, jacket
    s.top(fab(CR,folds=1.1,trim=0xb8a888,tw=.006,seed=2),1.20,lambda a:1.735-.060*np.exp(-(a/.28)**2),None,.010,nu=34,nv=12,inner=False,fold=.004,name='shirt')
    def jk(q,o):
        P=q['P'];x,y=np.abs(P[:,0]),P[:,1];fr=P[:,2]<.02
        b=np.maximum(np.abs(x-.112)-.036,np.abs(y-1.500)-.034);o=mix(o,mul(O,1.14),aaw(b,q)*fr);o=mix(o,mul(O,.5),aaw(np.abs(b)-.0015,q)*fr);b=np.maximum(np.abs(x-.112)-.040,np.abs(y-1.528)-.013);o=mix(o,mul(O,1.28),aaw(b,q)*fr);o=mix(o,mul(O,.5),aaw(np.abs(b)-.0014,q)*fr);o=mix(o,mul(O,.5),aaw(np.abs(y-1.625+.08*x)-.0013,q)*(~fr));return crest(o,q,'butterfly',CR,(0,1.480),.115)
    s.top(fab(O,trim=mul(O,1.35),tw=.010,folds=1.2,seed=7,over=jk),lambda a:1.110+.02*np.cos(a*2),1.768,lambda h_:.44+1.4*np.maximum(0,h_-1.62)+.25*np.maximum(0,1.45-h_),.030,nu=40,nv=13,thick=.012,fold=.008,lining=fab(mul(O,.55),folds=.6),sdf=s.Us,name='jacket')
    def slv(q):
        P=q['P']-J['shoulderA'];t=P@s.hu;r=P-s.hu*t[:,None];a=np.arctan2(r@s.hb,r@s.hf)-1.35;u=a*.085/.042;v=(.165-t)/.027;o=fill(len(t),O);m=aaw(np.maximum(np.abs(u)-1,np.abs(v)-1)*.03,q);f=flag('cuba')(-u,v);return o*(1-m[:,None])+f*m[:,None]
    s.sleeve(fab(slv,folds=1.3,stitch=False,seed=5,dirs=(.95,.3)),-.04,.330,.026,fold=1.1,nu=22);s.ring(fab(mul(O,1.18),folds=.7,trim=mul(O,1.5),tw=.005),.300,.372,.040,.013,nu=20,flare=.004,name='rolled',inner=True)
    s.strip([(1.30,1.30),(.95,1.40),(.45,1.53),(0,1.600),(-.40,1.668)],.0160,fab(0x4a3424,trim=0x7a5a3c,tw=.004,folds=0,mat=2),.018,.007)
    # ---- scarf
    s.scarf(fab(R0,folds=1.5,stitch=False,seed=3,over=lambda q,o:mix(o,0x7a1420,(tri(q['s']*17+.4*np.sin(q['t']*30))<.14)*.8)),.112,.050,1.785,2,.044);rd=fab(R0,folds=1.2,trim=0xe06a5a,tw=.005,lining=None) if 0 else fab(R0,folds=1.2,trim=0xe06a5a,tw=.005)
    s.place['cape0']=('chest',V(-.05,1.745,.135));s.place['cape1']=('cape0',V(-.09,1.50,.20));wt=lambda P:(lambda a,b:s.w1(chest=1)*(1-a)[:,None]+(s.w1(cape0=1)*(1-b)[:,None]+s.w1(cape1=1)*b[:,None])*a[:,None])(ss(1.76,1.66,P[:,1]),ss(1.56,1.44,P[:,1]))
    for i,(x,l,w) in enumerate(((-.055,.46,.056),(-.100,.36,.048))):
        U=np.linspace(-1,1,7);v=np.linspace(0,1,10)[:,None];y=1.775-l*v;P=np.stack([x-.10*v*(1+.5*i)+U*w*(.55+.6*v),y-.030*np.abs(U)*v,.140+.085*v**.7+.012*np.sin(U*4+v*7+i)+.012*i],-1);s.sheet(P,.007,rd,wt,np.zeros(P.shape)+V(0,0,1),name='scarftail',lining=fab(0x8a1820,folds=.8),ldens=.5)
    # ---- belt: pouches, a gourd in its net, coils of rope
    s.belt(fab(0x4a3424,trim=0x7a5a3c,tw=.005,folds=0,mat=2),1.198,.024,.050,.011);s.buckle(CARVED('butterfly'),.042,.032,1.198,0,.004);s.pouch(.55,1.140,.040,.048,.026,0x6a4e38,out=.056);s.pouch(-.55,1.140,.036,.046,.026,0x6a4e38,out=.056)
    g_=s.rim(1.18,1.060,.130);WG=s.w1(hips=.45,legA=.55);net=lambda q:dict(rgb=mix(lerpc(q,0xb87a30,0xd89a48,ss(.1,.7,q['v'])),0x5a3818,(np.minimum(tri(q['u']*7+q['v']*5),tri(q['u']*7-q['v']*5))<.15)),spec=.45);s.tube([g_+V(0,y,0) for y in (-.072,-.058,-.020,.022,.050,.066,.086,.108,.122,.130)],[.012,.046,.068,.058,.034,.028,.038,.032,.017,.016],net,WG,12,'leather',name='gourd',low=3,caps=(.4,0));s.tube([g_+V(0,.126,0),g_+V(0,.152,0)],[.0135,.0110],fab(0x8a5a30,folds=0,stitch=False),WG,7,name='cork',caps=(.2,.4),low=2);s.rope([s.rim(1.18,1.205,.070),g_+V(0,.10,-.034),g_+V(.0,.075,-.036)],.0055,0xd8c08a,WG,8,name='gourdcord',low=2)
    for k in range(4): s.rope([s.rim(-.95-.05*k,1.205,.066),s.rim(-1.15,1.02-.05*k,.095+.016*k),s.rim(-1.55,.855-.045*k,.115+.016*k),s.rim(-1.95,1.00-.05*k,.095+.012*k),s.rim(-2.15-.05*k,1.205,.066)],.0120,0xcaa868,s.hangw(-1.5,1.22),26,name='coil',nu=6)
    s.rope([s.rim(a_,1.186+.004*math.sin(a_*4),.078) for a_ in np.linspace(-1.05,-2.05,8)],.0120,0xcaa868,s.hipw(1.2),12,name='coilwrap',nu=6)
    # ---- the vine
    rs=np.random.RandomState(4);gp=lambda a,b:lambda q:dict(rgb=mix(lerpc(q,mul(a,.75),b,ss(0,.8,q['v'])),mul(a,1.7),(np.abs(q['u']-.5)<.05)|((tri(q['v']*5-np.abs(q['u']-.5)*2)<.12)*(np.abs(q['u']-.5)<.42))),spec=.3);G1=gp(0x4a8424,0x6cb034);G2=gp(0x5a9a2a,0x8cc83c)
    def vine(pts,W,n,sz,sd):
        cc=curve(pts,n);s.rope(cc,.0065,0x5a7a2a,W,raw=True,nu=5,name='vine',low=2)
        for i,p in enumerate(cc[1:]):
            for k in range(2 if i%2 else 1): d=norm(V(rs.normal(0,.7),rs.normal(-.15,.5),0)+norm(p*[1,0,1])*.75);l=sz*(.8+.5*rs.rand());s.leaf(p,p+d*l,l*.36,(G1,G2)[i%2],W,n=norm(V(d[0]*.2,.8,d[2]*.2)+norm(p*[1,0,1])*.5),nu=2,nv=5,bend=.25,cup=.20,key='lf%d'%(i%2),i=0,m=1,low=3 if i%2 else 2)
    vine([s.at(a_,h_,.040,s.Us)[0] for a_,h_ in ((.62,1.720),(.95,1.752),(1.55,1.745),(2.05,1.690),(2.35,1.560),(2.45,1.420),(2.30,1.270),(2.10,1.160))],s.fig.torso,15,.080,1);vine([s.rim(.88,1.200,.075),s.rim(.80,1.05,.100),s.rim(.92,.90,.115),s.rim(.84,.74,.125),s.rim(.92,.60,.130)],s.hangw(.85,1.22),10,.085,2)
    s.earrings('ring',GOLD,.013);return s
def suntri(W,Y): # white and gold triangles
    def f(q): x,y=q['s']/.044,q['t']/.060;t=tri(x);o=fill(len(x),W);o=mix(o,Y,t>np.abs(y-.5)*1.7+.12);o=mix(o,W,t>np.abs(y-.5)*1.7+.44);return mix(o,Y,t>np.abs(y-.5)*1.7+.70)
    return f
def aaliyah():
    """AALIYAH, crown of noon: white lacquer edged in gold, braids tied high with gold cuffs, sun marks on the skin"""
    SK=0x8a522e;W=0xf0ebe2;Y=0xe0a832;BK=0x28232c
    def marks(x,y,z,col,A):
        for i in range(3): col=mix(col,0xffd870,A(np.hypot(np.abs(x)-.046-.0095*i,y+.021+.0015*i)-.0023+.0003*i))
        return mix(col,0xffd870,A(np.minimum(np.hypot(x,y-.044)-.0032,np.maximum(np.abs(x)*3-np.abs(y-.058)*-1-.0125,np.abs(y-.058)-.0065))))
    s=Suit(SK,hair=0x231714,iris=0xe8a020,browc=0x1a110f,vis=dict(eh=(.0092,.0060),ew=.0234,tilt=.0070,inner=-.0036,brow=(.0140,.0165,.0430,.0320,.0700,.0260),jaw=.0670,chin=.0152,lash=.0056,wing=.0095,lips=(.0036,.0046)),face=dict(lip=0x94483a,marks=marks),fem=True,head=1.12,leg=1.05)
    J=s.J;KN=s.hd(0,.136,.090);s.hairset(KN+V(0,.02,.06),KN+V(0,-.38,.17));s.crown((0,.126,.090),26,s.hairp(rows=26,hi=1.8),.010,.0065);gp=gold(.004);n_=norm(V(0,.6,.8));e1=V(1,0,0);e2=np.cross(n_,e1)
    s.surf(np.array([[KN+n_*o+(e1*math.cos(x)+e2*math.sin(x))*r_ for x in np.linspace(0,2*np.pi,17)] for o,r_ in ((-.026,.040),(-.022,.052),(-.004,.056),(.014,.052),(.020,.042))]),steel(Y,0xffe9a8,.005,wear=0,art=lambda q,o:mix(o,mul(Y,.5),aaw(np.abs(((q['s']/.022)%1)-.5)*.022-.0022,q)*(q['e']>.010))),s.w1(head=.8,hair0=.2),KN,'metal',wrap=True,name='tie');lp=s.hairp(0x2a1c18,hi=1.9);rs=np.random.RandomState(5)
    for i in range(16):
        a=i*2.4;r=.034*math.sqrt((i+.5)/16);b=KN+e1*math.cos(a)*r+e2*math.sin(a)*r+n_*.010;sx=((i%8)-3.5)/3.5;l=.78+.36*rs.rand();bk=.02*(i%3);q=[b,b+n_*.070+V(sx*.020,.018,0),b+V(sx*.065,.020,.150+bk),b+V(sx*.110,-.14,.185+bk),b+V(sx*.135,-.40,.175+bk),b+V(sx*.135+.02*math.sin(i),-l,.150+bk)];q=[s.free(p_) for p_ in q];s.braid(q,.0190,lp,s.hairw(),(.40+.22*rs.rand(),.80,.93),cuff=0xe8b040,i=i,m=4,key='lb',nu=5,step=1.7)
    fw=s.frontw()
    for i,(x,ln,sw) in enumerate(((-.056,.200,-.046),(.056,.180,.046))): p=s.hd(x*.8,.090,-.066);q=[p+V(0,.01,.03),p,p+V(sw*.6,-.020,-.022),p+V(sw,-ln*.45,-.024),p+V(sw*1.05,-ln,-.010)];s.shared('fb',i,2,lambda **k:s.lock(q,.0080,s.locp(0x2a1c18),fw,6,9,tip=.6,dens=.9,**k));s._cuff(q,.80,.0082,gp,fw,l=.022)
    s.earrings('hoop',0xe8b040,.030,.0056)
    # ---- skin with sun marks
    def ink(q,o,part):
        P=q['P'];x,y=np.abs(P[:,0]),P[:,1]
        if part=='arm': t=(P-J['shoulderA'])@s.hu;d=np.abs(((t-.345)/.030)%1-.5)*.030-.0022;return mix(o,0xf4c458,aaw(d,q)*(np.abs(t-.375)<.030))
        fr=P[:,2]<-.02;d=np.abs(x-.040-.42*np.abs(y-1.350))-.0024;d=np.minimum(d,np.abs(x-.066-.42*np.abs(y-1.350))-.0017);d=np.maximum(d,np.abs(y-1.350)-.070);d=np.minimum(d,np.abs(np.hypot(x,y-1.660)-.018)-.0018);return mix(o,0xf4c458,aaw(d,q)*fr)
    s.ink_=ink;s.bust();s.arms();s.mitts();la=lambda sd,**k:steel(W,0xe8b848,.0075,seed=sd,wear=.12,mat=2,dark=.80,streak=.4,**k)
    # ---- legs: black leggings, white greaves
    s.tight(BK,.145,.007,trim=0x4a4250,tw=.006,nv=20) if 0 else s.pants(BK,.150,.0,1.26,True,.20,trim=0x4a4250,tw=.006,nv=20,nu=18);s.sandal(sole=0x7a5a34,strap=0xe8e0d0)
    ch=lambda q,o:mix(o,Y,aaw(np.abs(((q['t']+np.abs(q['x'])*.8)/.070)%1-.5)*.070-.0028,q)*(q['e']>.012)*(q['v']>.18))
    s.lplate(1.30,g([0,.5,1],[.640,.600,.540]),g([0,.6,1],[.150,.165,.210]),.016,9,11,.011,la(1,art=ch),ridge=.010,name='greave',bw=.009,rise=.004);s.lplate(1.10,g([0,.5,1],[.735,.700,.645]),g([0,.6,1],[.560,.575,.605]),.024,8,6,.012,steel(Y,0xfff0b8,.007,wear=0,art=lambda q,o:mix(o,mul(Y,.55),aaw(np.abs(np.hypot(q['x'],q['t']-.085)-.024)-.0020,q))),ridge=.014,name='kneeplate',bw=.009,rise=.004)
    # ---- breastplate
    def br(q,o): x,y=np.abs(q['P'][:,0]),q['P'][:,1];d=np.abs(y-1.578+.50*np.abs(x-.070))-.0024;f=q['P'][:,2]<0;return crest(mix(o,Y,aaw(d,q)*f),q,'sun',Y,(0,1.575),.075)
    s.top(la(3,art=br),lambda a:1.478-.020*np.exp(-((np.abs(a)-.38)/.24)**2)+.02*ss(1.,2.2,np.abs(a)),lambda a:1.665-.085*np.exp(-(a/.22)**2)-.050*ss(.8,1.9,np.abs(a)),None,.0140,nu=40,nv=8,mat='leather',fold=0,name='breastplate',inner=False,thick=.011);s.yoke(.092,.013,la(5),.0085,.007,-.74,.62,.082,.080);p,D=s.at(0,1.560,.026);s.gem(p,D,(0,1,0),.014,.019,.010,gp,steel(0xf07a1a,0xffe0a0,.002,wear=0),s.w1(chest=1))
    s.pauldron(la(7,art=ch),2,'A',.98,1.25,grow=.012,thick=.010,bw=.0095,mat='leather');s.ring(fab(BK,trim=Y,tw=.004,folds=0),.225,.285,.0060,.006,name='armband')
    s.aplate(np.pi/2,1.45,lambda d:.440+.020*d,lambda d:.700-.012*d,lambda t:.015+.045*np.clip(.55-t,0,.2),9,7,.010,la(9,art=ch),s.w1(elbowA=.6,twA=.4),mat='leather',bw=.0085,name='bracer');s.ring(gp,.705,.730,.0090,.007,mat='metal',name='bangle')
    N_=[s.at(a_,h_,.010)[0] for a_,h_ in ((.85,1.768),(.50,1.722),(.20,1.692),(0,1.685),(-.20,1.692),(-.50,1.722),(-.85,1.768))];s.beads(N_,.0095,[0xf6f0e4,Y],n=20)
    # ---- waist and white skirts
    s.tailbone(1.24);lin=fab(0xc9bfcc,folds=.7);tb=border(suntri(W,Y),.060,Y)
    s.skirt(fab(W,trim=Y,tw=.006,folds=1.1,seed=4,over=both_(tb,sides(lambda q:suntri(W,Y)(q),.060,Y)),ao=.6),1.250,lambda a:.420+.10*np.cos(a+.4),.80,2*np.pi-.80,.66,.010,.034,8,nu=38,nv=14,lining=lin,W=s.robew(1.24),name='train');s.skirt(fab(0xe6dfd6,trim=Y,tw=.008,folds=1.2,seed=6,ao=.6),1.258,lambda a:.930+.15*np.cos(a-1.4),.40,5.60,.46,.026,.022,8,nu=30,nv=8,lining=lin,name='overskirt')
    s.flagcloth('antigua',.0,.110,1.236,.730,.040,.08,trim=Y,point=.10)
    s.obi(fab(W,trim=0xcfc6c4,tw=.004,folds=1.3,dirs=(1.,.12)),1.274,.028,.018,thick=.012);s.obi(steel(Y,0xffe9a8,.004,wear=0),1.236,.0095,.050,thick=.008,sdf=None) if 0 else s.belt(steel(Y,0xffe9a8,.004,wear=0),1.236,.0110,.040,.008);s.buckle(steel(Y,0xffe9a8,.006,wear=0,art=lambda q,o:carve(q,o,'sun',0x7a4a10)),.042,.036,1.250,0,.010);s.pouch(.95,1.130,.044,.056,.028,0x4a3a34,out=.075,W=s.w1(hips=.5,legA=.5));q=s.rim(.42,1.225,.068);s.tube([q+V(0,y,0) for y in (.0,-.012,-.030,-.052,-.070,-.082)],[.008,.014,.022,.025,.017,.005],steel(0xf0a828,0xfff0b0,.003,wear=0),s.hipw(1.2),9,'metal',name='flask',low=2)
    return s
CAST=dict(nyla=nyla,malik=malik,solene=solene,rafael=rafael,aaliyah=aaliyah)
