"""The attack team, drawn after its character sheet: Kairo, Zaria, Makoa, Amara, Diego."""
from look import *
def kairo():
    """KAIRO, gale runner: a sage green pocket vest, yellow fist wraps, a mane of long locs with gold bands"""
    SK=0x7b442e;GR=0x5d7a4c;Y=0xeab144;BK=0x2a2629;PU=0x4d4042
    s=man(SK,beard=(trimmed(),),sw=.236,bulk=1.06,arm=1.20)
    J=s.J;s.hairset(s.hd(0,.02,.10),s.hd(.02,-.22,.20));s.scalp(rows=12,off=.008,paint=s.hairp(rows=12,hi=1.4))
    s.locs(54,.60,.0230,s.locp(0x201920),(.04,-.45,.30),1.9,.05,.0,.60,5,.25,.04,None,False,.62,0xe6ae40,7,10,m=6,tip=.80,keep=lambda n:n[2]>-.02 or (abs(n[0])>.90 and n[1]<.35));s.locs(26,.26,.0225,s.locp(0x201920),(.02,.02,.75),.70,.16,.45,.60,9,.20,.05,None,True,.25,0xe6ae40,7,8,m=4,tip=.8,keep=lambda n:n[1]>.35)
    for sg in (1,-1): # the long ones that fall over the shoulders, each with its golden bands
        for j,(x0,x1,z1,l) in enumerate(((.094,.150,-.060,.40),(.104,.180,-.020,.46),(.110,.206,.030,.42),(.100,.165,.060,.50))): p=[s.hd(sg*x0*.55,.135,.020+.02*j)]+[s.free(v) for v in (s.hd(sg*x0*1.12,.085,.012+.016*j),s.hc+V(sg*lerp(x0,x1,.45),-.06,z1*.4+.01),s.hc+V(sg*lerp(x0,x1,.85),-.20,z1),s.hc+V(sg*x1,-l,z1))];s.shared('kl',j+(sg>0)*4,4,lambda **c:s.lock(p,.0235,s.locp(0x201920),s.hairw(),7,10,tip=.8,dens=.8,**c));[s._cuff(p,t_,.0240,steel(0xe6ae40,mul(0xe6ae40,1.3),.002,wear=0),s.hairw()) for t_ in ((.62,.86) if j%2 else (.74,))]
    hoops(s,.021,.0050);s.throat(1.70);s.arms(t1=.62);s.handwrap(Y,.50,.80,.60,off=.0095);s.mitts(wrapglove(Y));s.ring(fab(CRM,folds=.3),.455,.505,.0140,.010,name='cuffring')
    legs(s,jag(BK,Y,[(1.15,.55,.012),(.96,.42,.024),(.80,.78,.030),(.66,.34,.032),(.55,.58,.034),(.42,.35,.028)],dark=0x17151a,out=0x4f6a42),loose=1.40,strap=0x584757)
    # ---- the vest: a wide standing collar, thick shoulder caps, a zip, four pockets
    def vs(q): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;o=fill(len(x),GR);o=mix(o,mul(GR,.80),aaw(np.abs(np.abs(x)-.118)*-1+.038,q)*f*(y<1.60));o=mix(o,mul(GR,.52),aaw(np.minimum(np.abs(np.abs(x)-.080)-.0014,np.maximum(np.abs(y-1.615)-.0014,np.abs(x)-.16)),q)*f);return mix(o,mul(GR,.42),aaw(np.abs(x)-.0032,q)*f)
    s.top(fab(vs,trim=mul(GR,1.20),tw=.011,folds=.8,seed=6),1.262,lambda a:1.772-.030*np.exp(-(a/.30)**2),None,.026,nu=40,nv=12,thick=.013,fold=.004,name='vest')
    s.sleeve(fab(mul(GR,1.06),trim=mul(GR,1.24),tw=.012,folds=.5,ends=True),-.066,.012,.016,fold=.2,nu=20,nv=5,thick=.013,name='shouldercap');s.collar(fab(mul(GR,1.06),trim=mul(GR,1.24),tw=.011,folds=.5),fab(mul(GR,.62)),h=.088,r=.104,open_=.34,flare=.030,y=1.756,thick=.012)
    for a,h_,w,hh in ((.62,1.395,.030,.042),(.24,1.395,.030,.042),(-.24,1.395,.030,.042),(-.62,1.395,.030,.042),(.52,1.545,.036,.036),(-.52,1.545,.036,.036)): p,_=s.at(a,h_,.044);s.pouch(a,0,w,hh,.017,GR,c=p,W=s.w1(chest=.7,spine=.3),stud=mul(GR,.55))
    # ---- waist: a wrapped yellow sash, dark straps, a bag on the left thigh
    s.obi(fab(wrapcloth(Y),folds=.5,fs=.6),1.246,.030,.034,thick=.013);tied(s,Y,.22,1.240,((-.050,.27,.030),(.030,.33,.032)),.92,.062,paint=fab(wrapcloth(Y,.034),folds=.6,fs=.6,trim=mul(Y,.80),tw=.004))
    s.belt(PU,1.196,.017,.046,tilt=-.012);s.panel(fab(GR,folds=1.,trim=mul(GR,.7),tw=.004),-1.15,.062,1.220,.900,.034,.05);s.panel(fab(Y,folds=1.,trim=mul(Y,.75),tw=.004),1.02,.050,1.222,.985,.034,.09,.07);thighbag(s,-1,.985,PU,w=.062,h=.076,d=.036)
    return s
def zaria():
    """ZARIA, scarlet ibis: a mantle of red leaves, a black bodice with gold edges, dark red braids"""
    SK=0x925036;R=0xc23a38;DR=0x7e2c34;BK=0x2c2126;G_=0xe2a642
    s=lady(SK,hair=0x6e2229,iris=0x8e3c18,browc=0x2a1518)
    KN=s.hd(.006,.158,.040);s.hairset(KN+V(0,-.02,.05),KN+V(0,-.40,.14));lp=s.locp(0x9c2f2a);s.crown((.005,.150,.040),16,s.hairp(0x902c28,rows=16,hi=1.7),.013,.010)
    s.tail(KN+V(0,.030,0),(-.10,.75,.55),32,.62,.0205,lp,.80,(-.34,-.10,.26),1.05,.010,.04,8,seg=11,flat=.95,vary=.30,pts=8,prof=([0,.1,.9,1],[.85,1.05,.95,.40]),key='braids',m=6);s.tail(KN+V(0,.030,0),(0,1,.1),9,.20,.0200,lp,1.2,(-.2,.0,.25),1.3,.0,.05,9,seg=8,flat=.95,prof=([0,.1,.9,1],[.85,1.05,.95,.40]),key='braids',m=6,W=s.w1(head=.6,hair0=.4));hairring(s,KN+V(0,.020,-.002),(0,1,.25),.040,.0095,n=2)
    hoops(s,.027,.0050);s.bust();s.arms();s.mitts()
    legs(s,jag(DR,G_,[(1.15,.30,.006),(.95,.34,.007),(.86,.50,.016),(.74,.32,.013),(.72,.48,.022),(.56,.42,.012),(.42,.62,.007)],dark=0x4a1a20),loose=1.32,strap=0x54424f,trim=None,cuff=0x5a1f26,seed=4);thighbag(s,-1,.960,0x4e3a42,w=.050,h=.058,d=.030)
    s.legring(gold(.002),.190,.204,.0215,.006,mat='metal')
    # ---- bodice, gold collar
    def bd(q,o): P=q['P'];x,y=np.abs(P[:,0]),P[:,1];d=np.abs(x*.92-(1.640-y)*.55+.004)-.0042;return mix(o,G_,aaw(np.where((y<1.640)&(y>1.505),d,9.),q)*(P[:,2]<0))
    s.top(fab(BK,trim=G_,tw=.0075,folds=.6,over=bd),lambda a:1.488-.020*np.exp(-(a/.30)**2),lambda a:1.655-.040*np.exp(-(a/.18)**2)-.030*ss(.9,2.,np.abs(a)),None,.012,nu=40,nv=8,inner=False,name='bodice')
    for sg in (1,-1): s.strip([(sg*.20,1.625),(sg*.30,1.690),(sg*.44,1.750),(sg*.95,1.790)],.0065,gold(.002),.013,.006,n=12,mat='metal')
    a=np.linspace(-np.pi,np.pi,33);s.tube(np.array([V(math.sin(x)*.074,1.795+.012*-math.cos(x),.018-math.cos(x)*.074) for x in a]),.0062,gold(.002),s.w1(chest=.6,neck=.4),7,'metal',name='torque',up=(0,1,0))
    # ---- the mantle
    P1=featherp(0x8e2a2c,0xc23a38,0xd84a42,(.20,.60));P2=featherp(0xa83233,0xd04440,0xd84a42,(.20,.60));P3=featherp(0x9c2e30,0xd04440,0xe8a23c,(.25,.75))
    def wing():
        S=s.J['shoulderA'];W=s.w1(clavA=.50,shM_A=.50);O=S+V(-.052,.052,.004)
        for k,(n_,l,w,r0) in enumerate(((12,.330,.050,.060),(11,.255,.050,.042),(9,.165,.044,.018))):
            for i in range(n_):
                a=lerp(-1.75,1.75,(i+.25*(k%2))/(n_-1));d=norm(V(math.cos(a)*.95+.10,-.62+.30*k,math.sin(a)*.95));b=O+norm(V(math.cos(a),.10,math.sin(a)))*r0+V(0,.010*k-.004,0);s.feather(b,b+d*l*(1-.12*(i%2)),w,(P3 if (i*3+k)%7==2 else P1 if k==0 else P2),W,norm(V(math.cos(a),1.,math.sin(a))),i,3,.12+.02*k,key='wing%d%d'%(k,(i*3+k)%7==2),low=3 if i%2==0 else 2)
    s.on('AB',wing);s.on('AB',lambda:s.flower(s.J['shoulderA']+V(-.090,.018,-.092),(-.1,.25,-1),.024,0xd04440,0xe8a23c,s.w1(clavA=.6,chest=.4),low=2))
    # ---- waist
    s.belt(fab(0x5e3a2c,folds=0,mat=2,trim=G_,tw=.008),1.238,.030,.032);s.belt(fab(G_,folds=0),1.278,.0065,.024,mat='metal')
    pet=lambda sd:fab(R,trim=G_,tw=.010,folds=1.,seed=sd)
    s.skirt(pet(2),1.225,lambda a:1.035-.055*np.cos((a+.95)*3.),-1.75,-.28,.46,.036,.008,6,nu=16,nv=7,lining=fab(DR));s.panel(fab(0xa83233,folds=1.,seed=5),-1.10,.052,1.200,.955,.024,.10,.10,ragged=.0,taper=-.2);s.panel(fab(DR,folds=1.,seed=7),-1.75,.070,1.210,.900,.026,.10,.08);s.panel(fab(DR,folds=1.,seed=8),1.35,.070,1.210,.915,.026,.10,.08);s.panel(fab(0x9c2e30,folds=1.,seed=9),3.05,.120,1.215,.780,.020,.10,.08,lining=fab(DR))
    dia=lambda x,y,r:np.abs(x)*1.5+np.abs(y)-r
    s.panel(fab(R,trim=G_,tw=.011,folds=.8,seed=3,over=both_(swirls(0xa93034,.050,.0028,2),lambda q,o:mix(o,G_,aaw(np.abs(q['Lv']-q['t']-.098)-.0028,q)),rowof(dia,CRM,.018,.068,.030),rowof(tri_,G_,.020,.028,.030))),.34,.068,1.232,.745,.052,.09,lining=fab(DR))
    s.panel(fab(BK,trim=G_,tw=.007,folds=.7),-.10,.030,1.225,.800,.040,.08,.02)
    # ---- gold on the arms
    s.ring(fab(0x5e2f2c,folds=.4,mat=2,trim=mul(0x5e2f2c,1.3),tw=.004,ends=True),.560,.720,.0080,.007,name='bracer')
    for t in (.545,.640,.715): s.ring(gold(.003),t,t+.020,.0150,.009,mat='metal',name='bangle')
    return s
def makoa():
    """MAKOA, fists of the volcano: a black tunic with cream edges, a blue cloth over the shoulder, forearms of cooling rock"""
    SK=0x82472e;BL=0x3a55b4;BK=0x2f2a2e;TR=0xc9a583;NV=0x3f3c68;PU=0x4e3f41
    s=man(SK,beard=(fullbeard(),),sw=.278,bulk=1.30,arm=1.46,leg=1.08,head=1.12)
    J=s.J;s.scalp(rows=10,off=.012,paint=s.hairp(rows=10,hi=1.4));s.locs(42,.135,.0225,s.locp(0x1f1a20),(0,.02,.05),.45,.07,.10,.62,3,.25,.08,None,True,0,0,7,6,m=5,tip=.78);hoops(s,.015,.0052)
    # ---- fists of rock: round and heavy, split by glowing seams
    rk0=0x4a3e4c;lv=lavap(rock=rk0,hot=0xff5c12,core=0xffb040,s=30,w=.135,seed=2,cell=.118);A0=.36
    def blend(q): return ss(A0-.02,A0+.08,(q['P']-J['shoulderA'])@s.hu)
    AR=lavap(rock=rk0,hot=0xff5c12,core=0xffb040,s=30,w=.135,skin=SK,cell=.118,fade=blend);s.arms(t1=.36);cen=cellmap(.05)
    def rk(q): o,g_=lv(q);return dict(rgb=o,mat=np.where(g_>.25,5,2),spec=.25)
    plain=rk
    def forearm():
        ts=np.linspace(.31,.80,11);P,D=s.arm(s.Ar,ts,18,(I2(ts,[.31,.40,.60,.80],[.002,.022,.040,.042]))[:,None]);P[:,-1]=P[:,0];s.surf(P,glowing(AR),s.armw(),D,'leather',wrap=True,name='embers',dens=1.)
        rs=np.random.RandomState(7);u=s.hu;S=J['shoulderA'];W=s.armw();k=0
        for t,n_,rr,sz in ((.440,6,.066,.060),(.530,7,.090,.070),(.625,7,.106,.074),(.720,7,.108,.072)):
            for i in range(n_): a=(i+.5*(k%2))/n_*6.283+rs.uniform(-.1,.1);d=s.hf*math.cos(a)+s.hb*math.sin(a);R=np.stack([np.cross(d,u),u,d],1);s.rock(S+u*(t+rs.uniform(-.01,.01))+d*rr,(sz*.92,sz*.84,sz*.52),W,rk,seed=k*7+i,R=R,nu=7,nv=4,m=6,key='rock')
            k+=1
    def fist():
        K=J['knuckA'];u=s.hu;W=s.w1(handA=1);WF=s.w1(fingA=.75,handA=.25);b,f_=s.hb,s.hf
        s.rock(K-u*.006,(.118,.118,.104),W,rk,seed=61,R=np.stack([f_,u,b],1),nu=9,nv=5,key='palmrock',m=1)
        for i in range(4): z=(1.5-i)*.058;s.rock(K+u*.098+f_*z+b*.030,(.037,.056,.052),WF,rk,seed=40+i,R=np.stack([f_,u,b],1),m=4,key='kn%d'%(i%2));s.rock(K+u*.136+f_*z-b*.034,(.034,.046,.050),WF,plain,seed=50+i,R=np.stack([f_,u,b],1),m=4,key='kp')
        s.rock(K+f_*.118-b*.010+u*.020,(.046,.072,.050),s.w1(handA=1),plain,seed=70,R=np.stack([f_,norm(u+f_*.35),b],1),m=1,key='thumb')
    s.on('AB',forearm);s.on('AB',fist);s.throat(1.68)
    legs(s,TR,loose=1.50,strap=NV,seed=5,bare=True)
    # ---- tunic
    def seam(q,o): P=q['P'];x,y=P[:,0],P[:,1];c=-.020-.10*np.clip(y-1.40,0,.4);f=P[:,2]<0;return mix(mix(o,mul(CRM,.45),aaw(np.abs(x-c)-.0150,q)*f*(y<1.70)),CRM,aaw(np.abs(x-c)-.0125,q)*f*(y<1.70))
    s.top(fab(BK,trim=CRM,tw=.013,folds=1.,seed=3,over=seam),1.245,lambda a:1.770-.045*np.exp(-(a/.34)**2),None,.018,nu=40,nv=12,thick=.011,name='tunic')
    p,D=s.at(.66,1.700,.030);s.plaque(p,D+V(0,.3,0),.030,.036,steel(0x7a4a34,0xe8b458,.008,mat=2,wear=0),s.w1(chest=.7,clavA=.3),thick=.010,bw=.006);p2=p+norm(D+V(0,.3,0))*.012;s.plaque(p2,D+V(0,.3,0),.010,.015,gold(.004),s.w1(chest=.7,clavA=.3),thick=.007,low=2)
    # ---- the blue cloth: round the neck, over the shoulder and across the chest
    bl=lambda sd:fab(BL,folds=1.2,fs=.6,seed=sd);s.scarf(bl(4),.112,.036,1.785,2,.034)
    s.strip([(1.25,1.775),(.80,1.755),(.30,1.690),(-.25,1.590),(-.75,1.500),(-1.15,1.440)],np.linspace(.058,.046,15),bl(6),.040,.012,n=14,nw=5);s.strip([(1.25,1.775),(1.75,1.740),(2.3,1.690),(2.9,1.620)],.060,bl(7),.042,.012,n=10,nw=5)
    # ---- waist: sash, wave cloths
    wv=lambda sd,x0,up,r,f=1:fab(BL,trim=CRM,tw=.012,folds=.7,seed=sd,over=both_(lambda q,o:mix(o,CRM,aaw(.112-(q['Lv']-q['t'])*1.,q)*1.),lambda q,o:mix(o,BL,aaw(np.maximum(.128-(q['Lv']-q['t']),0*q['x']-1),q)),on_(wave_,CRM,x0,up,r,flip=f)))
    s.skirt(fab(BK,trim=mul(BK,1.4),tw=.006,folds=1.),1.225,lambda a:1.02+0*a,-np.pi,np.pi,.36,.024,.014,8,nu=32,nv=5,name='tunicskirt')
    s.skirt(wv(4,-.098,.064,.054),1.222,.820,.14,1.30,.40,.048,.008,6,nu=14,nv=7,lining=fab(mul(BL,.6)));s.skirt(wv(5,.080,.066,.054,-1),1.222,.850,-1.55,-.34,.40,.046,.008,6,nu=16,nv=7,lining=fab(mul(BL,.6)));s.skirt(wv(6,0,.070,.048),1.222,.950,1.75,2*np.pi-1.75,.40,.034,.014,8,nu=22,nv=7,lining=fab(mul(BL,.6)))
    s.obi(fab(BL,folds=1.4,fs=.55,dirs=(1.,.2),seed=3),1.262,.042,.036,thick=.015,wob=.004);tied(s,BL,-.16,1.258,((-.030,.32,.026),(.034,.42,.036)),1.2,.074,seed=9)
    s.belt(PU,1.182,.018,.058,tilt=-.016);s.pouch(.98,1.060,.062,.078,.036,PU,out=.078,W=s.w1(hips=.4,legA=.6))
    return s
def amara():
    """AMARA, ember of the night: silver locs tied high, a violet robe off the shoulders with golden flames"""
    SK=0x8e4d31;P0=0x62397a;P1=0x4a2a5e;G_=0xe2a642;TR=0x46364a;BD=0x3c2c44
    s=lady(SK,hair=0xb9a7a8,iris=0x6f7a52,browc=0x2c2226)
    KN=s.hd(.010,.150,.020);s.hairset(KN+V(.06,.0,.04),KN+V(.15,-.20,.08));lp=s.locp(0xd0bebc);s.crown((.010,.145,.020),13,s.hairp(0xc8b6b4,rows=13,hi=1.2),.015,.012)
    # the locs climb, then fall to her right in thick loops held by gold bands
    rs=np.random.RandomState(4);cy=gold(.002);W=s.hairw()
    for i in range(15):
        k=i/14;a=lerp(-.9,2.5,k);top=.085+.045*math.sin(k*3.1)+.02*rs.rand();x1=.075+.105*rs.rand()+.02*(i%3);z=lerp(-.050,.100,(i*5%15)/14);l=.20+.24*rs.rand();b=KN+V(math.cos(a)*.026,.004,math.sin(a)*.026);p=[b,b+V(.020,top*.75,z*.3),b+V(x1*.62,top*1.0,z*.7),b+V(x1*1.15,top*.45,z),b+V(x1*1.42,-l*.35,z*1.1+.01),b+V(x1*1.45,-l*.75,z*1.1+.02),b+V(x1*1.35,-l,z*1.05+.02)];p=[s.free(q,True) for q in p];s.shared('wl',i,5,lambda **c:s.lock(p,.0195,lp,W,7,12,tip=.80,dens=.8,**c))
        for t in ((.60,) if i%3 else (.45,.86)): s.shared('wc',0,1,lambda **c:s._cuff(p,t+.05*rs.uniform(-1,1),.0200,cy,W,l=.024,**c))
    for i in range(7): a=-1.0+i*.55;b=KN+V(math.cos(a)*.020,0,math.sin(a)*.020);p=[b,b+V(-.030-.01*(i%2),.055,-.02+.02*(i%3)),b+V(-.075,.050,.0+.022*(i%3)),b+V(-.105,-.010,.01+.02*(i%3)),b+V(-.110,-.075,.02+.02*(i%3))];p=[s.free(q,True) for q in p];s.shared('ws',i,3,lambda **c:s.lock(p,.0185,lp,s.w1(head=.7,hair0=.3),7,9,tip=.8,dens=.8,**c))
    hoops(s,.027,.0050);s.bust();s.arms();s.mitts(fab(BD,folds=.4,mat=2,trim=mul(BD,1.4),tw=.004));s.ring(fab(BD,folds=.5,trim=mul(BD,1.4),tw=.005,ends=True),.655,.745,.0085,.007,name='bracer')
    legs(s,TR,loose=1.30,strap=0x4a3850,cuff=0x3a2c40,seed=8)
    # ---- bodice with its seams, broad straps to the neck
    def bd(q,o): P=q['P'];x,y=P[:,0],P[:,1];ax=np.abs(x);f=P[:,2]<0;o=mix(o,P1,aaw(np.abs(ax-.050-.10*np.clip(1.50-y,0,1)*-.2)-.0018,q)*f*(y<1.56));o=mix(o,P1,aaw(np.abs(ax-.105)-.0018,q)*f*(y<1.54));d=np.abs(np.hypot(x,(y-1.690)*.9)-.092)-.0052;o=mix(o,BD,aaw(np.hypot(x,(y-1.690)*.9)-.092,q)*f);return mix(o,G_,aaw(np.where(y<1.690,d,9.),q)*f)
    s.top(fab(P0,folds=.7,trim=P1,tw=.007,over=bd,seed=2),1.300,lambda a:1.735-.012*np.exp(-(a/.25)**2)-.115*ss(.62,1.35,np.abs(a))+.02*ss(2.2,3.,np.abs(a)),None,.012,nu=42,nv=11,inner=False,name='bodice')
    for sg in (1,-1): s.strip([(sg*.60,1.700),(sg*.85,1.738),(sg*1.2,1.756),(sg*1.9,1.754),(sg*2.55,1.700)],.0145,fab(P1,folds=.3,trim=mul(P1,1.4),tw=.004),.016,.009,n=16)
    # ---- the robe, slipped off the shoulders
    lin=fab(P1,folds=.7,seed=3);fl=lambda up,r,x0=0.,f=1:on_(flame_,G_,x0,up,r,line=mul(P0,.6),flip=f)
    def roll(): ts=np.array([.075,.095,.150,.215,.240]);P,D=s.arm(s.Ar,ts,22,np.array([.014,.034,.046,.040,.020])[:,None]);P[:,-1]=P[:,0];s.sheet(P,.012,fab(P0,folds=1.3,fs=.5,seed=6),s.armw(),D,name='robefold',wrap=True,inner=True)
    s.on('AB',roll);s.bigsleeve(fab(P0,trim=G_,tw=.0095,folds=1.1,seed=7,ends=True,dirs=(.9,.3),over=lambda q,o:mix(o,G_,aaw(np.minimum(flame_((q['x']+.0),q['Lv']-q['t']-.075,.055),flame_(q['x']+.075,q['Lv']-q['t']-.055,.038)),q))),.150,.590,.080,.140,2.1,.66,lining=lin,nu=26,nv=11,point=.10,fold=.012)
    s.tailbone(1.235);cor=lambda q,o:mix(o,G_,aaw(np.minimum(np.minimum(flame_(q['s']-.120,q['Lv']-q['t']-.185,.150),flame_(q['s']-.265,q['Lv']-q['t']-.120,.090)),np.minimum(flame_(q['Lu']-q['s']-.120,q['Lv']-q['t']-.185,.150),flame_(q['Lu']-q['s']-.265,q['Lv']-q['t']-.120,.090))),q))
    s.skirt(fab(P0,trim=G_,tw=.0130,folds=1.2,seed=9,over=cor),1.255,lambda a:.605+.04*np.cos(a),.20,2*np.pi-.20,.62,.026,.024,10,nu=44,nv=14,lining=lin,W=s.robew(1.24),name='robeskirt');s.panel(fab(P1,folds=1.,seed=4),0,.060,1.235,1.00,.018,.03,.06)
    s.skirt(fab(P0,folds=1.,seed=12,trim=P1,tw=.005),1.300,1.165,-np.pi,np.pi,.30,.012,.010,8,nu=32,nv=4,name='peplum')
    ropeknot(s,CRM,.04,1.268,.0135,.040,2,((-.022,.27),(.030,.34)),1.45)
    return s
def diego():
    """DIEGO, frog blade: a green hood with two big eyes, a mask, bare arms with striped bracers"""
    SK=0x975335;G=0x63803f;DG=0x46602f;Y=0xdccb78;CR=0xe8cca8;BK=0x302a32;TR=0xc9a57e;PU=0x55434a
    s=man(SK,sw=.220,bulk=1.0,arm=1.10,head=1.16)
    J=s.J;h=s.hh;c=s.hc;fw=s.w1(head=1);s.scalp(rows=9,off=.010,paint=s.hairp(rows=9,hi=1.4))
    for i,(x,y1,sw,r) in enumerate(((-.062,.074,-.020,.0165),(-.040,.082,-.018,.0175),(-.014,.086,-.010,.0180),(.012,.086,.010,.0180),(.038,.082,.018,.0175),(.060,.074,.020,.0165))): s.clump([s.hd(x*.8,.128,-.050),s.hd(x,.120,-.092),s.hd(x+sw*.5,.104,-.112),s.hd(x+sw,y1+.004,-.110)],r,s.hairp(),fw,6,6,.8,up=(1,0,0),key='fr',i=i,m=3,prof=([0,.15,.5,.8,1],[.8,1.05,1.05,.75,.30]))
    # ---- hood with golden rim, spots and the two eyes
    def hp(q):
        P=(q['P']-c)/h;ax=np.abs(P[:,0]);y,z=P[:,1],P[:,2];d=9*np.ones(len(ax))
        for a,b,e,r in ((.122,.120,-.045,.017),(.142,.082,-.030,.021),(.150,.040,-.050,.015),(.150,.100,.030,.024),(.100,.170,.090,.022),(.155,.020,.060,.020)): d=np.minimum(d,np.where(ax>.085,np.hypot(y-b,z-e)-r,9.))
        return mix(fill(len(ax),G),Y,aaw(d*h[1],q))
    s.hoodup(fab(hp,trim=Y,tw=.013,folds=.9,seed=3),fab(DG,folds=.6),rx=.160,ry=.192,back=.195,front=-.122,cy=.012,open_=2.62,peak=.010,rim=(.74,.80))
    for sg in (1,-1):
        e=c+V(sg*.096,.196,-.050)*h;n=norm(V(sg*.28,.10,-1.))
        def eye(q,e=e,n=n): d=norm(q['P']-e);k=d@n;o=fill(len(k),G);px=dict(px=q['px']/.05);o=mix(o,0x2e3a22,aaw(.30-k,px));o=mix(o,0xe6cd84,aaw(.36-k,px));o=mix(o,0x1c181c,aaw(.86-k,px));u_=d-n*k[:,None];return dict(rgb=mix(o,0xffffff,aaw(np.hypot(u_[:,0]+.14,u_[:,1]-.18)-.08,px)*(k>.5)),spec=.6,ao=.2)
        s.surf(np.array([[e+V(math.cos(a)*math.cos(b),math.sin(b),math.sin(a)*math.cos(b))*V(.050,.053,.050) for a in np.linspace(0,6.2832,17)] for b in np.linspace(-1.5,1.5,11)]),eye,fw,e,'leather',wrap=True,name='frogeye',dens=1.4,low=3)
    # ---- the cloth over nose and mouth
    a=np.linspace(-1.46,1.46,19);vs=np.linspace(0,1,8)[:,None];top=lambda a_:-.040+.014*np.exp(-(a_/.22)**2)+.004*np.abs(a_);y=top(a)[None]*(1-vs)+(-.122+.030*np.abs(a)[None])*vs;D=np.stack([np.sin(a),0*a,-np.cos(a)],-1);O=np.stack([0*y,y,0*y-.010],-1);M=cast(s.vis.H,O,np.repeat(D[None],8,0),.24,.0080,.002)*h+c;s.sheet(M,.005,fab(BK,trim=mul(BK,1.35),tw=.004,folds=.6,fs=.5),fw,np.repeat(D[None],8,0),name='mask',inner=False,dens=1.2)
    s.arms(t1=.62);s.mitts(fab(BK,folds=.4,mat=2,trim=mul(BK,1.4),tw=.004));s.ring(fab(CR,folds=.7,fs=.5),.215,.262,.0085,.008,name='armband')
    def br(q): t=q['v'];o=fill(len(t),G);return mix(o,Y,aaw(np.minimum(np.abs(q['t']-.050+.10*(q['u']-.5)*0)-.0065,np.abs(q['t']-.092)-.0065),q))
    s.ring(fab(br,trim=CR,tw=.012,folds=.7,fs=.6,ends=True),.485,.670,.0115,.009,n=6,name='bracer')
    legs(s,TR,loose=1.45,strap=0x322a30,seed=7);s.legring(fab(BK,folds=.3),.205,.236,.0130,.006)
    s.on('A',lambda:s.sheet(s.footr(np.linspace(-.036,.030,4),np.linspace(-np.pi*.60,np.pi*.60,13),.0150)[0],.005,fab(DG,trim=mul(DG,1.4),tw=.005,folds=.4),s.footw(),s.footr(np.linspace(-.036,.030,4),np.linspace(-np.pi*.60,np.pi*.60,13),.0150)[1],'leather',name='strap',inner=False))
    # ---- tunic: crossed in front, wide collar, short skirts
    def cr(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;d=np.abs((x-.115)*.72+(y-1.340)*.70)-.0080;o=mix(o,DG,aaw(-((x-.115)*.72+(y-1.340)*.70),q)*f*.0);return mix(mix(o,mul(G,.5),aaw(d-.002,q)*f),Y,aaw(d,q)*f)
    s.throat(1.70);s.top(fab(G,trim=Y,tw=.010,folds=1.2,seed=5,over=cr),1.262,lambda a:1.765-.030*np.exp(-(a/.30)**2),None,.020,nu=40,nv=12,thick=.011,fold=.006,name='tunic')
    s.sleeve(fab(G,trim=Y,tw=.010,folds=.7,ends=True),-.066,.026,.020,fold=.3,nu=20,nv=5,name='shouldercap');s.scarf(fab(G,folds=1.3,fs=.5,seed=4),.120,.034,1.765,2,.050);s.strip([(.62,1.775),(.44,1.700),(.18,1.610),(-.05,1.560)],.0100,fab(Y,folds=.3),.034,.007,n=10);s.strip([(-.62,1.775),(-.44,1.700),(-.18,1.610),(.05,1.560)],.0100,fab(Y,folds=.3),.032,.007,n=10)
    sp=lambda q,o:mix(o,Y,aaw(np.minimum.reduce([np.hypot(q['x']-a,q['Lv']-q['t']-b)-r for a,b,r in ((.010,.060,.017),(.044,.100,.019),(-.012,.110,.015),(.030,.160,.013),(-.040,.075,.011),(.064,.050,.010))]),q))
    def dots(q,o): P=q['P'];a_=np.arctan2(P[:,0],-P[:,2]);return mix(o,Y,aaw(np.minimum.reduce([np.hypot((a_-a)*.17,P[:,1]-y)-r for a,y,r in ((.50,1.045,.017),(.92,1.090,.014),(1.32,1.040,.018),(1.80,1.085,.014),(-.42,1.050,.016),(-1.45,1.045,.018),(-1.95,1.090,.015),(2.4,1.05,.017),(-2.5,1.05,.017))]),q))
    s.skirt(fab(G,trim=Y,tw=.010,folds=1.1,seed=6,over=dots),1.225,lambda a:.995+.03*np.sin(a*3),.30,2*np.pi-.20,.44,.026,.016,9,nu=36,nv=6,lining=fab(DG));s.panel(fab(G,trim=Y,tw=.012,folds=.9,seed=8,over=sp),-.78,.092,1.225,.775,.046,.17,.07,lining=fab(DG),taper=.30);s.panel(fab(G,trim=Y,tw=.010,folds=.9,seed=9),2.9,.110,1.225,.800,.030,.12,.05,lining=fab(DG),taper=.2)
    s.obi(fab(BK,folds=.6),1.275,.026,.026,thick=.009);ropeknot(s,CR,-.30,1.246,.0160,.046,1,(),1.5);s.ropebelt(CR,1.234,.0150,.046,1);thighbag(s,1,.965,PU,w=.058,h=.074,d=.034)
    return s
CAST=dict(kairo=kairo,zaria=zaria,makoa=makoa,amara=amara,diego=diego)
