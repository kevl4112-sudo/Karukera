"""The ranged team, drawn after its character sheet: Nyla, Malik, Solène, Rafael, Aaliyah."""
from look import *
NAVY=0x3b3450;CR=0xf0d4bc
def nyla():
    """NYLA, voice of the reef: teal braids, a blue capelet with white scrolls, a staff of coral"""
    SK=0x944223;HT=0x1a857c;TL=0x37868c;BL=0x5380ba;LE=0x70402f
    s=lady(SK,hair=0x115552,iris=0x8a3c14,browc=0x201a1e)
    KN=s.hd(0,.150,.035);s.hairset(KN+V(0,-.02,.05),KN+V(0,-.36,.14));lp=s.locp(HT);s.crown((0,.142,.035),14,s.hairp(HT,rows=14,hi=1.8),.013,.010);hairring(s,KN+V(0,.012,-.004),(0,1,.1),.036,.0085)
    s.tail(KN+V(0,.022,.01),(0,.62,.75),34,.60,.0215,lp,1.30,(0,-.25,.45),1.15,.012,.04,3,seg=11,flat=.95,vary=.25,pts=8,prof=([0,.1,.9,1],[.85,1.05,.95,.45]),key='braids',m=6);s.tail(KN+V(0,.022,0),(0,1,.10),12,.20,.0195,lp,1.35,(0,.0,.4),1.5,0,.05,5,seg=7,flat=.95,prof=([0,.1,.9,1],[.85,1.05,.95,.45]),key='braids',m=6,W=s.w1(head=.6,hair0=.4))
    W=s.hairw();cy=gold(.002)
    for i,(x,z,l,q) in enumerate(((1,.030,.40,.55),(1,.070,.46,.8),(1,-.004,.31,.9),(-1,.030,.42,.35),(-1,.070,.47,.7),(-1,-.004,.33,.6))): b=s.hd(x*.100,.080,z);p=[s.free(v) for v in (b,b+V(x*.030,-.05,-.012),b+V(x*.040,-.15,-.050),b+V(x*.036,-l*.7,-.090),b+V(x*.030,-l,-.095))];s.shared('sb',i,3,lambda **c:s.lock(p,.0235,lp,W,7,11,tip=.7,dens=.8,**c));s.shared('nc',0,1,lambda **c:s._cuff(p,q,.0240,cy,W,l=.024,**c))
    hoops(s,.027,.0050);s.bust();s.arms();s.mitts(fab(NAVY,folds=.4,mat=2,trim=mul(NAVY,1.4),tw=.004));bracer(s,NAVY,.600,.735,trim=mul(NAVY,1.4),tw=.004);s.handwrap(CR,.500,.605,.62,off=.010)
    sd=lambda q:(lambda P:(lambda a,y:mix(mix(fill(len(y),NAVY),CR,aaw((.98-(1.12-y)*.93-a)*.12,q)),TL,aaw((1.12-(1.12-y)*.95-a)*.12,q)))(legang(P),P[:,1]))(q['P'])
    legs(s,sd,loose=1.36,strap=0x3f4a78,cuff=0x332d46,band=0x37324e,seed=3)
    # ---- wrapped top, chains of sea
    s.top(fab(TL,folds=1.3,dirs=(1.,.25),seed=2,trim=mul(TL,.8),tw=.004),lambda a:1.470-.012*np.exp(-(a/.4)**2),lambda a:1.640-.050*np.exp(-(a/.16)**2)-.020*ss(.9,2.,np.abs(a)),None,.013,nu=40,nv=8,inner=False,name='bandeau');s.strip([(-.55,1.640),(-.25,1.612),(0,1.592),(.25,1.612),(.55,1.640)],.012,fab(CR,folds=.4),.021,.006,n=12);s.strip([(-1.2,1.500),(-.4,1.545),(.35,1.600),(.62,1.650)],.0045,fab(mul(TL,.62),folds=0),.021,.005,n=12)
    for sg in (1,-1): s.strip([(sg*.58,1.630),(sg*.66,1.700),(sg*.85,1.770)],.011,fab(CR,folds=.3),.012,.007,n=8)
    p,D=s.at(.28,1.690,.010);s.beads([s.at(a,h,.010)[0] for a,h in ((.8,1.770),(.45,1.705),(.15,1.665),(0,1.655),(-.15,1.665),(-.45,1.705),(-.8,1.770))],.0055,[0xf0d4bc,0xe8b244],n=22)
    # ---- the capelet on her left shoulder
    sw=lambda q,o:both_(lambda q,o:mix(o,CR,aaw(np.minimum((lambda x:np.minimum(spiral_(x,(q['Lv']-q['t'])-.060,.030,1.7,.30),spiral_(-x+.012,(q['Lv']-q['t'])-.098,.020,1.5,.32)))(((q['x']/.082+.5)%1-.5)*.082),(lambda x,y:np.minimum(spiral_(x-.012,y,.026,1.6,.34),stroke(x,y,[(-.052,-.012),(-.030,-.022),(-.006,-.020),(.016,-.004)],.0060,.002,12)))(((q['x']/.100+.5)%1-.5)*.100,(q['Lv']-q['t'])-.420)),q)))(q,o)
    CW=s.capew(1.64,1.20,lift=.46,t1=.12,r0=.26,r1=.10);cp=fab(BL,trim=CR,tw=.012,folds=1.1,seed=5,over=sw)
    s.cape(cp,lambda t:1.165+.05*np.cos(t*3),lambda y:1.62-.05*ss(1.62,1.32,y),1.768,.85,.030,5,off=.030,lining=fab(mul(BL,.58),folds=.8),seed=4,nu=36,nv=11,mid=1.56,name='capelet',W=CW,c=np.pi+1.10);s.collar(fab(BL,folds=.6,trim=CR,tw=.008),fab(mul(BL,.6)),h=.040,r=.088,open_=.34,flare=.016,y=1.768)
    # ---- belt, panel with a spiral, bags
    s.belt(LE,1.238,.026,.036);s.buckle(steel(0xe8a83e,0xffdf98,.007,wear=0),.040,.028,1.238,.18,.010)
    s.skirt(fab(TL,trim=CR,tw=.012,folds=1.,seed=6),1.225,lambda a:1.105+.03*np.sin(a*4),.05,1.60,.42,.034,.010,6,nu=16,nv=5,lining=fab(mul(TL,.6)));s.panel(fab(TL,trim=CR,tw=.012,folds=.9,seed=3,over=on_(lambda x,y,r:spiral_(x,y,r,1.7,.22),CR,0,.090,.050)),.46,.108,1.228,.795,.050,.15,.0,lining=fab(mul(TL,.6)),taper=.10);s.panel(fab(TL,trim=CR,tw=.014,folds=1.,seed=5),1.25,.085,1.232,.99,.040,.16,.0,lining=fab(mul(TL,.6)),taper=.2)
    s.pouch(-.74,1.095,.074,.076,.040,0xa86a42,out=.060,W=s.w1(hips=.55,legB=.45),stud=0x6a4a36);s.pouch(-1.35,1.085,.044,.054,.028,LE,out=.054,W=s.w1(hips=.4,legB=.6));s.pouch(1.45,1.090,.044,.060,.030,LE,out=.052,W=s.w1(hips=.4,legA=.6))
    return s
def malik():
    """MALIK, lightning at the string: short locs with blond tips, a navy vest, a yellow bow"""
    SK=0x904321;NV=0x40365a;Y=0xf8b80c;LE=0x7a452e;BG=0xb8744a
    s=man(SK,beard=(trimmed(.85),),sw=.236,bulk=1.04,arm=1.18)
    J=s.J;s.scalp(rows=10,off=.010,paint=s.hairp(0x2a2024,rows=10,hi=1.4));lp=s.locp(0x2a2024,tip=0xe2b45e,ts=(.40,.62));s.locs(48,.175,.0215,lp,(0,.02,.0),.55,.17,.06,.62,3,.25,.02,None,True,0,0,7,7,m=5,tip=.85);s.locs(10,.150,.0195,lp,(0,-.0,-.40),.75,.09,.62,.20,8,.2,.04,None,True,0,0,7,6,W=s.w1(head=1),m=3,tip=.85)
    s.both('ear','head',s.hd(.098,-.034,.004));s.throat(1.62);s.arms(t1=.70);s.mitts();s.handwrap(CR,.500,.590,.62,off=.012);bracer(s,NV,.580,.715,trim=mul(NV,1.35),tw=.005,off=.013)
    sd=lambda q:(lambda P:(lambda a,y:mix(mix(fill(len(y),NAVY),0x2a2440,aaw((.72+.12*np.sin(y*20)-(1.0-y)*.40-a)*.12-.004,q)),Y,aaw((.72+.12*np.sin(y*20)-(1.0-y)*.40-a)*.12,q)))(legang(P),P[:,1]))(q['P'])
    legs(s,sd,loose=1.36,strap=0x3a3040,cuff=0x332d46,band=0x37324e,seed=6);s.on('AB',lambda:s.sheet(s.footr(np.linspace(-.150,-.126,3),np.linspace(-np.pi*.60,np.pi*.60,13),.0160)[0],.004,fab(0xb87a3a,folds=0,mat=2),s.footw(),s.footr(np.linspace(-.150,-.126,3),np.linspace(-np.pi*.60,np.pi*.60,13),.0160)[1],'leather',name='strap',inner=False))
    # ---- vest open at the throat, cream patches, a thrown-back hood
    def vs(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;o=mix(o,CR,aaw(np.maximum(np.abs(x+.072+.30*(y-1.40))-.018,np.abs(y-1.395)-.070),q)*f);o=mix(o,CR,aaw(np.maximum(np.abs(x-.122)-.013,np.abs(y-1.475)-.060),q)*f);o=mix(o,Y,aaw(np.maximum(np.abs(np.abs(x)-.150)-.005,np.abs(y-1.64)-.09),q)*f);return mix(o,mul(NV,.5),aaw(np.abs(x-.015)-.0018,q)*f*(y<1.50))
    s.top(fab(NV,folds=1.1,trim=mul(NV,1.35),tw=.006,seed=3,over=vs),1.245,1.765,lambda h:.02+1.25*np.maximum(0,h-1.545),.020,nu=40,nv=13,thick=.011,fold=.006,lining=fab(mul(NV,.6)),name='vest');s.sleeve(fab(NV,trim=mul(NV,1.35),tw=.007,folds=.6,ends=True),-.066,.030,.022,fold=.2,nu=20,nv=5,name='shouldercap')
    s.hood(fab(NV,folds=1.,trim=Y,tw=.007,seed=8),fab(mul(NV,.62),folds=.6),open_=.55);s.beads([s.at(a,h,.010)[0] for a,h in ((.45,1.735),(.20,1.655),(0,1.615),(-.20,1.655),(-.45,1.735))],.0060,[0xe8c88a,0x8a5a34],n=16);p,D=s.at(0,1.608,.012);s.tooth(p,V(0,-1,-.1),.040,.010,0xf0d4bc,s.w1(chest=1))
    # ---- belt, yellow cloth
    s.belt(LE,1.236,.027,.036);s.buckle(steel(0xe8a83e,0xffdf98,.008,wear=0),.042,.030,1.236,.05,.010)
    s.skirt(fab(NV,trim=mul(NV,1.3),tw=.005,folds=1.,seed=4),1.225,lambda a:.935+.05*np.sin(a*2.),-np.pi,np.pi,.40,.024,.014,8,nu=36,nv=7,lining=fab(mul(NV,.6)))
    st=lambda q,o:mix(o,CR,aaw(np.maximum(np.abs(q['x']-.048)-.018-.018*(np.sin((q['Lv']-q['t'])*95)>0),np.abs(q['Lv']-q['t']-.300)-.100),q))
    s.panel(fab(Y,trim=mul(Y,.86),tw=.004,folds=1.1,seed=3,over=st),.40,.112,1.228,.800,.056,.14,.075,lining=fab(mul(Y,.7)),taper=.35);s.panel(fab(NV,trim=Y,tw=.009,folds=.9,seed=5),-.44,.085,1.228,.930,.044,.10,.0,lining=fab(mul(NV,.6)));s.panel(fab(CR,trim=0xa88a7a,tw=.006,folds=.6),-.60,.036,1.165,1.020,.066,.02,.0)
    s.pouch(-.92,.985,.074,.086,.040,BG,out=.080,W=s.w1(hips=.35,legB=.65),stud=0x6a4a36)
    # ---- quiver
    q0=V(.045,1.40,.215);q1=V(.250,1.845,.150);d=norm(q1-q0);W=s.w1(chest=1);s.tube([q0-d*.02,q0,q0+d*.12,q0+d*.36,q1,q1+d*.01],[.020,.046,.052,.056,.060,.052],fab(NV,trim=Y,tw=.012,folds=.7),W,11,up=(1,0,0),name='quiver',caps=(.4,0));s.tube([q1-d*.055,q1-d*.030],[.0655,.0655],fab(Y,folds=.4),W,11,up=(1,0,0),name='quiverband',low=2);s.strip([(.75,1.755),(.40,1.62),(-.20,1.49),(-.95,1.36)],.012,fab(LE,folds=0,mat=2,trim=mul(LE,1.3),tw=.003),.034,.006,n=12,mat='leather')
    for i in range(6): a=i*1.05;b=q1+V(math.cos(a)*.030,-.02,math.sin(a)*.026);e=b+d*(.155+.02*(i%3))+V(math.cos(a)*.03,0,0);s.tube([b,e],[.0045,.0045],fab(0x4a4474,folds=0),W,5,name='shaft',low=1);[s.shared('fletch%d'%j,0,1,lambda **c:s.surf(np.array([[e-d*.080+n*.0,e-d*.100+n*.030],[e+n*.0,e-d*.012+n*.028]]),fab(0xf4ece4,trim=0xc2404a if j==0 else 0x4a4474,tw=.007,folds=0),W,np.zeros((2,2,3))+V(0,.1,-1)*k,name='fletch',low=1,**c)) for j,n in enumerate((norm(np.cross(d,V(0,0,1))),-norm(np.cross(d,V(0,0,1))))) for k in (1,-1)]
    return s
def star_(x,y,r,k=8): a=np.arctan2(y,x)+np.pi/2;d=np.hypot(x,y);return (d-r*(.16+.84*np.clip(1-tri(a/(2*np.pi)*k+.5)*1.55,0,1)**1.5))*.4
def fort_(x,y,r): b=lambda x0,x1,y0,y1:np.maximum(np.maximum(x0*r-x,x-x1*r),np.maximum(y0*r-y,y-y1*r));o=np.minimum.reduce([b(-1.,1.,-.8,-.10),b(-1.,-.62,-.8,.55),b(.62,1.,-.8,.55),b(-.22,.22,-.8,.25)]);return np.maximum(o,-b(-.16,.16,-.9,-.35))
def petals(cols,sz=.115,r=.036,seed=1,when=None): # painted five-petal flowers, scattered
    rs=np.random.RandomState(seed);g=np.stack(np.meshgrid(np.arange(-14,15),np.arange(-2,15)),-1).reshape(-1,2).astype(float);g[:,0]+=.5*(g[:,1]%2);g=(g+rs.uniform(-.16,.16,g.shape))*sz;t=cKDTree(g);ph=rs.rand(len(g))*6;pal=np.array([C(c) for c in cols])[rs.randint(0,len(cols),len(g))];rr=r*rs.uniform(.75,1.15,len(g))
    def f(q,o): X=np.stack([q['x'],q['t']],1);_,i=t.query(X);d=X-g[i];h=np.hypot(d[:,0],d[:,1]);a=np.arctan2(d[:,1],d[:,0])+ph[i];m=aaw(h-rr[i]*(.40+.60*np.abs(np.cos(a*2.5))**.8),q)*(1 if when is None else when(q));return o*(1-m[:,None])+pal[i]*m[:,None]
    return f
def solene():
    """SOLÈNE, seer of the mirrors: a tall violet head wrap, a white robe with red and blue flowers"""
    SK=0x9e4521;P0=0x4b2f80;PL=0x5a3a92;W=0xf2dccf;R0=0xcc3844;LI=0xb8a0c4;BL=0x3f4a9c;MG=0x9a3f9a
    s=lady(SK,iris=0x7e3018)
    c=s.hc;h=s.hh;s.scalp(rows=10,off=.004);WH=s.w1(head=1)
    # ---- the wrap: a round crown of folds and a knot on top
    fo=lambda sd:fab(PL,folds=1.4,fs=.62,seed=sd,dirs=(1.,.55),over=lambda q,o:mix(o,mul(PL,.60),aaw(np.abs(((q['x']*.55+q['t'])/.030+.25*np.sin(q['x']*18))%1-.5)*.030-.0016,q)))
    s.hats([(.118,-.010),(.136,.010),(.156,.050),(.166,.100),(.160,.145),(.134,.185),(.092,.208),(.045,.216),(.004,.217)],fo(4),s.hd(0,.085,.030),(-.10,0,.02),WH,nu=28,shape=lambda x,i:1.0+.030*math.sin(x*5+i*.9)+.030*math.sin(x*2+1),thick=.004,name='wrap',inner=False)
    s.hats([(.062,.0),(.080,.018),(.084,.044),(.068,.068),(.036,.082),(.004,.086)],fo(7),s.hd(.006,.255,.026),(-.06,0,-.08),WH,nu=18,shape=lambda x,i:1.0+.05*math.sin(x*3+i),thick=.004,name='knotwrap',inner=False);s.band(fab(MG,folds=.6,fs=.5,trim=mul(MG,1.25),tw=.004),.086,.017,.024,.06,thick=.008,bulge=.005,name='wrapband',nu=34)
    s.earrings('hoop',0x6a7a9a,.015,.0040);s.on('AB',lambda:s.tube([s.hd(.103,-.082,.002)+V(0,-y,0) for y in (.0,.008,.022,.036,.046)],[.003,.0085,.0115,.0075,.001],fab(0xe2c69a,folds=0),s.w1(earA=1),7,name='drop',low=2));p=s.hd(-.112,.018,-.020);s.flower(p,(-1,.2,-.6),.026,0xf4e4dc,0xe2c69a,WH,low=2)
    s.bust(lo=1.5);s.arms(t0=.40);s.mitts();s.handwrap(CR,.640,.700,.62,off=.010)
    s.pants(LI,.36,1.30,seed=3);s.legring(fab(mul(LI,.8),folds=.5),.345,.385,.018,.009);s.legwrap(WRAP,.200,.375,.0085,line=.60);s.sandal(0x5a3a30,0x3a2824)
    # ---- the robe crosses over the chest; red stones at the throat
    fl=petals((0xcc3844,0x43438f,0x43438f,0xcc3844),.105,.040,6)
    def cr(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;d=np.abs((x+.010)-(y-1.475)*.52)-.026;e=np.abs((x-.010)+(y-1.475)*.52)-.026;o=mix(o,BL,aaw(e,q)*f*(y>1.46));return mix(mix(o,mul(BL,.7),aaw(d-.004,q)*f*(y>1.34)),BL,aaw(d,q)*f*(y>1.34))
    s.top(fab(W,folds=.9,seed=3,over=both_(fl,cr)),1.24,lambda a:1.765-.13*np.exp(-(a/.17)**2),None,.014,nu=42,nv=13,inner=False,sdf=s.Us,name='robe');s.beads([s.at(a_,h_,.020)[0] for a_,h_ in ((.80,1.768),(.45,1.720),(.16,1.672),(0,1.655),(-.16,1.672),(-.45,1.720),(-.80,1.768))],.0105,[0xb8404e,0x8a2c42],n=20,skin=False);s.beads([s.at(a_,h_,.014)[0] for a_,h_ in ((.50,1.720),(.20,1.632),(0,1.606),(-.20,1.632),(-.50,1.720))],.0065,[0xb8404e],n=16,skin=False)
    lin=fab(BL,folds=.8,trim=mul(BL,1.4),tw=.010);s.bigsleeve(fab(W,trim=mul(W,.86),tw=.004,folds=.9,seed=5,ends=True,dirs=(.9,.3),over=petals((0xcc3844,0x43438f,0x43438f),.100,.040,8)),-.045,.560,.088,.150,2.1,.70,lining=lin,nu=26,nv=12,point=.12,fold=.012)
    # ---- skirts: lilac under a long violet coat with a red and white hem
    s.tailbone(1.24);L2=fab(mul(P0,.62),folds=.6);tr=lambda x:tri(x);hem=lambda q,o:(lambda y:mix(mix(mix(o,R0,aaw(y-.066,q)),W,aaw(np.maximum(y-.050,.018-y-.030*(np.abs(((q['s']/.034)%1)-.5)<.24)),q)),R0,aaw(y-.010,q)))(q['Lv']-q['t'])
    s.skirt(fab(LI,folds=1.4,seed=7,over=lambda q,o:mix(o,0x7f6796,(tri(q['s']/.23+.2*np.sin(q['t']*7))<.20)*.8)),1.262,lambda a:.470-.03*np.cos(a*2),-np.pi,np.pi,.20,.010,.024,7,nu=36,nv=12,lining=fab(mul(LI,.6)),W=s.robew(1.24),name='under')
    fl2=petals((0xf2dccf,0xcc3844,0xe88a9a),.120,.034,4,when=lambda q:((q['Lv']-q['t']>.085)&((q['t']>q['Lv']*.45)))*1.)
    s.skirt(fab(P0,trim=R0,tw=.008,folds=1.2,seed=9,over=both_(fl2,hem)),1.268,lambda a:.395-.03*np.cos(a*2),1.02,2*np.pi-1.02,.30,.028,.026,9,nu=40,nv=14,lining=L2,W=s.robew(1.24),name='coat');s.skirt(fab(P0,trim=R0,tw=.009,folds=1.,seed=10),1.272,lambda a:1.030-.03*np.cos(a*3),-1.75,-.30,.40,.036,.010,6,nu=16,nv=6,lining=L2,name='peplum');s.skirt(fab(P0,trim=R0,tw=.009,folds=1.,seed=11),1.272,lambda a:1.030,.42,1.75,.40,.036,.010,6,nu=14,nv=6,lining=L2,name='peplum2')
    s.obi(fab(R0,folds=1.,fs=.5,dirs=(1.,.12)),1.268,.013,.040,thick=.011);s.obi(fab(P0,folds=1.,fs=.6,dirs=(1.,.12)),1.306,.028,.018,thick=.010)
    cit=lambda q,o:both_(on_(star_,P0,0,.225,.085),on_(fort_,P0,0,.092,.052),lambda q,o:mix(o,R0,aaw(np.maximum(np.abs(q['Lv']-q['t']-.026)-.010,.006-np.abs(((q['x']/.022)%1)-.5)*.022),q)))(q,o)
    s.panel(fab(W,trim=R0,tw=.011,folds=.6,seed=2,over=cit),.20,.108,1.262,.490,.052,.09,lining=fab(mul(W,.8)),nu=10,nv=14,taper=.10)
    return s
def straw(q): # woven palm leaf: rings of short plaits, dark seams, a stitched rim
    a=q['u'];w=q['t']/.030;i=np.floor(w);z=(a*30+(i%2)*.5)%1;o=fill(len(a),0xc08e54)*(.94+.12*hsh(np.floor(a*30+(i%2)*.5)+i*7,3))[:,None];o=mix(o,0x9a6c3e,((w%1)>.62)*.55);o=mix(o,0x6a4428,aaw(np.abs((w%1)-.5)*-.030+.0135,q)*.9);o=mix(o,0x7a5030,(np.abs(z-.5)>.46)*.8);return mix(o,0xd8ac70,(np.abs((w%1)-.28)<.10)*.6)
def rafael():
    """RAFAEL, the man of the cane fields: a straw hat, a red scarf, an olive jacket over a bare chest"""
    SK=0xaa5125;OL=0x616843;R0=0xb42434;BR=0x67543f;LE=0x74422e;BG=0xb0683f
    s=man(SK,beard=(trimmed(.75),),sw=.240,bulk=1.02,arm=1.16)
    c=s.hc;s.scalp(rows=8,off=.010,paint=s.hairp(0x241d2c,rows=8,hi=1.4));lp=s.hairp(0x241d2c);s.mane(40,.115,.0270,lp,(0,-.05,.10),1.0,.02,.030,-.12,.30,5,.3,s.w1(head=1),6,.62,7,7,None,.08,.10,3,.10,prof=([0,.15,.5,.8,1],[.8,1.05,1.05,.75,.18]),pts_=5)
    for i,(x,y1,sw,r) in enumerate(((-.070,.040,-.020,.019),(-.046,.052,-.018,.020),(-.018,.064,-.014,.021),(.014,.060,.012,.021),(.044,.050,.018,.020),(.070,.040,.020,.019))): s.clump([s.hd(x*.8,.128,-.050),s.hd(x,.116,-.096),s.hd(x+sw*.6,.092,-.116),s.hd(x+sw,y1+.008,-.112),s.hd(x+sw*.7,y1-.006,-.106)],r,lp,s.w1(head=1),7,6,.7,up=(1,0,0),key='fr',i=i,m=3,prof=([0,.15,.5,.8,1],[.8,1.05,1.05,.75,.12]))
    HC=s.hd(0,.118,.018);tl=(-.10,.10,-.10);WH=s.w1(head=1);pr=[(.004,.150),(.030,.146),(.090,.108),(.160,.062),(.222,.022),(.274,-.008),(.296,-.024),(.302,-.034),(.292,-.037)];s.hats(pr,lambda q:dict(rgb=straw(q),mat=np.full(len(q['u']),2),ao=.6),HC,tl,WH,nu=36,thick=.006,lining=lambda q:dict(rgb=straw(q)*.58,mat=np.full(len(q['u']),2),ao=.4),name='hat',ldens=.7,fine=True);s.hats([(.070,.128),(.074,.126),(.086,.116),(.090,.110)],fab(R0,folds=.4),HC,tl,WH,nu=22,thick=.004,name='hatband',inner=False)
    s.both('ear','head',s.hd(.098,-.034,.004));s.bust();s.arms();s.mitts();s.handwrap(CR,.500,.640,.62,off=.011);s.on('A',lambda:s.ring(fab(0x3a3034,folds=.5),.650,.735,.009,.007,None,name='bracer'))
    def tr(q): P=q['P'];a=(legang(P)-.30)*.13;y=P[:,1]-.655;d=np.abs(np.maximum(np.abs(a)-.046,np.abs(y+.02)-.125))-.0085;return mix(fill(len(a),BR),CR,aaw(np.where((y<-.05)&(a<0),9.,d),q))
    legs(s,tr,loose=1.45,strap=0x4a3632,cuff=0x3a302c,band=0x3a3034,seed=5)
    # ---- jacket: open, cream edges, step pattern on the sleeves
    lin=fab(mul(OL,.62),folds=.6);s.top(fab(OL,trim=CR,tw=.013,folds=1.1,seed=6),1.285,1.770,lambda h:.52+.6*np.maximum(0,h-1.63)-.12*ss(1.45,1.29,h),.026,nu=40,nv=12,thick=.012,fold=.006,lining=lin,name='jacket')
    stp=lambda q,o:(lambda x,y:mix(o,CR,aaw(np.minimum.reduce([np.maximum(np.abs(x)-.016,np.abs(y-.020)-.036),np.maximum(np.abs(x+.030)-.015,np.abs(y-.040)-.014),np.maximum(np.abs(x-.030)-.015,np.abs(y+.000)-.014),np.maximum(np.abs(x-.010)-.046,np.abs(y-.020)-.0075)]),q)))(q['x']/1.25,(q['v']-.50)*q['Lv']/1.25)
    s.sleeve(fab(OL,trim=CR,tw=.004,folds=.9,seed=3,ends=True,over=both_(stp,lambda q,o:mix(o,CR,aaw(np.abs(q['Lv']-q['t']-.050)-.0105,q)))),-.120,.330,None,((-.12,.05,.15,.33),(.014,.018,.026,.052)),nu=22,nv=10,name='sleeve',fold=.6);s.ring(fab(mul(OL,.80),folds=.8,fs=.5),.312,.362,.060,.012,name='rolledcuff')
    s.scarf(fab(R0,folds=1.3,fs=.55,seed=4),.124,.048,1.778,2,.052);s.scarf(fab(R0,folds=1.3,fs=.55,seed=6),.106,.036,1.826,1,.034);[s.panel(fab(R0,folds=1.,fs=.6,seed=7+i),2.7+i*.25,.045,1.76,1.42-.08*i,-.020,.06,.02,W=s.w1(chest=1),taper=.2) for i in range(2)]
    # ---- red belt, the long sash with the snail spiral of the river stones
    s.obi(fab(R0,folds=1.2,fs=.5,dirs=(1.,.15)),1.262,.040,.022,thick=.012);s.belt(LE,1.268,.012,.040);p,D=s.at(.0,1.268,.052);s.buckle(steel(0x5a3a30,0x9a7450,.004,mat=2,wear=0),.018,.016,1.268,.0,.016)
    snail=lambda x,y,r:np.minimum(np.minimum(spiral_(x,y-.18*r,.72*r,2.1,.20),stroke(x/r,y/r,[(-.95,-.86),(-.40,-.72),(.20,-.74),(.95,-.90)],.085,.03,16)*r),np.minimum.reduce([np.hypot(x-a*r,y+1.10*r)-.085*r for a in (-.45,0,.45)]))
    s.panel(fab(R0,trim=mul(R0,.72),tw=.005,folds=.9,seed=3,over=on_(snail,CR,0,.150,.066)),.02,.082,1.232,.570,.056,.10,.060,lining=fab(mul(R0,.6)),taper=.12)
    blk=lambda q,o:(lambda x,y:mix(o,CR,aaw(np.minimum(np.abs(np.maximum(np.abs(x),np.abs(y))-.040)-.0075,np.maximum(np.abs(x-.006)-.022,np.abs(y+.002)-.0075)),q)))(q['x'],q['Lv']-q['t']-.090)
    s.panel(fab(OL,trim=CR,tw=.011,folds=.9,seed=5,over=blk),.92,.112,1.228,.930,.042,.24,.0,lining=lin,taper=.25);s.panel(fab(OL,trim=CR,tw=.011,folds=.9,seed=6,over=blk),-.80,.100,1.228,.965,.042,.20,.0,lining=lin,taper=.2);s.panel(fab(OL,trim=CR,tw=.011,folds=.9,seed=7),2.75,.100,1.228,.900,.030,.12,.0,lining=lin,taper=.2);s.panel(fab(OL,trim=CR,tw=.011,folds=.9,seed=8),-2.75,.100,1.228,.900,.030,.12,.0,lining=lin,taper=.2)
    s.pouch(-1.02,1.020,.064,.070,.036,BG,out=.150,W=s.w1(hips=.4,legB=.6),stud=0x6a4a36)
    return s
def aaliyah():
    """AALIYAH, daughter of noon: white cloth edged with gold, a ring of sun behind the shoulders"""
    SK=0x914228;W=0xf0d8c6;G_=0xf8b00c;TR=0xd0aa86;LE=0x74473c
    s=lady(SK,iris=0x8e4a16)
    KN=s.hd(0,.186,.010);s.tube([s.hd(0,.110,.016),s.hd(0,.150,.016),KN],[.066,.046,.044],s.hairp(0x221b22,rows=10),s.w1(head=1),12,name='hairstem',caps=(0,0));s.hairset(KN+V(0,-.02,.05),KN+V(0,-.36,.15));lp=s.locp(0x221b22);s.crown((0,.142,.030),14,s.hairp(0x221b22,rows=14,hi=1.8),.013,.009);hairring(s,KN+V(0,.004,0),(0,1,.05),.056,.0125,n=2,l=.022)
    s.tail(KN+V(0,.016,0),(0,1,.06),30,.215,.0245,lp,.85,(0,.20,.15),.62,.0,.05,3,seg=9,flat=.95,vary=.2,pts=8,prof=([0,.1,.9,1],[.85,1.05,1.,.55]),key='locs',m=5);s.tail(s.hd(0,.125,.095),(0,.25,1.),24,.70,.0190,lp,.75,(0,-.30,.60),1.2,.010,.04,8,seg=11,flat=.95,vary=.25,pts=8,prof=([0,.1,.9,1],[.85,1.05,.95,.5]),key='locs2',m=5)
    W_=s.hairw();cy=gold(.002)
    for i,(x,z,l) in enumerate(((1,.034,.40),(1,.068,.46),(-1,.034,.40),(-1,.068,.46))): b=s.hd(x*.098,.075,z);p=[s.free(v) for v in (b,b+V(x*.020,-.05,.012),b+V(x*.030,-.15,.030),b+V(x*.040,-l*.7,.055),b+V(x*.036,-l,.060))];s.shared('sb',i,4,lambda **c:s.lock(p,.0165,lp,W_,7,11,tip=.6,dens=.8,**c))
    for x,y,z in ((.040,.150,-.050),(-.030,.156,-.046),(.010,.140,-.082),(-.066,.128,-.040)): s.dome(s.hd(x,y,z),norm(V(x*3,1,-.6)),.0085,.006,cy,s.w1(head=1),nu=6,low=1)
    hoops(s,.026,.0050);s.bust();s.arms();s.mitts()
    legs(s,TR,loose=1.40,strap=0x41353a,cuff=mul(TR,.80),seed=4);s.legring(fab(G_,folds=.4,trim=mul(G_,1.15),tw=.005),.205,.250,.0160,.008)
    # ---- halter top: crossed white bands with gold edges
    def ht(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;d=np.abs((x+.020)*.62-(y-1.610)*.78)-.0062;e=np.abs((x-.020)*.62+(y-1.610)*.78)-.0062;o=mix(o,G_,aaw(np.where(x<.02,e,9.),q)*f*(y>1.53));return mix(o,G_,aaw(d,q)*f*(y>1.49))
    s.top(fab(W,trim=G_,tw=.0200,folds=.8,seed=2,over=ht),lambda a:1.462+0*a,lambda a:1.772-.020*np.exp(-(a/.30)**2)-.165*ss(.70,1.35,np.abs(a)),None,.013,nu=44,nv=12,inner=False,name='halter');s.collar(fab(W,trim=G_,tw=.008,folds=.4),fab(mul(W,.7)),h=.044,r=.080,open_=.10,flare=.006,y=1.770,thick=.008)
    for sg in (1,-1): s.strip([(sg*.60,1.728),(sg*.85,1.748),(sg*1.15,1.756)],.019,fab(W,trim=G_,tw=.0065,folds=.3),.020,.010,n=8)
    s.ring(fab(W,trim=G_,tw=.018,folds=.5,ends=True),.205,.262,.0085,.008,name='armband');s.ring(fab(W,trim=G_,tw=.030,folds=.7,ends=True),.470,.700,.0120,.009,n=6,flare=.008,name='bracer')
    # ---- belt, sun cloth, split skirt
    s.belt(fab(G_,folds=.7,fs=.5,trim=mul(G_,.78),tw=.004),1.240,.036,.036,mat='cloth');lin=fab(mul(W,.72),folds=.6)
    sk=lambda sd:fab(W,trim=G_,tw=.0380,folds=1.1,seed=sd)
    s.skirt(sk(3),1.225,lambda a:.800-.06*ss(.6,1.5,a),.40,1.85,.52,.036,.018,7,nu=18,nv=9,lining=lin);s.skirt(sk(5),1.225,lambda a:.820-.05*ss(-.4,-1.4,a),-1.85,-.40,.48,.036,.016,7,nu=16,nv=8,lining=lin);s.skirt(sk(7),1.225,lambda a:.840+0*a,1.90,2*np.pi-1.85,.50,.030,.018,8,nu=20,nv=9,lining=lin);s.skirt(sk(8),1.232,lambda a:1.075+0*a,.50,1.9,.40,.046,.012,7,nu=14,nv=5,lining=lin);s.skirt(sk(9),1.232,lambda a:1.075+0*a,-1.9,-.50,.40,.046,.012,7,nu=14,nv=5,lining=lin)
    s.panel(fab(W,trim=G_,tw=.0290,folds=.8,seed=2,over=both_(lambda q,o:mix(o,G_,aaw(np.abs(np.abs(q['x'])*.55+(.105-(q['Lv']-q['t'])))-.0110,q)),lambda q,o:(lambda x,y:mix(mix(o,0xc27a06,aaw(sun_(x,y,.098,10)-.0045,q)),0xffb806,aaw(sun_(x,y,.098,10),q)))(q['x'],q['t']-.150))),-.02,.112,1.238,.770,.062,.10,.070,lining=lin,taper=.18)
    s.pouch(1.10,1.090,.078,.068,.040,LE,out=.084,W=s.w1(hips=.45,legA=.55));s.pouch(-1.80,1.080,.040,.056,.028,LE,out=.066,W=s.w1(hips=.45,legB=.55))
    return s
CAST=dict(nyla=nyla,malik=malik,solene=solene,rafael=rafael,aaliyah=aaliyah)
