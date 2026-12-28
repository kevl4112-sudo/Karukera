"""The four founders, in the same hand as the twenty: Toussaint, Léo Zéklè, Ansèlm and Yana."""
from look import *
def toussaint():
    """TOUSSAINT, the iron guardian: forged plates over a black coat, a crimson sash, madras at the hip"""
    SK=0x7a452c;CO=0x322d36;CR=0xa03040;ST=0x625d68;LI=0x9a929c;TR=0x2e2a30;PO=0x5a4038;CT=0xe2c4a4
    s=man(SK,beard=(trimmed(1.1),),sw=.250,bulk=1.16,arm=1.28,leg=1.04);c=s.hc
    # ---- locs drawn back into a tie, falling to his right
    KN=s.hd(0,.140,.050);s.hairset(KN+V(.05,-.02,.05),KN+V(.12,-.20,.10));s.crown((0,.135,.045),14,s.hairp(0x211a1e,rows=14,hi=1.4),.013,.010);lp=s.locp(0x241c21,tip=0x5a3830,ts=(.72,1.))
    s.tail(KN+V(0,.016,.010),(.30,.75,.75),34,.38,.0215,lp,.95,(.16,-.05,.24),.95,.0,.05,5,seg=10,flat=.95,vary=.28,pts=8,prof=([0,.1,.85,1],[.85,1.05,1.,.60]),key='tl',m=6);hairring(s,KN+V(0,.010,0),(.12,1,.15),.052,.0125,steel(0x9a949e,0xd8d2da,.002,wear=0),n=2,l=.020);hoops(s,.021,.0050)
    s.throat(1.70);s.arms(t0=.06);s.mitts(fab(0x2c262c,folds=.4,mat=2,trim=CR,tw=.004))
    IR=lambda sd=1,bw=.011,rim=LI:steel(ST,rim,bw,mat=2,wear=0,streak=0,seed=sd,dark=.50,art=lambda q,o:mix(o,mul(ST,1.18),(np.abs(q['x']/q['Lu']+.18)<.14)*.8))
    s.sleeve(fab(CO,folds=.8,seed=3),-.03,.440,.016,nu=20)
    for a,b,o in ((.440,.560,.021),(.550,.655,.018),(.645,.730,.016)): s.ring(steel(ST,LI,.010,mat=2,wear=0,streak=0,dark=.50),a,b,o,.011,mat='leather',n=3,nu=14,name='vambrace')
    legs(s,TR,loose=1.46,strap=0x3e363e,sole=0x201b20,cuff=0x3a2a30,band=CR,seed=2)
    # ---- coat with a tall crimson-lined collar
    s.top(fab(CO,folds=.9,trim=CR,tw=.010,seed=2),1.21,1.755,None,.0100,nu=36,nv=12,inner=False,name='coat',sdf=s.Us);s.collar(fab(CO,folds=.5,trim=CR,tw=.011),fab(CR,folds=.4),h=.080,r=.094,open_=.55,flare=.030,y=1.768,thick=.010)
    for i,(c_,w,y1,y0) in enumerate(((.33,.325,1.690,1.520),(-.33,.325,1.690,1.520),(0,.52,1.512,1.420),(0,.50,1.416,1.318),(.98,.34,1.62,1.32),(-.98,.34,1.62,1.32),(2.72,.42,1.70,1.34),(-2.72,.42,1.70,1.34))): s.tplate(c_,w,y1,y0,.028+.004*(i<2),6,4,.015,IR(i+1),bw=.011,rise=.005)
    s.pauldron(IR(21,.013),3,'AB',1.10,1.40,grow=.018,thick=.015,nu=9,mat='leather',ln=.120)
    # ---- waist: crimson sash, madras, iron tassets, the long red cloth with a drum lozenge
    s.obi(fab(CR,folds=1.1,fs=.5,dirs=(1.,.1),trim=mul(CR,1.2),tw=.004),1.290,.034,.022,thick=.012);s.belt(PO,1.250,.014,.038)
    s.skirt(fab(CO,trim=CR,tw=.016,folds=1.,seed=6),1.238,lambda a:.760-.03*np.cos(a*2),.62,2*np.pi-.62,.40,.018,.018,9,nu=34,nv=9,lining=fab(mul(CR,.72)))
    s.panel(fab(madras3(0xa03040,0x2a2028,0xe2b04a,CT,1.1),folds=.5,trim=CT,tw=.004),.62,.085,1.236,.860,.046,.10,.03,lining=fab(mul(CR,.6)),taper=.10)
    loz=lambda x,y,r:np.minimum(np.abs(np.abs(x)*1.25+np.abs(y)-r*.86)-.10*r,np.abs(x)*1.25+np.abs(y)-.40*r)
    s.panel(fab(CR,trim=CT,tw=.010,folds=.7,seed=3,over=on_(loz,CT,0,.170,.072)),0.,.076,1.236,.615,.054,.10,.045,lining=fab(mul(CR,.6)),taper=.10);tied(s,CR,.02,1.288,(),1.35,.064)
    for i in range(3): s.tasset(1.22,.40+.02*i,1.236-.092*i,.108,.052+.030*i,.24,IR(30+i),nu=6,nv=3,thick=.013,mirror=True,mat='leather')
    s.pouch(-1.95,1.140,.052,.062,.034,PO,out=.060,W=s.w1(hips=.6,legB=.4))
    return s
def leo():
    """LÉO ZÉKLÈ, storm runner: a black work vest lined in cane yellow, lightning on everything, locs that stand up"""
    SK=0x8d5436;K=0x2b2830;Y=0xeab132;W=0xead8c8;PU=0x5a4640
    s=man(SK,beard=(stubble(.25),),iris=0x8a5a18,sw=.226,bulk=.98,arm=1.12);J=s.J
    s.crown((0,.140,.030),13,s.hairp(0x231c22,rows=13,hi=1.4),.012,.010);lp=s.locp(0x241c22,tip=Y,ts=(.62,.86));KN=s.hd(0,.150,.022);s.hairset(KN+V(0,-.01,.02),KN+V(0,.1,.1))
    s.tail(KN,(0,1,.05),36,.235,.0225,lp,1.55,(0,.30,.06),.12,.0,.05,5,seg=8,flat=.95,vary=.30,pts=7,W=s.w1(head=.6,hair0=.4),prof=([0,.1,.85,1],[.85,1.05,1.,.62]),key='tl',m=6);hairring(s,KN+V(0,.006,0),(0,1,.05),.052,.0125,fab(Y,folds=.8,fs=.4),n=2,l=.022)
    for sg in (1,-1): p=[s.hd(sg*.060,.112,-.075),s.hd(sg*.092,.080,-.072),s.hd(sg*.108,.020,-.060),s.hd(sg*.112,-.060,-.056)];s.shared('fl',sg>0,2,lambda **c:s.lock(p,.0150,s.locp(0x241c22),s.frontw(),7,8,tip=.8,dens=.8,**c));s._cuff(p,.80,.0155,gold(.002),s.frontw())
    hoops(s,.021,.0050);s.throat(1.70);s.arms();s.mitts(fab(K,folds=.4,mat=2,trim=Y,tw=.004));s.handwrap(Y,.480,.700,.62,off=.0105);s.ring(fab(W,folds=.4),.440,.490,.0140,.010,name='cuffring')
    legs(s,jag(K,Y,[(1.15,.50,.010),(.98,.30,.026),(.86,.62,.012),(.84,.20,.030),(.68,.52,.014),(.66,.16,.030),(.44,.36,.010)],dark=0x1a181d),loose=1.48,strap=0x4a3f48,sole=0x231f25,cuff=mul(Y,.80),band=K,seed=5)
    bl=lambda x,y,r:bolt(x,y,r*.80,r)
    # ---- singlet and open vest, white shoulders
    s.top(fab(W,folds=.7,seed=4,trim=mul(W,.84),tw=.005,over=lambda q,o:mix(o,Y,aaw(bl(q['P'][:,0]+.004,q['P'][:,1]-1.500,.095),q)*(q['P'][:,2]<0))),1.235,lambda a:1.700-.030*np.exp(-(a/.35)**2),None,.0095,nu=34,nv=11,inner=False,name='singlet',sdf=s.Us)
    vs=lambda q,o:mix(mix(o,W,aaw(1.655-q['P'][:,1]+.0*q['x'],q)),Y,aaw(np.abs(q['P'][:,1]-1.650)-.0075,q))
    s.top(fab(K,trim=Y,tw=.017,folds=1.,seed=6,over=vs),1.275,1.772,lambda h:.44+.8*np.maximum(0,h-1.62),.026,nu=40,nv=12,thick=.012,fold=.006,lining=fab(Y,folds=.7),name='vest');s.collar(fab(K,trim=Y,tw=.012,folds=.5),fab(Y,folds=.4),h=.072,r=.092,open_=.62,flare=.034,y=1.768,thick=.010)
    s.sleeve(fab(W,trim=Y,tw=.013,folds=.7,seed=3,ends=True,over=lambda q,o:mix(o,Y,aaw(bl(q['x'],(q['v']-.5)*q['Lv'],.050),q))),-.10,.170,None,((-.10,.05,.17),(.016,.020,.036)),nu=22,nv=8,name='shouldercap')
    # ---- belt, yellow cloth with a black bolt, woven cloth on the left hip
    s.belt(PU,1.262,.020,.034);p,D=s.at(.0,1.262,.050);s.buckle(gold(.004),.020,.018,1.262,.0,.014)
    s.panel(fab(Y,trim=mul(Y,.72),tw=.006,folds=.8,seed=3,over=on_(bl,K,0,.170,.090)),.36,.098,1.240,.770,.052,.12,.040,lining=fab(mul(Y,.6)),taper=.14)
    kn=lambda q:(lambda x,y:mix(mix(mix(fill(len(x),Y),0xc8622c,((y/.075)%1<.42)*((x/.060)%1<.5)*1.),K,((y/.075)%1>.86)*1.),W,(((x/.060)%1>.90)&((y/.075)%1<.42))*1.))(q['x']+3,q['t'])
    s.skirt(fab(kn,trim=K,tw=.007,folds=.8,seed=9),1.246,lambda a:.830+.12*np.cos(a*1.6+2.4),-2.1,-.42,.42,.040,.012,6,nu=20,nv=9,lining=fab(mul(Y,.5)),name='kente')
    thighbag(s,1,.950,PU,a=1.15);return s
def anselm():
    """ANSÈLM, reader of the smoke: a night-violet robe with pale sleeves, prayer beads, long hair over one eye"""
    SK=0xa8683e;N=0x3a3058;N2=0x292240;L=0xb49ad8;L2=0xdccaf0;RP=0xe0c4a2;TR=0x2c263a;WD=0xa87a4a;HR=0x2a2344
    s=man(SK,hair=HR,browc=0x221c36,iris=0x6a4a9a,sw=.220,bulk=.96,arm=1.02,beard=())
    hp_=s.hairp(HR,hi=1.9,spec=.35);KN=s.hd(0,.142,.050);s.hairset(s.hd(0,-.015,.085),s.hd(0,-.36,.150),KN);s.crown((0,.135,.050),16,s.hairp(HR,rows=16,hi=1.9),.014,.008)
    s.fall(12,1.15,.35,.80,.0450,hp_,.40,.030,.030,.012,1,flat=.4);s.fall(12,1.45,.70,.60,.0440,hp_,.50,.035,.030,.012,2,out=1.05,flat=.4);s.fall(12,1.80,1.00,.36,.0420,hp_,.55,.030,.030,.010,3,out=1.10,seg=9,flat=.45);s.fall(12,2.05,1.10,.19,.0390,hp_,.40,.015,.020,.006,4,out=1.12,seg=8,flat=.5)
    bun=KN+V(0,.050,.004);s.tube([bun+V(0,y,0) for y in (-.055,-.040,-.014,.014,.034,.048,.054)],[.036,.046,.058,.058,.044,.022,.004],s.hairp(HR,rows=7,hi=1.9),s.w1(head=1),13,'hair',name='bun',up=(1,0,0),dens=1.1);hairring(s,KN+V(0,-.004,0),(0,1,.10),.052,.0110,steel(WD,mul(WD,1.35),.002,mat=2,wear=0),n=1)
    s.tube([bun+V(-.100,.030,.01),bun+V(.105,-.026,-.005)],[.0065,.0050],fab(WD,folds=0,mat=2),s.w1(head=1),7,name='hairpin',caps=(.8,.8));fw=s.frontw()
    for i,(x,x1,y1,z1,r) in enumerate(((.022,.060,-.030,-.120,.0240),(.006,.038,-.040,-.130,.0230),(.036,.080,-.055,-.100,.0230),(.052,.096,-.095,-.072,.0210),(-.030,-.060,.040,-.108,.0170),(-.046,-.088,-.020,-.080,.0195),(-.060,-.100,-.090,-.058,.0190))): s.clump([s.hd(x*.5,.118,-.030),s.hd(x,.114,-.078),s.hd((x+x1)/2+.004*np.sign(x),(.085+y1)/2+.028,z1-.008),s.hd(x1,y1+.018,z1),s.hd(x1*.95,y1-.014,z1+.006)],r,hp_,fw,9,6,.42,up=(1,0,-.1*np.sign(x)),key='bang',i=i,m=3)
    hoops(s,.020,.0046);s.throat(1.70);s.arms(t0=.40);s.mitts(fab(N2,folds=.4,mat=2,trim=L,tw=.003));s.handwrap(0xe8d4c4,.600,.700,.62,off=.010)
    legs(s,TR,loose=1.36,strap=0x40385a,sole=0x201c2c,cuff=N2,band=0x40385a,seed=4)
    # ---- robe: crossed, pale edge; smoke curls on the sleeves
    def cr(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;d=np.abs((x+.008)-(y-1.470)*.50)-.0170;e=np.abs((x-.008)+(y-1.470)*.50)-.0170;o=mix(o,L,aaw(e,q)*f*(y>1.455));return mix(o,L,aaw(d,q)*f)
    s.top(fab(N,folds=1.,seed=3,over=cr),1.23,lambda a:1.768-.115*np.exp(-(a/.17)**2),None,.014,nu=42,nv=13,inner=False,sdf=s.Us,name='robe');lin=fab(mul(L,.62),folds=.8)
    sl=lambda q,o:(lambda y,x:mix(mix(o,L,aaw(y-.115-.020*np.sin(x*34),q)),L2,aaw(np.minimum.reduce([spiral_(x-dx,y-.070,.044,1.9,.20) for dx in (-.17,0,.17)]),q)))(q['Lv']-q['t'],q['x'])
    s.bigsleeve(fab(N,trim=L2,tw=.010,folds=.9,seed=5,ends=True,dirs=(.9,.3),over=sl),-.045,.560,.086,.135,2.1,.70,lining=lin,nu=26,nv=12,point=.12,fold=.012)
    # ---- skirts with a border of smoke, cord, beads
    s.tailbone(1.235);hem=lambda q,o:(lambda y,x:mix(mix(o,L,aaw(y-.095-.026*np.sin(x*26),q)),N,aaw(np.minimum.reduce([spiral_(((x/.17+.5)%1-.5)*.17,y-.052,.036,1.8,.20)]),q)))(q['Lv']-q['t'],q['s'])
    s.skirt(fab(N,trim=L2,tw=.010,folds=1.2,seed=9,over=hem),1.250,lambda a:.560-.04*np.cos(a*2),.55,2*np.pi-.55,.38,.018,.026,9,nu=44,nv=13,lining=lin,W=s.robew(1.24),name='coat')
    s.obi(fab(N2,folds=1.,fs=.6,dirs=(1.,.12),trim=L,tw=.005),1.300,.040,.020,thick=.011);ropeknot(s,RP,-.10,1.285,.0135,.040,2,((.034,.17),(-.030,.24)),1.7)
    s.panel(fab(N,trim=L2,tw=.010,folds=.7,seed=4,over=on_(lambda x,y,r:spiral_(x,y,r,2.2,.20),L2,0,.150,.066)),0.,.080,1.255,.640,.050,.10,.0,lining=lin,taper=.10)
    pp=[s.at(a_,h_,.020)[0] for a_,h_ in ((2.2,1.745),(1.2,1.785),(.70,1.740),(.36,1.600),(.12,1.480),(-.12,1.480),(-.36,1.600),(-.70,1.740),(-1.2,1.785),(-2.2,1.745))];s.beads(pp,.0165,[WD,WD,mul(WD,.72)],n=34,skin=False);p=s.at(0,1.468,.030)[0];s.place['cordA']=('chest',p);s.dome(p,(0,0,-1),.024,.018,fab(L,folds=0,mat=2),s.w1(chest=1),nu=10,low=2);s.tassel(p+V(0,-.022,-.004),L2,s.w1(cordA=1),.110,.015,WD)
    thighbag(s,-1,.930,0x3e3650,a=1.05);return s
def yana():
    """YANA, daughter of Manman Dlo: golden antlers, white silk, a sea-green cloak on one shoulder, a tail of black waves"""
    SK=0x84482a;WH=0xeadccf;GR=0x2f8a80;NV=0x34407e;G=0xe2a642;TE=0x3fb0a6
    s=lady(SK,iris=0x9a6a1c);gd_=gold(.003);hp_=s.hairp(0x1e1820,hi=2.0,spec=.35)
    KN=s.hd(.010,.150,.045);s.hairset(KN+V(.03,-.02,.05),KN+V(.12,-.40,.10));s.crown((.008,.142,.042),16,s.hairp(0x1e1820,rows=16,hi=1.8),.014,.010)
    s.tail(KN,(.45,.80,.45),22,.92,.0400,hp_,.65,(.16,-.12,.14),1.0,.040,.030,3,seg=14,flat=.55,vary=.20,pts=10);s.tail(KN+V(0,.004,.01),(.2,.3,.9),14,.74,.0390,hp_,.60,(.14,-.25,.12),1.1,.040,.03,8,seg=12,flat=.55);hairring(s,KN+V(.004,.004,.004),(.35,.85,.35),.050,.0120,n=2,l=.022)
    fw=s.frontw()
    for i,(x,x1,y1,z1,r) in enumerate(((.040,.096,-.060,-.068,.0165),(.052,.104,-.170,-.052,.0165),(-.040,-.096,-.060,-.068,.0165),(-.052,-.104,-.170,-.052,.0165))): s.clump([s.hd(x*.5,.122,-.040),s.hd(x,.108,-.084),s.hd((x+x1)/2+.014*np.sign(x),(.09+y1)/2+.030,z1-.014),s.hd(x1,y1+.030,z1),s.hd(x1*.98,y1-.02,z1+.004)],r,hp_,fw,9,6,.45,up=(1,0,-.1*np.sign(x)),key='lk',i=i,m=2)
    # ---- circlet and antlers
    aa_=np.linspace(-1.35,1.35,27);O=np.stack([0*aa_,.088+.010*np.cos(aa_*1.2),0*aa_+.012],-1);Dd=np.stack([np.sin(aa_),0*aa_,-np.cos(aa_)],-1);B0=cast(s.vis.H,O,Dd,.24,.021,.002)*s.hh+s.hc;pk=.012+.026*np.exp(-(aa_/.16)**2);s.sheet(np.stack([B0+V(0,1,0)*pk[:,None],B0,B0-V(0,.011,0)]),.006,gd_,s.w1(head=1),np.repeat(Dd[None],3,0),'metal',name='circlet',inner=False,dens=1.3);s.plaque(B0[13]+V(0,.008,-.006),(0,.1,-1),.010,.015,steel(TE,0xaef0e4,.003,wear=0),s.w1(head=1),thick=.007,low=1)
    def horn():
        b=s.hd(.060,.118,-.030);W=s.w1(head=1);pt=lambda q:dict(rgb=mix(mix(fill(len(q['v']),G),mul(G,.72),(np.abs(q['u']-.75)<.16)*1.),mul(G,1.22),(np.abs(q['u']-.28)<.10)*1.),mat=np.full(len(q['v']),3),spec=.4)
        s.tube(curve([b,b+V(.026,.050,.008),b+V(.036,.105,.010),b+V(.020,.150,.0),b+V(.028,.200,-.006)],10),np.array([.0190,.0185,.0170,.0155,.0145,.0130,.0115,.0095,.0070,.0040,.0008]),pt,W,7,'metal',name='horn',low=3)
        for t,d,l in ((V(.034,.082,.010),V(.75,.70,-.1),.062),(V(.022,.140,.002),V(-.65,.75,0),.044)): p=b+t;d=norm(d);s.tube([p,p+d*l*.5+V(0,.005,0),p+d*l+V(0,.014,0)],[.0115,.0085,.0008],pt,W,6,'metal',name='tine',low=2)
    s.on('AB',horn);hoops(s,.026,.0052);s.bust();s.arms();s.mitts();bracer(s,NV,.480,.690,trim=G,tw=.012,off=.012);s.ring(fab(G,folds=0,trim=mul(G,1.2),tw=.003),.205,.235,.0085,.007,name='armband')
    legs(s,NV,loose=1.50,strap=0x3c4478,sole=0x232440,cuff=G,band=NV,seed=3)
    # ---- white silk with golden seams and scales at the hem
    sc=scales(WH,mul(WH,.80),.046,.0016)
    def tp(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;o=np.where((y<1.43)[:,None],sc(q),o);o=mix(o,G,aaw(np.abs(y-1.430)-.0060,q));d=np.abs((x+.004)*.86+(y-1.660)*.50)-.0060;return mix(o,G,aaw(np.where((x<.02)&(y<1.735),d,9.),q)*f*(y>1.545))
    s.top(fab(WH,folds=.8,seed=4,trim=G,tw=.010,over=tp),1.24,1.765,None,.0125,nu=40,nv=13,inner=False,name='silk',sdf=s.Us);s.collar(fab(WH,trim=G,tw=.009,folds=.3),fab(mul(WH,.7)),h=.052,r=.080,open_=.16,flare=.004,y=1.770)
    # ---- waist
    s.obi(fab(NV,folds=1.1,fs=.5,dirs=(1.,.1),trim=G,tw=.007),1.300,.042,.022,thick=.012);s.belt(fab(G,folds=.5,fs=.5,trim=mul(G,.78),tw=.004),1.258,.014,.036,mat='cloth');lin=fab(mul(GR,.6),folds=.7)
    s.skirt(fab(GR,trim=G,tw=.022,folds=1.1,seed=6),1.246,lambda a:.830-.05*np.cos(a*2+.6),.50,2*np.pi-.50,.42,.020,.018,8,nu=34,nv=9,lining=lin)
    wv=lambda q,o:rowof(wave_,NV,.044,.075,.150)(q,mix(o,NV,aaw(q['Lv']-q['t']-.030-.008*np.sin(q['x']*60),q)));s.panel(fab(WH,trim=G,tw=.011,folds=.6,seed=2,over=both_(wv,on_(lambda x,y,r:spiral_(x,y,r,2.1,.20),TE,0,.215,.050))),0.,.082,1.246,.615,.054,.10,.045,lining=fab(mul(WH,.7)),taper=.12);p,D=s.at(0,1.290,.050);s.dome(p,norm(D),.034,.014,steel(G,0xffe2a0,.006,wear=0,art=lambda q,o:mix(o,TE,(q['v']>.45)*1.)),s.hipw(1.29),nu=14,nv=3)
    # ---- the cloak of the left shoulder
    s.cape(fab(GR,trim=G,tw=.026,folds=1.2,seed=8,over=lambda q,o:mix(o,mul(GR,1.28),aaw(np.minimum.reduce([wave_(((q['x']/.22+.5)%1-.5)*.22,q['Lv']-q['t']-.100,.050)]),q))),lambda t:.760+.06*np.cos(t*3),lambda y:1.60-.30*ss(1.60,1.25,y),1.764,.55,.030,7,off=.046,lining=lin,seed=3,nu=38,nv=12,mid=1.55,c=np.pi+1.10,W=s.capew(lift=.40,t1=.14,r0=.27,r1=.10));p,D=s.at(-.42,1.700,.095);s.dome(p,norm(D+V(0,.05,0)),.026,.011,gd_,s.w1(chest=1),nu=12,nv=3);s.place['cordA']=('chest',p);s.tassel(p+V(0,-.024,-.004),TE,s.w1(cordA=1),.095,.013,G)
    return s
CAST=dict(toussaint=toussaint,leo=leo,anselm=anselm,yana=yana)
