"""The defence team, drawn after its character sheet: Jabari, Darius, Kalina, Baptiste, Taneisha."""
from look import *
CR=0xe9d2b6
def cracks(a=1.16,b=.80,sz=.075,seed=1): # large flat planes and a few pale cracks: stone, shell and lacquer as the sheets paint them
    cm=cellmap(sz,seed)
    def f(q,o): e,i,_=cm(dict(q,x=q['s']));h=hsh(i,3);k=(hsh(i,8)>.55);o=o*(1+(h-.5)*.26)[:,None];o=mix(o,o*b,aaw(np.abs(q['x']*.7+(q['t']-q['Lv']*.72))-.0,q)*0+(q['t']>q['Lv']*.78)*.45);return mix(o,np.clip(o*a+.06,0,1),aaw(e-.0016,q)*k*(q['e']>.012))
    return f
def rivets(col,n=2,dark=.5): # small round heads near the corners of a plate
    def f(q,o): r=np.hypot(np.abs(q['x'])-q['Lu']*.5+.021,np.abs(q['t']-q['Lv']*.5)-q['Lv']*.5+.021);o=mix(o,mul(col,dark),aaw(r-.0066,q));return mix(o,col,aaw(r-.0048,q))
    return f
def slab_(base,rim=CR,bw=.011,seed=1,sz=.080,riv=True): return steel(base,rim,bw,mat=2,wear=0,dark=.62,streak=0,seed=seed,art=both_(cracks(sz=sz,seed=seed),rivets(rim) if riv else (lambda q,o:o)))
def scallop(s,c,n,up,r,W,col=0xf0d6b2,band=None,h=.32,ribs=9,name='scallop',dens=1.1,low=3):
    """a scallop shell: ribs that open from the hinge, a waved edge"""
    n=norm(np.array(n,float));y=np.array(up,float);y=norm(y-n*(y@n));x=np.cross(y,n);c=np.array(c,float);nu=ribs*2;a=np.linspace(-1.36,1.36,nu+1);R=np.array([.03,.28,.55,.80,.96,1.]);P=[]
    for k,q in enumerate(R): rr=r*q*(1+.045*np.cos((a/2.72+.5)*ribs*2*np.pi+np.pi)*(q>.7))*(1-.10*np.abs(a/1.36)**3);z=r*h*(np.sin(np.clip(q,0,1)*np.pi*.78+.22))*(1-.35*np.abs(a/1.36)**2)*(1-.55*(q>.99))+r*.030*q*np.cos((a/2.72+.5)*ribs*2*np.pi+np.pi);P.append(c-y*r*.52+np.outer(np.sin(a)*rr,x)+np.outer(np.cos(a)*rr,y)+np.outer(z,n))
    def pt(q): k=(q['u']*ribs)%1;o=fill(len(k),col);o=mix(o,mul(col,.66),(np.abs(k-.5)>.36)*(q['v']>.08));o=mix(o,mul(col,1.10),(np.abs(k-.42)<.13)*.8);o=mix(o,band,((np.abs(q['v']-.62)<.10)|(np.abs(q['v']-.90)<.07))*.8*(k>.12)) if band is not None else o;return dict(rgb=o,mat=np.full(len(k),2),spec=.3)
    s.surf(np.array(P),pt,W,np.zeros((len(R),nu+1,3))+n,'leather',name=name,dens=dens,low=low)
    for sg in (1,-1): s.solid_box(c-y*r*.50+x*sg*r*.15+n*r*.06,(r*.16,r*.10,r*.07),np.stack([x,y,-n],1),fab(col,folds=0,mat=2),W,'leather',low=1)
    return s
def jabari():
    """JABARI, shell of the reef: turquoise stone rimmed in cream, a round shield with a scallop, a long black beard"""
    SK=0x774128;TQ=0x4fa0a8;CO=0xb8705c;NV=0x2f283e;RB=0x24389a;TR=0xc6a17f;GB=0x2a2f6e
    s=man(SK,hair=0x1b161a,beard=(fullbeard(),),bulk=1.42,sw=.288,arm=1.58,leg=1.10,head=1.14);J=s.J
    s.hairset(s.hd(.06,.05,.08),s.hd(.10,-.10,.16));s.scalp(rows=9,off=.004,paint=lambda q:dict(rgb=mix(fill(len(q['v']),0x5c5480),0x332c4a,(tri(q['u']*60)<.35)*.6),spec=.1));lp=s.locp(0x201a1f)
    rs=np.random.RandomState(4);WH=s.hairw()
    for j in range(44):
        k=(j+.5)/44;a=j*2.39996;r=math.sqrt(k);x=.006+math.sin(a)*r*.082;z=.012+math.cos(a)*r*.092;b=s.hd(x,.128-.055*r*r,z);l=.30*(.75+.4*rs.rand());sd=.95-.55*max(0,-math.cos(a))*r+rs.uniform(-.12,.12);p=[b,b+V(.030*sd+x*.2,.060,-.012+z*.35),b+V(.105*sd+x*.5,.105-.02*r,.010+z*.6),b+V((l*.70)*sd+x*.6,.105-.10*rs.rand(),.030+z*.9),b+V((l*1.0)*sd+x*.7,.070-.20*rs.rand(),.050+z*1.1)];s.shared('jl',j,6,lambda **c:s.lock(p,.0250,lp,WH,8,9,tip=.82,dens=.8,**c))
    hoops(s,.026,.0058);bp=s.hairp(0x211b20,hi=1.3)
    s.beard(0x211b20,64,.074,.0235,seed=3,low_=-.118,top=-.048,wide=1.45,curl=.8);s.beard(0x211b20,26,.105,.0250,seed=8,low_=-.122,top=-.092,wide=.75,curl=.8)
    s.bust();s.arms();s.ring(fab(0xf2dccb,folds=.7,fs=.6,trim=mul(0xf2dccb,.86),tw=.004),.560,.640,.0165,.011,n=5,name='cuff');s.mitts(fab(GB,folds=.4,mat=2,trim=mul(GB,1.4),tw=.004));bracer(s,GB,.625,.745,trim=mul(GB,1.35),tw=.004)
    legs(s,TR,loose=1.80,strap=0x3a3f8a,sole=0x20203c,cuff=mul(TR,.78),band=GB,seed=4)
    # ---- cuirass of four slabs hung from leather straps
    for sg in (1,-1): s.strip([(sg*.50,1.660),(sg*.75,1.726),(sg*1.1,1.758),(sg*1.8,1.745),(sg*2.4,1.66)],.016,fab(0x4a3a40,folds=0,mat=2,trim=0x6a565a,tw=.004),.016,.009,n=12)
    s.top(fab(0x35303a,folds=.6,trim=0x55505c,tw=.006),1.30,1.500,None,.010,nu=34,nv=6,inner=False,name='under')
    for i,(c,w,y1,y0) in enumerate(((.34,.335,1.690,1.505),(-.34,.335,1.690,1.505),(.31,.30,1.492,1.365),(-.31,.30,1.492,1.365))): s.tplate(c,w,lambda d,y1=y1,i=i,c=c:y1-(.040*np.clip(1-d*np.sign(c)*1.,0,2)*.5 if i<2 else 0)*1.,lambda d,y0=y0:y0+.004*np.abs(d),.030+.004*(i<2),6,4,.018,slab_(TQ,CR,.0125,i+1),bw=.0125,rise=.005)
    for i,(c,w,y1,y0) in enumerate(((1.02,.30,1.600,1.380),(-1.02,.30,1.600,1.380),(2.75,.36,1.70,1.40),(-2.75,.36,1.70,1.40),(1.95,.36,1.62,1.38),(-1.95,.36,1.62,1.38))): s.tplate(c,w,y1,y0,.028,5,4,.016,slab_(TQ,CR,.011,i+9),bw=.011,rise=.005)
    s.pauldron(slab_(TQ,CR,.0145,21,.10),3,'AB',1.14,1.40,grow=.016,thick=.017,nu=9,mat='leather',ln=.125)
    # ---- the round shield on the left forearm
    m=V(-1,1,1);u=s.hu*m;n=norm(s.hb*m);c=J['shoulderB']+u*.56+n*.120;f=np.cross(n,u);WS=s.w1(elbowB=.6,twB=.4);R=.225
    def sh(q): X=q['P']-c;r=np.hypot(X@u,X@f);t=np.arctan2(X@u,X@f);o=fill(len(r),0x9a4a38);o=mix(o,0x7a3528,(r<.10)*1.);o=mix(o,CR,aaw(.166-r,q));o=mix(o,0x58a0ac,aaw(.174-r,q));k=np.abs(((t/(2*np.pi)*12)%1)-.5)*2*np.pi/12*r;o=mix(o,mul(CR,.55),aaw(np.hypot(k,r-.198)-.0088,q));o=mix(o,CR,aaw(np.hypot(k,r-.198)-.0066,q));return dict(rgb=mix(o,CR,aaw(R*.975-r,q)*(r>.2)),mat=np.full(len(r),2),spec=.3)
    a=np.linspace(0,2*np.pi,29);P=np.array([[c+u*(math.sin(x)*r)+f*(math.cos(x)*r)+n*z for x in a] for r,z in ((.225,-.020),(.232,.0),(.226,.018),(.172,.024),(.164,.008),(.09,.012),(.0,.014))]);P[:,-1]=P[:,0];s.surf(P,sh,WS,np.zeros(P.shape)+n+(P-c)*.4,'leather',wrap=True,name='shield',dens=.8);bk=np.array([[c+u*(math.sin(x)*r)+f*(math.cos(x)*r)+n*z for x in a] for r,z in ((.225,-.020),(.14,-.030),(0,-.034))]);bk[:,-1]=bk[:,0];s.surf(bk,fab(0x5a4038,folds=0,mat=2),WS,np.zeros(bk.shape)-n,'leather',wrap=True,name='shieldback',dens=.3)
    s.scal_up=norm(u*.15-f);scallop(s,c+n*.018+s.scal_up*.004,n,s.scal_up,.198,WS,0xf2d8b4,0xd98062,h=.26,ribs=11,name='shieldshell')
    # ---- belt, scallop, sash, tassets
    s.obi(fab(CO,folds=1.1,fs=.5,dirs=(1.,.1),trim=mul(CO,1.18),tw=.004),1.318,.022,.022,thick=.012);s.obi(fab(NV,folds=1.,fs=.5,dirs=(1.,.1)),1.278,.022,.024,thick=.011);s.obi(fab(CO,folds=1.1,fs=.5,dirs=(1.,.1),trim=mul(CO,1.18),tw=.004),1.236,.022,.032,thick=.012);q=s.rim(0,1.268,.058);scallop(s,q,(0,.1,-1),(0,1,0),.062,s.hipw(1.27),0xf2d8b4,None,h=.36,ribs=7,name='buckle')
    s.panel(fab(RB,trim=0x8a94d4,tw=.008,folds=.7,seed=3),0.,.062,1.226,.615,.052,.10,.045,lining=fab(mul(RB,.6)),taper=.08)
    for i,(a_,w,y1,h_,o_) in enumerate(((.74,.38,1.225,.150,.060),(-.74,.38,1.225,.150,.060),(1.75,.36,1.225,.140,.052),(-1.75,.36,1.225,.140,.052),(2.6,.40,1.225,.140,.050),(-2.6,.40,1.225,.140,.050))): s.tasset(a_,w,y1,h_,o_,.26,slab_(TQ,CR,.014,40+i,.085),nu=6,nv=3,thick=.015,mat='leather',rise=.004)
    for i,(a_,w,y1,h_,o_) in enumerate(((.98,.38,1.095,.145,.100),(-.98,.38,1.095,.160,.100),(1.86,.36,1.105,.130,.104),(-1.86,.36,1.105,.130,.104))): s.tasset(a_,w,y1,h_,o_,.26,slab_(TQ,CR,.014,60+i,.085),nu=6,nv=3,thick=.014,mat='leather',rise=.004,W=s.flapw(1.22,.16))
    q=s.rim(.52,1.215,.075);s.place['cordA']=('hips',q);WC=s.w1(cordA=1);s.beads([q,q+V(.010,-.10,-.006),q+V(-.004,-.20,-.006),q+V(.006,-.27,-.004)],.0125,[0xc85a3c,0xa84430,0xe2b88a],WC,n=11,skin=False);[s.beads([q+V(.006,-.27,-.004),q+V(.006+dx,-.315,-.004)],.0120,[0xc85a3c,0xe2b88a],WC,n=2,skin=False) for dx in (-.022,.0,.022)]
    return s
def darius():
    """DARIUS, hammer of the hills: grey iron over a black tunic, a green cloak edged in gold, a yellow cord"""
    SK=0x934b2d;G=0x33683a;Y=0xe2ac3c;ST=0x625d68;BK=0x332b30;PO=0x6e5046
    s=man(SK,beard=(trimmed(1.15),),sw=.240,bulk=1.08,arm=1.20)
    KN=s.hd(0,.150,.030);s.hairset(KN+V(0,-.02,.06),KN+V(0,-.2,.2));s.crown((0,.142,.030),14,s.hairp(0x211a1e,rows=14,hi=1.4),.012,.010);lp=s.locp(0x241c21)
    s.tail(KN+V(0,.012,0),(0,1,.10),40,.235,.0225,lp,1.7,(0,.16,.06),.34,.0,.05,5,seg=9,flat=.95,vary=.30,pts=7,W=s.w1(head=.55,hair0=.45),prof=([0,.1,.85,1],[.85,1.05,1.,.62]),key='tl',m=6);hairring(s,KN+V(0,.012,0),(0,1,.06),.052,.0130,fab(Y,folds=.8,fs=.4),n=2,l=.022);hoops(s,.022,.0052)
    s.throat(1.70);s.arms(t0=.06);s.mitts(fab(0x2c262c,folds=.4,mat=2,trim=0x4a444c,tw=.003))
    IR=lambda sd=1,bw=.009:steel(ST,0x8a8490,bw,mat=2,wear=0,streak=0,seed=sd,dark=.50,art=lambda q,o:mix(o,mul(ST,1.18),(np.abs(q['x']/q['Lu']+.18)<.14)*.8));s.ring(fab(0x3a343c,folds=.3,mat=2),.430,.715,.0085,.006,n=5,name='armguard')
    for a,b,o in ((.440,.545,.020),(.535,.640,.017),(.630,.715,.015)): s.ring(steel(ST,0x8a8490,.009,mat=2,wear=0,streak=0,dark=.50),a,b,o,.011,mat='leather',n=3,nu=14,name='vambrace')
    legs(s,jag(BK,Y,[(1.15,.42,.014),(.98,.22,.026),(.80,.40,.030),(.70,.05,.032),(.60,.12,.036),(.44,.02,.028)],dark=0x1c171b),loose=1.44,strap=0x3e363e,sole=0x201b20,cuff=0x2a2328,band=0x2c262c,seed=2)
    s.top(fab(BK,folds=.9,trim=mul(BK,1.5),tw=.006,seed=2),1.21,1.755,None,.0100,nu=36,nv=12,inner=False,name='tunic',sdf=s.Us);s.sleeve(fab(BK,folds=.7,trim=mul(BK,1.4),tw=.005,ends=True),-.03,.110,.012,fold=.4,nu=18)
    for i,(c,w,y1,y0) in enumerate(((.34,.345,1.700,1.556),(-.34,.345,1.700,1.556),(.32,.325,1.558,1.456),(-.32,.325,1.558,1.456),(.31,.315,1.458,1.370),(-.31,.315,1.458,1.370),(.30,.305,1.372,1.296),(-.30,.305,1.372,1.296),(.96,.32,1.62,1.44),(-.96,.32,1.62,1.44),(.94,.32,1.445,1.30),(-.94,.32,1.445,1.30),(2.7,.42,1.68,1.34),(-2.7,.42,1.68,1.34))): s.tplate(c,w,y1,y0,.026+.004*(i<2),5,3,.013,IR(i+1),bw=.008,rise=.004)
    # ---- waist
    s.obi(fab(0x2a2428,folds=.9,fs=.5),1.262,.034,.014,thick=.010);s.belt(wound_y(Y),1.290,.022,.034,mat='cloth');s.belt(wound_y(Y),1.252,.022,.038,mat='cloth');tied(s,Y,-.02,1.270,((-.020,.32,.026),(.030,.27,.024)),1.,.064,paint=wound_y(Y,.03),point=0,flare=.07)
    for i in range(3): s.tasset(.40,.40-.006*i,1.236-.098*i,.112,.052+.006*i,.05,IR(20+i,.012),nu=6,nv=3,thick=.013,mat='leather',W=s.hangw(.3,1.2))
    s.skirt(fab(BK,folds=1.,trim=mul(BK,1.5),tw=.006,seed=6),1.238,lambda a:.930,.75,2*np.pi-.35,.36,.016,.016,9,nu=30,nv=7,lining=fab(0x1c171b));s.pouch(-.62,1.150,.072,.066,.038,PO,out=.060,W=s.w1(hips=.6,legB=.4))
    # ---- the cloak, open on the right, a golden spiral at the throat
    lin=fab(mul(G,.66),folds=.8);ck=fab(G,trim=Y,tw=.030,folds=1.3,seed=8);CW=s.capew(lift=.40,t1=.14,r0=.27,r1=.10)
    s.cape(ck,lambda t:.520+.05*np.cos(t*4),lambda y:2.50-.46*ss(1.60,1.25,y),1.768,.95,.040,7,off=.050,lining=lin,seed=3,nu=48,nv=13,mid=1.55,c=np.pi+.46,W=CW);s.scarf(fab(G,folds=1.4,fs=.6,seed=9),.150,.066,1.775,2,.060);s.scarf(fab(G,folds=1.4,fs=.6,seed=10),.128,.050,1.828,1,.034);s.hood(fab(G,folds=1.1,trim=mul(G,1.2),tw=.004,seed=12),lin,open_=.8)
    p,D=s.at(.10,1.690,.105);s.dome(p,norm(D+V(0,.05,0)),.040,.012,lambda q:(lambda x:dict(rgb=mix(mix(fill(len(q['v']),0xe0a43c),0x9a6420,aaw(np.abs(((np.hypot(*x)/.0145-np.arctan2(x[1],x[0])/(2*np.pi))%1)-.5)*.0145-.0026,q)*(np.hypot(*x)<.030)),0xf4cc78,(np.hypot(*x)>.034)*1.),mat=np.full(len(q['v']),3),spec=.4))((q['P'][:,0]-p[0],q['P'][:,1]-p[1])),s.w1(chest=1),nu=16,nv=3)
    # ---- a shoulder of iron over the cloak on the left
    s.pauldron(IR(31,.012),2,'B',1.26,1.05,grow=.030,thick=.014,nu=9,mat='leather')
    return s
def wound_y(col,step=.050): # a flat twist of cloth
    def f(q): b=q['Lu']>.3;x=(q['s'] if b else q['t']);y=(q['t'] if b else q['x']);d=np.abs(((x+y*.8)/step)%1-.5)*step;o=mix(fill(len(x),col),mul(col,1.12),((x/step*.5+.2)%1<.25)*.7);return dict(rgb=mix(o,mul(col,.62),aaw(d-.0016,q)))
    return f
def lac(G,Y=0xe2c288,bw=.0105,seed=1,n=4,m=1): # lacquered scales tied in a grid
    def art(q,o):
        x=(q['s']/q['Lu']*n)%1;y=(q['t']/q['Lv']*m)%1;d=np.minimum(np.abs(x-.5)*0+np.minimum(x,1-x)*q['Lu']/n,np.minimum(y,1-y)*q['Lv']/m if m>1 else 9.);o=mix(o,mul(G,1.28),((y<.45)*(np.abs(x-.5)<.34))*.7);o=mix(o,mul(Y,.80),aaw(d-.0022,q)*(q['e']>.008));return o
    return steel(G,Y,bw,mat=2,wear=0,dark=.6,streak=0,seed=seed,art=art)
def kalina():
    """KALINA, emerald of the river: green lacquer rimmed in cream, blades of crystal on the forearms, a curtain of black hair"""
    SK=0x9c5230;TU=0x33533e;PL=0x4e8a50;Y=0xe2c288;TR=0x66683a;BR=0x63483c;GO=0xdca548
    s=lady(SK);c=s.hc;J=s.J;hp_=s.hairp(0x1e171d,hi=1.9,spec=.35);s.hairset(s.hd(0,-.02,.085),s.hd(0,-.45,.14));s.scalp(rows=16,off=.010,paint=s.hairp(0x1b151b,rows=16,hi=1.7))
    s.fall(13,1.15,.55,1.10,.0450,hp_,.18,.040,.028,.010,1,flat=.34,vary=.08,seg=10);s.fall(13,1.40,.90,1.02,.0440,hp_,.22,.045,.030,.010,2,out=1.06,flat=.34,vary=.12,seg=10);s.fall(13,1.62,1.20,.72,.0430,hp_,.24,.040,.010,.006,3,out=1.12,flat=.36,seg=8);s.fall(12,1.85,1.36,.235,.0400,hp_,.10,.006,.0,.003,4,out=1.13,flat=.45,seg=7)
    fw=s.frontw()
    for i,(x,x1,y1,z1,r) in enumerate(((.010,.086,-.030,-.070,.0210),(.020,.104,-.120,-.030,.0210),(.034,.112,-.240,-.012,.0200),(-.010,-.086,-.030,-.070,.0210),(-.020,-.104,-.120,-.030,.0210),(-.034,-.112,-.240,-.012,.0200))): s.clump([s.hd(x*.4,.124,-.020),s.hd(x,.116,-.066),s.hd((x+x1)/2+.018*np.sign(x),(.100+y1)/2+.040,z1-.014),s.hd(x1,y1+.030,z1),s.hd(x1*1.02,y1-.02,z1+.010)],r,hp_,fw,9,6,.36,up=(1,0,-.1*np.sign(x)),key='bang',i=i,m=3)
    for sg in (1,-1): # the curtain spreads behind both shoulders
        for j,(x0,x1,l) in enumerate(((.108,.215,.86),(.104,.262,.92),(.090,.300,.84),(.112,.170,.78))): s.clump([s.hd(sg*x0*.9,.060,.050+.010*j)]+[s.free(v) for v in (s.hd(sg*x0,-.06,.075)+V(sg*.010,0,.02),s.hc+V(sg*lerp(x0,x1,.60),-.24,.125),s.hc+V(sg*lerp(x0,x1,.80),-.44,.170),s.hc+V(sg*x1,-.44-(l-.44)*.55,.165),s.hc+V(sg*(x1+.012),-l,.150))],.0600,hp_,s.hairw(),12,6,.34,up=(0,0,1),key='side',i=j+(sg>0)*4,m=4,prof=([0,.08,.35,.75,.9,1],[.65,1.,1.12,1.,.6,.05]))
    hoops(s,.026,.0050);s.bust();s.arms();s.mitts();bracer(s,TU,.420,.700,trim=Y,tw=.009,off=.011);s.ring(fab(PL,folds=.3,trim=Y,tw=.006),.690,.735,.0100,.007,name='wrist')
    def cry(q): v=q['v'];k=(q['u']*4)%1;o=lerpc(q,0x2c8a56,0x78d69c,ss(.0,.9,hsh(np.floor(q['u']*4),4)*.7+.3*v));o=mix(o,0xb8f4cc,aaw(np.abs(k-.5)*-.02+.0085,q)*.9);o=mix(o,0xd8fce2,aaw(np.abs(v*3-k-.6)*.02-.0012,q)*.8);return dict(rgb=o,mat=np.full(len(v),2),spec=.6)
    def blade():
        S,u=J['shoulderA'],s.hu;W=s.w1(elbowA=.75,twA=.25);out=s.hb;fl=s.hb
        for (t0,l,w,o,sk,i) in ((.690,.440,.070,.050,.10,0),(.650,.330,.052,.040,-.10,1),(.700,.250,.040,.064,.24,2)): b=S+u*t0-s.hf*o+s.hb*(.012*i-.006);d=norm(-u*.97+fl*(sk-.10)-s.hf*.10);s.tube([b,b+d*l*.16,b+d*l*.40,b+d*l*.72,b+d*l],[.014,w*.80,w*1.15,w*.66,.001],cry,W,4,'leather',flat=.30,up=out,name='blade',dens=1.0,low=3,cid=None)
    s.on('AB',blade)
    legs(s,TR,loose=1.52,strap=0x5a443c,sole=0x2c211f,cuff=mul(TR,.72),band=BR,seed=3)
    # ---- tunic, neck band, edges
    def tu(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;d=np.abs((x+.006)-(y-1.44)*.40)-.0050;o=mix(o,Y,aaw(np.where(y<1.60,d,9.),q)*f);b=np.abs(y-1.628+.34*np.abs(np.abs(x)-.052))-.0060;return mix(o,Y,aaw(np.where(np.abs(x)<.125,b,9.),q)*f)
    s.top(fab(TU,folds=1.,seed=3,over=tu),1.23,lambda a:1.770-.030*np.exp(-(a/.3)**2),None,.0130,nu=42,nv=13,inner=False,name='tunic',sdf=s.Us);s.collar(fab(TU,trim=Y,tw=.008,folds=.4),fab(mul(TU,.7)),h=.040,r=.080,open_=.16,flare=.008,y=1.772);s.sleeve(fab(TU,folds=.6,trim=Y,tw=.006,ends=True),-.03,.100,.010,fold=.3,nu=18)
    s.pauldron(lac(PL,Y,.0125,11,4,2),3,'AB',.98,1.30,grow=.016,thick=.012,mat='leather')
    # ---- waist: cream and green bands, tassets, sash
    s.obi(fab(Y,folds=.6,fs=.5,dirs=(1.,.1)),1.352,.016,.018,thick=.010);s.obi(fab(mul(TU,.82),folds=1.1,fs=.5,dirs=(1.,.1)),1.308,.030,.022,thick=.011);s.obi(fab(Y,folds=.6,fs=.5,dirs=(1.,.1)),1.262,.016,.028,thick=.010)
    for i in range(3): s.tasset(1.05,.66+.03*i,1.250-.098*i,.112,.040+.040*i,.40,lac(PL,Y,.0125,20+i,5),nu=8,nv=3,mirror=True,mat='leather',cut=.06);s.tasset(2.25,.50+.03*i,1.250-.098*i,.112,.040+.040*i,.40,lac(PL,Y,.0125,24+i,5),nu=6,nv=3,mirror=True,mat='leather',cut=.06)
    s.skirt(fab(TU,trim=mul(TU,1.3),tw=.006,folds=1.1,seed=6),1.246,lambda a:.880-.02*np.cos(a*2),.18,2*np.pi-.18,.20,.004,.014,9,nu=34,nv=8,lining=fab(mul(TU,.6)))
    gemf=lambda x,y,r:np.maximum(np.abs(x)/.42+np.abs(y)-r,-9)*.55
    def em(q,o): x,y=q['x'],q['Lv']-q['t']-.165;r=.072;d=gemf(x,y,r);w=np.maximum(np.abs(np.abs(x)-.036-.012*np.sin(y*40+1))-.0060,np.abs(y+.012)-.030);o=mix(o,GO,aaw(w,q));o=mix(o,Y,aaw(d-.0050,q));o=mix(o,0x4faa74,aaw(d,q));o=mix(o,0x8fe0ae,aaw(np.maximum(d,x),q));o=mix(o,0xc8f4d4,aaw(np.maximum(d,np.abs(x*.6+y-.022)-.006),q));yy=q['Lv']-q['t']-.345;c2=np.abs(yy+np.abs(x)*-.55)-.0060;return mix(o,GO,aaw(np.maximum(c2,np.abs(x)-.060),q))
    s.panel(fab(mul(TU,.95),trim=GO,tw=.011,folds=.6,seed=4,over=em),0.,.078,1.250,.660,.050,.10,.050,lining=fab(mul(TU,.6)),taper=.14)
    s.belt(BR,1.085,.026,.074,sdf=None,W=s.flapw(1.22,.16)) if 0 else None;thighbag(s,1,.965,BR,w=.058,h=.076,d=.034,a=1.45);thighbag(s,-1,.965,BR,w=.062,h=.080,d=.036,a=1.05)
    return s
def torn(col=0xe0bb9c,h=.050,seed=0): # pale threadbare edge that eats its way up the cloth
    def f(q,o): d=q['Lv']-q['t'];s_=q['s'];k=h*(.30+1.1*tri(s_*3.7+seed+.35*np.sin(s_*9))+.8*tri(s_*11.3+seed*2)*tri(s_*2.3+.3)+.45*(tri(s_*29+seed+.4*np.sin(s_*21))>.62));return mix(mix(o,mul(col,.62),aaw((d-k)*.7-.0030,q)),col,aaw((d-k)*.7,q))
    return f
def baptiste():
    """BAPTISTE, the mask that watches: a face of carved wood, a torn indigo cloak, three cold flames"""
    SK=0x8a4a2c;N=0x3b3a5a;N2=0x2b2943;CR_=0xe0c0a4;BL=0x43509a;WD=0xa0623a;PO=0x68473b;TN=0x393450
    s=man(SK,hair=0x1b161a,iris=0xf4ece4,sw=.244,bulk=1.10,arm=1.18,head=1.10);J=s.J;c=s.hc;h=s.hh
    s.hairset(s.hd(0,.02,.08),s.hd(0,-.14,.18));s.scalp(rows=10,off=.008);lp=s.locp(0x221b1f);s.locs(56,.270,.0220,lp,(0,-.10,.05),.95,.16,.0,.52,6,.28,.05,None,True,.42,0xe0a43c,8,8,m=6,tip=.85,keep=lambda n:n[2]>-.62)
    for i,(x,y,z) in enumerate(((-.050,.132,-.074),(-.020,.142,-.070),(.014,.142,-.070),(.046,.132,-.074),(.078,.106,-.066),(-.080,.106,-.066))): s.clump([s.hd(x*.7,.140,-.030),s.hd(x,y+.020,z+.020),s.hd(x*1.12,y+.014,z-.006),s.hd(x*1.42,y+.004,z-.012)],.0215,lp,s.w1(head=1),7,6,.9,key='fr',i=i,m=3,prof=([0,.2,.8,1],[.8,1.05,1.05,.6]));s.dome(s.hd(x*1.12,y+.014,z-.024),(0,.2,-1),.0130,.008,gold(.001),s.w1(head=1),nu=7,low=1)
    # ---- mask: one plank, a ridge for the nose, two slanted cuts
    nu,nv=24,20;U=np.linspace(-1,1,nu+1);Vv=np.linspace(0,1,nv+1);X=[]
    for v in Vv:
        y=lerp(.092,-.140,v);w=np.interp(v,[0,.06,.30,.62,.84,1],[.062,.074,.079,.074,.060,.046]);x=U*w;b=np.abs(x);z=-.126+np.interp(v,[0,.5,.8,1],[.010,-.002,.0,.006])+(b/.092)**2*.034+(b/.092)**6*.020-.022*np.exp(-(b/.011)**2)*np.interp(y,[-.062,-.050,-.042,.020,.050],[0,.5,1.1,.55,0.])-.007*np.exp(-((y-.022-.30*np.clip(b-.012,0,.1))/.010)**2)*ss(.004,.016,b);z=z+.010*np.exp(-(((b-.040)/.026)**4+((y-.002-.26*(b-.030))/.012)**2));X.append(np.stack([x,0*x+y,z],1))
    X=np.array(X);ins=np.abs(X[...,0])<.080;O=X*[1,1,0]+V(0,0,-.02);zf=cast(s.vis.H,O.reshape(-1,3),np.repeat(V(0,0,-1)[None],X[...,0].size,0),.2,.0,.002)[:,2].reshape(X.shape[:2]);X[...,2]=np.where(ins&(zf<-.021),np.minimum(X[...,2],zf-.0065),X[...,2]);M=c+X*h
    def mk(q):
        L=(q['P']-c)/h;x,y=L[:,0],L[:,1];b=np.abs(x);n=len(x);px=dict(px=q['px']/float(np.mean(h)));o=fill(n,WD);g_=tri(x*26+.55*np.sin(y*24+x*30)+.2);o=mix(o,mul(WD,.76),(g_<.16)*.9);o=mix(o,mul(WD,1.16),(g_>.84)*.7);o=mix(o,mul(WD,.80),(x<-.040)*.55);D=0x3a2016
        for p,w in (([(-.036,.092),(-.030,.066),(-.040,.044)],.0022),([(.020,.092),(.026,.060),(.016,.036)],.0020),([(.052,.080),(.046,.052)],.0016),([(-.060,-.020),(-.052,-.056),(-.060,-.092)],.0020),([(.058,-.030),(.064,-.070),(.050,-.112)],.0018),([(-.022,-.112),(-.018,-.140)],.0018),([(.030,-.110),(.026,-.138)],.0016),([(.0,.052),(.004,.030)],.0016)): o=mix(o,D,aaw(stroke(x,y,p,w,w*.3),px))
        ey=.000+.36*(b-.040);e=np.maximum(np.maximum(y-ey-.0155*np.interp(b,[.014,.024,.050,.070],[.2,.75,1.,.35]),ey-.0120*np.interp(b,[.014,.034,.058,.072],[.2,1.,.8,.2])-y),np.abs(b-.043)-.030);o=mix(o,0x15101a,aaw(e,px));w_=np.maximum(np.abs(y-ey+.001)-.0046*np.interp(b,[.024,.036,.056,.066],[.1,1.,1.,.1]),np.abs(b-.045)-.021);wh=aaw(w_,px);o=mix(o,0xf4eef0,wh);mo=np.abs(y+.092+.32*np.maximum(b-.006,0)**1.0*1.)-.0024;o=mix(o,D,aaw(np.maximum(mo,b-.027),px));o=mix(o,D,aaw(np.maximum(np.abs(y+.104)-.0014,b-.010),px));nz=np.maximum(np.abs(b-.0135)-.0012,np.abs(y+.020)-.030);o=mix(o,mul(WD,.55),aaw(nz,px)*.9);return dict(rgb=o,mat=np.where(wh>.5,5,2),spec=.12)
    s.sheet(M,.010,mk,s.w1(head=1),np.zeros_like(M)+V(0,0,-1),'leather',name='mask',inner=True,dens=2.6,low=3)
    # ---- body
    s.throat(1.70);s.arms(t1=.64);s.mitts(fab(0x2a2432,folds=.4,mat=2,trim=0x4a4456,tw=.003));s.handwrap(0xf0dcc8,.430,.660,.62,off=.012);s.sleeve(fab(0x2e2838,folds=1.,seed=4),-.03,.440,.016,nu=20,name='undersleeve')
    def tr(q): P=q['P'];a=legang(P);y=P[:,1];x=a*.150;o=fill(len(y),TN);cu=lambda X,Y,R:np.minimum(np.where(np.hypot(X,Y)<R,np.abs(((np.hypot(X,Y)/R*1.45-np.arctan2(Y,X)/(2*np.pi))%1)-.5)/1.45*R-R*.105,9.),stroke(X/R,Y/R,[(.30,.92),(1.0,.75),(1.55,.15),(2.1,-.35)],.13,.03,16)*R);d=np.minimum.reduce([cu(x-.020,y-.600,.072),cu(-(x+.150),y-.585,.060),cu(x-.200,y-.610,.058),cu(x+.33,y-.60,.06),np.abs(y-.500-.014*np.sin(x*24))-.0115]);return mix(o,0xa29aa8,aaw(d,q))
    legs(s,tr,loose=1.62,strap=0x3e3f6c,sole=0x26233a,cuff=N2,band=0x2f2d4a,seed=5)
    def tn(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;d=np.abs(x*.80-(y-1.520)*1.0+.010)*.78-.0115;e=np.abs(y-1.425-.10*x-.03*np.cos(x*14))-.0085;o=mix(o,CR_,aaw(np.maximum(d,1.44-y),q)*f);return mix(o,CR_,aaw(e,q)*f)
    s.top(fab(TN,folds=1.,seed=3,trim=mul(TN,1.4),tw=.006,over=tn),1.22,1.760,None,.013,nu=38,nv=12,inner=False,name='tunic',sdf=s.Us)
    # ---- sash with a knot of pale cloth, torn skirts
    lin=fab(N2,folds=.8);s.tailbone(1.235);rg=lambda sd,k=.05:fab(N,folds=1.2,seed=sd,over=torn(CR_,k,sd*.37))
    s.skirt(rg(3,.060),1.250,lambda a:.560+.05*np.cos(a*2)+.03*np.sin(a*3),.24,2*np.pi-.24,.44,.016,.026,8,nu=52,nv=13,ragged=.050,lining=lin,seed=2,name='rag1');s.skirt(fab(N,trim=CR_,tw=.011,folds=1.,seed=5),1.256,lambda a:.960+.05*np.sin(a*2+1),-1.7,-.42,.46,.040,.014,7,nu=18,nv=7,lining=lin,name='rag2')
    s.obi(fab(BL,folds=1.1,fs=.5,dirs=(1.,.1),trim=mul(BL,1.2),tw=.004),1.306,.024,.026,thick=.011);s.obi(fab(BL,folds=1.1,fs=.5,dirs=(1.,.1),trim=mul(BL,1.2),tw=.004),1.260,.024,.030,thick=.011);p=s.rim(.55,1.284,.050);s.panel(fab(CR_,folds=.6,fs=.4),.40,.080,1.316,1.250,.052,.0,.0,W=s.hipw(1.28),nu=6,nv=3);tied(s,CR_,.0,1.284,((-.030,.27,.024),(.024,.34,.030)),1.35,.062,paint=fab(CR_,folds=.9,fs=.4),point=.0,flare=.06)
    s.pouch(.86,1.120,.078,.076,.038,PO,out=.078,W=s.w1(hips=.5,legA=.5));s.pouch(-1.25,1.140,.034,.066,.028,0x4a3a3c,out=.070,W=s.w1(hips=.6,legB=.4))
    # ---- the cloak and its thrown-back hood
    ck=lambda sd,k:fab(N,folds=1.25,seed=sd,over=torn(CR_,k*1.35,sd*.21));CW=s.capew(lift=.62,t1=.12,r0=.30,r1=.12)
    s.cape(ck(11,.070),lambda t:.540+.10*np.cos(t*4+.7),lambda y:2.62-.50*ss(1.62,1.20,y),1.752,1.05,.040,8,ragged=.080,off=.044,lining=lin,seed=6,nu=56,nv=13,mid=1.55,W=CW);s.cape(ck(13,.045),lambda t:1.300-.07*np.cos(t*3),lambda y:3.02-.40*ss(1.62,1.34,y),1.760,.80,.020,9,ragged=.060,off=.062,lining=lin,seed=9,nu=56,nv=9,mid=1.58,name='mantle',W=CW)
    s.scarf(fab(N,folds=1.4,fs=.6,seed=12),.158,.070,1.790,2,.056);s.scarf(fab(N,folds=1.4,fs=.6,seed=14),.138,.052,1.842,1,.030);s.hood(fab(N,folds=1.1,seed=15),lin,open_=.7)
    p,D=s.at(-.03,1.650,.128);s.dome(p,norm(D),.040,.012,lambda q:(lambda x:dict(rgb=mix(mix(fill(len(q['v']),0xd89a34),0x8a5418,aaw(np.abs(((np.hypot(*x)/.0145-np.arctan2(x[1],x[0])/(2*np.pi))%1)-.5)*.0145-.0026,q)*(np.hypot(*x)<.030)),0xf4cc78,(np.hypot(*x)>.034)*1.),mat=np.full(len(q['v']),3),spec=.4))((q['P'][:,0]-p[0],q['P'][:,1]-p[1])),s.w1(chest=1),nu=16,nv=3);s.tube([p+V(.050,.002,.004),p+V(-.050,.002,.004)],[.0065,.0065],gold(.001),s.w1(chest=1),6,'metal',name='pin',low=2)
    s.place['cordA']=('chest',p+V(-.01,-.03,0));[s.panel(fab(CR_,folds=.8,fs=.5),-.10+.10*i,.020,p[1]-.030,p[1]-.155-.03*i,.0,.0,.0,W=s.w1(cordA=1),nu=4,nv=5) for i in ()];b=p+V(-.010,-.034,-.004);s.tassel(b,CR_,s.w1(cordA=1),.120,.017,cap=mul(CR_,.8))
    return s
def shellp(G=0x5c8a4a,Y=0xe6cc98,bw=.012,sz=.090,seed=1,lw=.0052): # turtle shell: big six-sided scales with pale seams
    cm=cellmap(sz,seed)
    def art(q,o): e,i,_=cm(dict(q,x=q['s']));o=o*(1+(hsh(i,3)-.5)*.24)[:,None];o=mix(o,mul(G,1.22),aaw(.0165-e,q)*.55*(e<.03));return mix(o,Y,aaw(e-lw,q)*(q['e']>bw*.8))
    return steel(G,Y,bw,mat=2,wear=0,dark=.6,streak=0,seed=seed,art=art)
def hexart(G,Y,c=(0,1.545),sz=.066,lw=.0056): # a regular comb laid over the chest
    def art(q,o):
        P=q['P'];x=(P[:,0]-c[0])/sz;y=(P[:,1]-c[1])/sz;f=1-.10*np.abs(x);y=y/f;r=math.sqrt(3);d=np.full(len(x),9.);S=np.full(len(x),9.);I_=np.zeros(len(x))
        for ox,oy in ((0,0),(r/2,1.5)): gx=np.round((x-ox)/r);gy=np.round((y-oy)/3);ax=np.abs(x-ox-gx*r);ay=np.abs(y-oy-gy*3);h=np.maximum(ax,ax*.5+ay*r/2);m=h<S;I_=np.where(m,gx*7+gy*13+ox*5,I_);S=np.minimum(S,h)
        e=(r/2-S)*sz;o=o*(1+(hsh(I_,3)-.5)*.20)[:,None];o=mix(o,mul(G,1.20),(e<.017)*(y>0)*.4);return mix(o,Y,aaw(e-lw*.55,q)*(q['e']>.008))
    return art
def taneisha():
    """TANEISHA, sentinel of the shore: turtle shell rimmed in cream, a blue sash with a turtle, a spear in each hand"""
    SK=0x85452a;G=0x5b8648;Y=0xe6cc9a;RB=0x34449e;TR=0x51603e;PO=0x5f473a;BG=0x4a5a3c;BK=0x3a3032
    s=lady(SK,arm=1.08);J=s.J
    KN=s.hd(0,.170,.026);s.hairset(KN+V(0,-.02,.06),KN+V(0,-.2,.2));s.crown((0,.150,.030),14,s.hairp(0x231b1f,rows=14,hi=1.5),.012,.010);lp=s.locp(0x251d22);s.tube([s.hd(0,.120,.026),s.hd(0,.150,.026),KN],[.070,.054,.050],s.hairp(0x231b1f,rows=10),s.w1(head=1),12,name='hairstem',caps=(0,0))
    rs=np.random.RandomState(3);T0=KN+V(0,.055,.012);WH=s.w1(head=.75,hair0=.25)
    for j in range(46): k=(j+.5)/46;y=1-1.55*k;r=math.sqrt(max(0,1-y*y));a=j*2.39996;d=V(math.sin(a)*r*1.12,y*.92,math.cos(a)*r);b=T0+d*.052;e=norm(np.cross(d,V(.2,1,.1))+d*.4);p=[b,b+d*.030+e*.010,b+d*.044+e*.034,b+d*.030+e*.058,b+d*.004+e*.062];s.shared('bun',j,6,lambda **c:s.lock([v+d*.004 for v in p],.0205,lp,WH,8,7,tip=.75,dens=.8,**c))
    s.on('A',lambda:s.band) if 0 else None;hairring(s,KN+V(0,.004,0),(0,1,.06),.058,.0125,gold(.002),n=2,l=.034);hairring(s,KN+V(0,.004,0),(0,1,.06),.060,.0110,fab(0x5f8a48,folds=.3),n=1);hoops(s,.026,.0052)
    s.bust();s.arms();s.mitts(fab(0x3a3236,folds=.4,mat=2,trim=0x5a5054,tw=.003));bracer(s,BG,.510,.690,trim=mul(BG,1.35),tw=.006,off=.013,cuff=Y,cw=.040);s.ring(fab(mul(BG,.72),folds=.3),.580,.605,.0230,.005,name='strap')
    legs(s,TR,loose=1.50,strap=0x44403a,sole=0x26211f,cuff=Y,band=0x3e4030,seed=2)
    s.lplate(.80,lambda d:.742-.018*np.abs(d),lambda d:.565+.055*np.abs(d)**1.6,.088,8,5,.016,shellp(G,Y,.0165,.085,33),ridge=.0,name='kneeplate',bw=.0135,rise=.005,c=.10,W=s.w1(kneeA=.5,legA=.5),mat='leather')
    # ---- cuirass
    s.top(fab(BK,folds=.7,trim=mul(BK,1.4),tw=.006),1.22,1.690,None,.0095,nu=34,nv=11,inner=False,name='under',sdf=s.Us);cu=steel(G,Y,.0165,mat=2,wear=0,dark=.6,streak=0,seed=2,art=hexart(G,Y))
    s.tplate(0.,1.16,lambda d:1.700+.046*np.exp(-((np.abs(d)-.66)/.20)**2)-.62*np.clip(np.abs(d)-.80,0,1)**1.35,lambda d:1.380+.014*np.abs(d)**2,.016,18,9,.018,cu,sdf=s.Us,bw=.0165,rise=.005,mat='leather');s.tplate(np.pi,1.25,lambda d:1.700-.040*np.abs(d)**2,1.355,.034,12,7,.020,shellp(G,Y,.0125,.095,9),bw=.0125,rise=.005,mat='leather');s.tplate(1.52,.42,1.560,1.360,.024,4,4,.012,shellp(G,Y,.010,.08,12),mirror=True,bw=.010,rise=.004,mat='leather')
    for sg in (1,-1): s.strip([(sg*.78,1.690),(sg*1.0,1.728),(sg*1.35,1.748),(sg*1.9,1.736),(sg*2.4,1.66)],.0190,fab(0x55423c,folds=0,mat=2,trim=Y,tw=.004),.022,.010,n=12)
    s.pauldron(shellp(G,Y,.0185,.095,17),3,'AB',1.15,1.42,grow=.026,thick=.015,nu=9,mat='leather',ln=.132)
    # ---- waist
    s.obi(fab(Y,folds=.5,fs=.5,dirs=(1.,.1)),1.338,.018,.026,thick=.011);s.obi(fab(RB,folds=1.1,fs=.5,dirs=(1.,.1)),1.285,.032,.030,thick=.012)
    s.skirt(fab(BK,trim=Y,tw=.010,folds=1.1,seed=6),1.246,lambda a:.965-.03*np.cos(a*2),.20,2*np.pi-.20,.20,.004,.012,9,nu=34,nv=7,lining=fab(mul(BK,.7)))
    for i in range(2): s.tasset(.98,.58+.03*i,1.252-.108*i,.135,.044+.046*i,.34,shellp(G,Y,.0170,.095,20+i),nu=8,nv=3,mirror=True,mat='leather',thick=.014,cut=.04);s.tasset(2.12,.52+.03*i,1.252-.108*i,.135,.044+.046*i,.42,shellp(G,Y,.0170,.095,24+i),nu=6,nv=3,mirror=True,mat='leather',thick=.014,cut=.04)
    s.panel(fab(RB,trim=Y,tw=.009,folds=.7,seed=3,over=on_(turtle_,0xf0dcc4,0,.150,.066)),-.06,.074,1.262,.625,.056,.10,.040,lining=fab(mul(RB,.6)),taper=.22);tied(s,RB,-.06,1.286,(),1.45,.070)
    s.pouch(1.08,1.045,.074,.076,.040,PO,out=.118,W=s.w1(hips=.35,legA=.65));s.pouch(-1.45,1.060,.036,.072,.030,PO,out=.110,W=s.w1(hips=.4,legB=.6))
    return s
CAST=dict(jabari=jabari,darius=darius,kalina=kalina,baptiste=baptiste,taneisha=taneisha)
