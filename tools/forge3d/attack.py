"""The attack team: Kairo, Zaria, Makoa, Amara, Diego."""
from suit import *
GOLD=0xe0a83c
gold=lambda bw=.004,c=GOLD:steel(c,0xffe9a8,bw,wear=0)
legang=lambda P:np.arctan2(P[:,0]-I2(P[:,1],[.12,.6,1.12],[.15,.128,.092]),-P[:,2])       # angle around the A leg, 0 in front, 1.57 outside
wrapglove=lambda col:(lambda q:dict(rgb=mix(fill(len(q['v']),col),mul(col,.60),tri(q['t']*30+.3*np.sin(q['u']*6.28))<.17)))
def kairo():
    """KAIRO, gale runner: a green hooded vest open on the chest, yellow fist wraps, long locs blown sideways"""
    SK=0x7c4728;GR=0x2c6e3e;Y=0xf0bc2a;CH=0x302c35
    s=Suit(SK,hair=0x3a271f,iris=0x5a3a20,browc=0x1c1412,vis=dict(eh=(.0084,.0062),ew=.0212,tilt=.0060,inner=-.0042,brow=(.0115,.0095,.0420,.0300,.0690,.0255),browh=.0100,jaw=.0765,chin=.0215,frown=.0010),face=dict(beard=(goatee(),),wrinkle=.6),sw=.226,bulk=1.0,arm=1.0,head=1.13)
    J=s.J;s.hairset(s.hd(0,.02,.10),s.hd(.04,-.20,.22));s.scalp(rows=16,off=.008,paint=s.hairp(0x241814,rows=16,hi=1.6))
    s.locs(58,.66,.0185,s.locp(0x46301f,tip=0x5c3f26),(.55,-.05,.95),.62,.05,.02,.55,5,.32,.05,.44,False,.34,0xe8ac2c,6,9,m=6);s.kerchief(madras3(0x1f5c34,0x18171b,0xf2c21a,0xeae2ca),.072,.021,tails=(.24,.18));s.earrings('ring',GOLD)
    s.bust();s.arms(t1=.60);s.handwrap(Y,.44,.80,.62,off=.0085);s.mitts(wrapglove(Y))
    # ---- trousers, wraps, sandals
    def trs(q): P=q['P'];a=(legang(P)-1.45)*.11;d=np.minimum(np.abs(a+.013),np.abs(a-.013))-.0065;o=fill(len(a),CH);o=mix(o,mul(CH,.5),aaw(d-.002,q));return mix(o,Y,aaw(d,q))
    s.pants(trs,.415,1.15,seed=2);s.legring(fab(mul(CH,.85),folds=.6),.398,.434,.0190,.009);s.legties(.415,Y,.050);s.legwrap(None,.13,.42);s.sandal()
    s.legring(fab(0x4a3a30,trim=0x6e5844,tw=.004,folds=0),.800,.826,.0070,q='A',sdf=s.Pn,nu=20);s.legring(fab(0x4a3a30,trim=0x6e5844,tw=.004,folds=0),.735,.761,.0070,q='A',sdf=s.Pn,nu=20)
    # ---- strap, teeth on a cord
    s.strip([(1.30,1.40),(.80,1.50),(.25,1.565),(-.25,1.600),(-.72,1.690),(-1.0,1.760)],.0165,fab(0x2b2429,trim=0x4a4048,tw=.004,folds=0),.0075,.007);p,D=s.at(.02,1.580,.018);s.plaque(p,D,.030,.022,CARVED('butterfly'),s.w1(chest=1),up=(.12,1,0),thick=.007,bw=.005)
    N_=[s.at(a,h_,.010)[0] for a,h_ in ((.85,1.765),(.55,1.720),(.20,1.680),(0,1.672),(-.20,1.680),(-.55,1.720),(-.85,1.765))];s.beads(N_,.0078,[0xf4ead8,0xd8a83a,0xb03a24,0xf4ead8],n=22);p,D=s.at(0,1.668,.012);s.tooth(p,V(0,-1,-.1),.042,.0095,W=s.w1(chest=1))
    # ---- vest: gold hem, the cross of the hills on the corner, a butterfly on the back
    def vs(q):
        P=q['P'];x,y=P[:,0]-.112,P[:,1]-1.318;fr=P[:,2]<.02;o=fill(len(x),GR);b=np.maximum(np.abs(x)-.062,np.abs(y)-.052);dk=np.maximum(b,np.abs(y)*1.15-np.abs(x));o=mix(o,0x1c1b1e,aaw(dk,q)*fr);d=np.maximum(np.minimum(np.abs(x*.84-y),np.abs(x*.84+y))*.77-.0095,b);return mix(o,Y,aaw(d,q)*fr)
    s.top(fab(vs,trim=Y,tw=.012,folds=1.1,seed=6,line=mul(GR,.55),over=mark('butterfly',Y,(0,1.475),.125)),1.236,1.756,lambda h:.66+1.5*np.maximum(0,h-1.62)-.20*ss(1.45,1.27,h),.026,nu=40,nv=12,thick=.013,fold=.006,lining=fab(mul(GR,.55),folds=.6),name='vest')
    s.sleeve(fab(GR,trim=Y,tw=.010,folds=.7,ends=True),-.050,.060,.016,fold=.3,nu=20,nv=5,name='shouldercap');s.hood(fab(GR,trim=Y,tw=.012,folds=.7,seed=8),fab(mul(GR,.62),folds=.6))
    # ---- waist
    s.belt(0x4a3728,1.212,.022,.050);q=s.rim(-.20,1.205,.058);s.pegs(q,s.hipw(1.2),2,.034,.085)
    s.skirt(fab(GR,trim=Y,tw=.016,folds=1.,seed=4),1.222,lambda a:.905+.13*ss(-.8,-2.4,a),-2.9,-.10,.50,.030,.016,8,nu=20,nv=9,lining=fab(mul(GR,.6),folds=.5));s.skirt(fab(GR,trim=Y,tw=.012,folds=1.,seed=5),1.222,lambda a:1.05-.05*np.sin(a*3),.35,3.2,.40,.026,.012,8,nu=18,nv=6,lining=fab(mul(GR,.6)))
    s.panel(fab(kentem(.075),trim=0xd9a12a,tw=.007,folds=.6,stitch=False),-.52,.058,1.226,.800,.050,.10,lining=fab(0x5a4418),fringe=(0xe0b040,.030));s.flagcloth('jamaica',.02,.066,1.218,.935,.040,.06)
    p=s.pouch(1.05,1.115,.052,.056,.030,0x7a6048,out=.055,W=s.w1(hips=.4,legA=.6));n=V(math.sin(1.05),0,-math.cos(1.05));s.plaque(p+n*.040+V(0,-.012,0),n,.024,.020,CARVED('butterfly'),s.w1(hips=.4,legA=.6),thick=.005,bw=.004);s.pouch(-1.75,1.130,.034,.044,.024,0x5e4836,out=.050,W=s.w1(hips=.4,legB=.6))
    return s
def zaria():
    """ZARIA, scarlet ibis: feathered shoulders, a gold breastplate, red braids to the hips"""
    SK=0x8a5230;R=0xb8222c;TL=0x2a7a9a
    s=Suit(SK,hair=0xa01c28,iris=0x8a2a1a,browc=0x5a1a18,vis=dict(eh=(.0102,.0066),ew=.0232,tilt=.0074,inner=-.0040,brow=(.0135,.0170,.0430,.0340,.0690,.0280),jaw=.0670,chin=.0150,lash=.0056,wing=.0100,lips=(.0030,.0040)),face=dict(lip=0x9c3430,marks=lambda x,y,z,col,A:mix(col,0xe8482a,A(np.minimum(stroke(np.abs(x),y,[(.060,-.030),(.074,-.022)],.0022,.0006),stroke(np.abs(x),y,[(.056,-.040),(.072,-.034)],.0022,.0006))))),fem=True,head=1.13,leg=1.02)
    KN=s.hd(0,.112,.100);s.hairset(KN+V(0,-.02,.04),KN+V(0,-.42,.10));s.crown((0,.100,.095),22,s.hairp(0x8c1822,rows=22,hi=1.9),.011,.007);lp=s.locp(0xb62230)
    s.tail(KN,(0,.45,.85),30,.66,.0170,lp,1.15,(0,-.22,.40),1.1,.020,.05,8,seg=10,flat=.95,vary=.35,pts=8,prof=([0,.1,.9,1],[.8,1.05,.95,.35]),key='braids',m=6);s.tail(KN,(0,.8,.55),9,.20,.0170,lp,1.5,(0,-.1,.3),1.6,.0,.05,9,seg=7,flat=.95,prof=([0,.1,.9,1],[.8,1.05,.95,.35]),key='braids',m=6,W=s.w1(head=.6,hair0=.4))
    rs=np.random.RandomState(3);cy=gold(.002)
    for i,(x,l) in enumerate(((-.05,.98),(.05,1.05),(-.095,.84),(.10,.80))): q=[KN+V(x*.4,-.02,.03),KN+V(x*1.1,-.16,.10),KN+V(x*1.5,-.40,.13),KN+V(x*1.7,-.66,.12+.02*(i%2)),KN+V(x*1.6,-l,.15)];q=[s.free(p_) for p_ in q];s.rope(q,.0150,0xa81e2a,s.hairw(),26,name='longbraid',nu=6);c=curve(q,40);[s._cuff(q,t,.0165,cy,s.hairw(),l=.026) for t in (.62,.97)];s.clump([c[-1],c[-1]+V(0,-.030,.004),c[-1]+V(0,-.070,.012)],.0145,s.hairp(0xb62230),s.hairw(),4,5,.9,key='bt',i=0,m=1)
    fw=s.frontw()
    for i,(x,ln,sw) in enumerate(((-.040,.215,-.052),(-.058,.150,-.040),(.040,.200,.052),(.060,.140,.038))): p=s.hd(x*.7,.098,-.062);s.shared('fb',i,2,lambda **c:s.lock([p+V(0,.01,.03),p,p+V(sw*.6,-.020,-.022),p+V(sw,-ln*.45,-.026),p+V(sw*1.1,-ln,-.012)],.0088,lp,fw,6,9,tip=.6,dens=.9,**c))
    def tia(q): return gold(.0035)(q)
    s.band(tia,.072,.0125,.020,.10,mat='metal',thick=.006,name='circlet');p=cast(s.vis.H,V(0,.072,.012)[None],V(0,0,-1)[None],.24,.028,.002)[0]*s.hh+s.hc;s.flower(p+V(0,.004,-.002),(0,.15,-1),.024,0xe8362c,0xf6c83a,s.w1(head=1))
    for sg in (-1,1):
        for k,(l,a,c_) in enumerate(((.115,.55,0),(.095,.95,1),(.075,1.35,2))): b=s.hd(sg*.092,.060,.020);s.feather(b,b+V(sg*math.sin(a)*l*.8,math.cos(a)*l,.045+.02*k),.0150,featherp(R,0xe85a24,0xf6b830) if k!=1 else featherp(TL,0x3aa0b0,0xf0d060),s.w1(head=1),(sg*.5,.2,-1),k,3,key='hf%d'%(k==1),low=2)
    s.earrings('hoop',0xe8b83c,.038,.0056)
    # ---- skin, feet, legs
    s.bust();s.arms();s.mitts();s.calves(y1=1.02,nv=20);s.tight(0x2b2026,.955,.006,top=1.235);s.legwrap(0x2c2228,.14,.36,cross=0xd8b8a0);s.sandal(strap=0x2c2024)
    gp=gold(.007);s.lplate(1.45,g([0,.55,1],[.640,.600,.560]),g([0,.6,1],[.300,.345,.400]),.014,9,7,.010,steel(GOLD,0xffe9a8,.007,wear=.15,art=lambda q,o:mix(o,mul(GOLD,.55),aaw(np.minimum(np.abs(np.hypot(q['x'],q['t']-.06)-.022)-.0016,np.abs(np.abs(q['x'])*1.6-(q['t']-.12))-.0018)+9*(q['t']<.02),q))),ridge=.008,name='greave',bw=.010,rise=.004);p=lambda:s.plaque(cast(s.Lg,s.legc(np.array([.545])),V(0,0,-1)[None],.2,.028)[0],(0,.1,-1),.013,.018,steel(0xc82a2c,0xffb0a0,.004,wear=0),s.w1(kneeA=1),low=2);s.on('AB',p)
    for y in (.420,.555): s.legring(fab(0x3a2a26,folds=0,stitch=True),y,y+.020,.0090)
    # ---- breastplate and collar
    def br(q,o): x,y=q['P'][:,0],q['P'][:,1];ax=np.abs(x);r=np.hypot(ax-.060,y-1.575);t=np.arctan2(y-1.575,ax-.060)/(2*np.pi);d=np.where(r<.040,np.abs(((r/.026-t)%1)-.5)*.026-.0022,np.abs(np.hypot(ax-.060,y-1.575)-.052)-.0018);return mix(o,mul(GOLD,.52),aaw(d,q)*(q['P'][:,2]<0))
    s.top(steel(GOLD,0xffe9a8,.006,wear=0,art=br),lambda a:1.500-.022*np.exp(-((np.abs(a)-.38)/.24)**2)+.030*ss(1.0,2.2,np.abs(a)),lambda a:1.650-.080*np.exp(-(a/.20)**2)-.075*ss(.75,1.9,np.abs(a)),None,.0125,nu=40,nv=7,mat='metal',fold=0,name='breastplate',inner=False,thick=.010);p,D=s.at(0,1.548,.022);s.plaque(p,D,.014,.018,steel(0xc82a2c,0xffb0a0,.004,wear=0),s.w1(chest=1),low=2)
    for sg in (1,-1): s.strip([(sg*.42,1.628),(sg*.50,1.700),(sg*.60,1.765),(sg*2.45,1.765),(sg*2.65,1.690),(sg*2.75,1.560)],.0095,fab(0x34242a,trim=GOLD,tw=.0035,folds=0),.0065,.006,n=18)
    a=np.linspace(-np.pi,np.pi,33);s.tube(np.array([V(math.sin(x)*.078,1.778+.010*math.cos(x)*-1.,.016-math.cos(x)*.076) for x in a]),.0072,gp,s.w1(chest=.6,neck=.4),7,'metal',name='torque',up=(0,1,0));N_=[s.at(x,h_,.008)[0] for x,h_ in ((.80,1.755),(.50,1.705),(.20,1.668),(0,1.660),(-.20,1.668),(-.50,1.705),(-.80,1.755))];s.beads(N_,.0068,[0xe8482a,0xf0c040,0x2a7a9a,0xf0c040],n=26)
    # ---- the wings on the shoulders
    P1=featherp(0xb01c24,0xe04a24,0xf6b42c);P2=featherp(0xe0452a,0xf6a82a,0xf8dc6a,(.25,.65));P3=featherp(0x1f5a7c,0x2f93a8,0x74c8b8)
    def wing():
        S=s.J['shoulderA']+V(-.012,.030,.012);W=s.w1(clavA=.55,shM_A=.45)
        for k,(n_,l,w,pt) in enumerate(((9,.300,.034,P1),(8,.215,.032,P2),(7,.140,.028,P3 ))):
            for i in range(n_): a=lerp(-.50,1.62,i/(n_-1));d=norm(V(math.cos(a),math.sin(a)*.95+.05,.26-.20*k));b=S+d*.014+V(0,0,-.010*k);s.feather(b,b+d*l*(1-.10*(i%2)),w,(P3 if k==0 and i%4==3 else pt),W,(.05,.15,-1),i,2,.10+.03*k,key='wing%d%d'%(k,i%4==3 if k==0 else 0),low=3 if i%2==0 else 2,nu=2 if k<2 else 2)
        s.dome(S+V(.018,.012,-.030),(.4,.3,-1),.030,.018,gp,W,nu=9);s.dome(S+V(.026,.017,-.047),(.4,.3,-1),.013,.008,steel(0xc82a2c,0xffb0a0,.002,wear=0),W,nu=7)
    s.on('AB',wing)
    # ---- waist: flag wrap, long red tails, cowries
    s.tailbone(1.225)
    def tt(q): P=q['P'];z=q['s']*.80-(q['Lv']-q['t'])*1.+.02;o=fill(len(z),0xcc232e);d=np.abs(z-.13);o=mix(o,0xf4efe6,aaw(d-.066,q));return mix(o,0x1d1b1f,aaw(d-.042,q))
    s.skirt(fab(0x8c1a24,folds=1.1,trim=0x5e1018,tw=.006,seed=7),1.226,lambda a:.560-.10*np.cos((a-3.14)*3),1.05,5.30,.50,.034,.024,9,nu=30,nv=11,ragged=.030,lining=fab(0x5a1018,folds=.6),name='backskirt')
    for a,l in ((1.42,.50),(-1.62,.46)): s.panel(fab(0xd42a30,folds=.9,trim=0xf0b43a,tw=.007,seed=3),a,.050,1.228,l+.06,.046,.13,.10,lining=fab(0x7a141c),taper=.35,nu=6,nv=10)
    s.skirt(fab(tt,trim=GOLD,tw=.009,folds=.7,seed=2),1.236,lambda a:.905+.085*np.sin(a*1.1),-1.45,1.15,.42,.030,.010,8,nu=20,nv=8,lining=fab(0x5a1018),fringe=(0xe8b83c,.030))
    s.belt(0x33262a,1.230,.021,.052);s.buckle(gold(.005),.034,.026,1.230,0,.012);p=s.rim(0,1.230,.074);s.flower(p,(0,0,-1),.019,0xe8362c,0xf6c83a,s.hipw(1.2),low=1)
    s.cowries([s.rim(a,y,.062+.010*math.cos(a)) for a,y in ((-1.15,1.205),(-.75,1.160),(-.30,1.135),(.30,1.135),(.75,1.160),(1.15,1.205))],.0125,s.hipw(1.2),n=10,skin=False)
    for y in (.905,.845): s.legring(fab(0x33262a,trim=0x57424a,tw=.003,folds=0),y,y+.020,.0045,q='A')
    c=s.legc(np.array([.86]))[0];s.tins(c+V(.098,.005,-.045),s.w1(legA=1),2,.034,.046,.0155,0x9a8678,(.42,0,.9))
    # ---- arms
    s.ring(gp,.505,.700,.0130,.009,mat='metal',n=5,flare=.010,name='bracer');s.ring(steel(0xc82a2c,0xffb0a0,.003,wear=0),.560,.578,.0215,.005,mat='metal',name='bracerband');s.ring(gp,.185,.208,.0055,.007,mat='metal',name='armlet');s.ring(gp,.725,.742,.0070,.006,mat='metal',name='bangle')
    return s
def makoa():
    """MAKOA, fists of the Pitons: a mountain of a fighter, sheepskin vest, forearms of cooling lava"""
    SK=0x6e3f25;BL=0x2a4a7c;FUR=0xe6d8ba;CH=0x322d38;LB=0x5a9ad8
    s=Suit(SK,hair=0x1c1512,iris=0x6a3214,browc=0x15100e,vis=dict(eh=(.0076,.0056),ew=.0206,tilt=.0036,inner=-.0040,brow=(.0095,.0085,.0420,.0270,.0690,.0235),browh=.0120,jaw=.0850,chin=.0300,nose=(.0126,.0148),bridge=.0100,mouth=(-.0710,.0260),frown=.0040,lips=(.0024,.0032)),face=dict(beard=(fullbeard(),),wrinkle=1.),bulk=1.36,sw=.288,arm=1.40,leg=1.16,head=1.12)
    J=s.J;s.scalp(rows=12,off=.006,paint=s.hairp(rows=12,hi=1.5));s.locs(46,.155,.0190,s.locp(0x261c18),(0,.10,.45),.30,.11,.06,.60,3,.30,.06,None,False,.10,0xc8922e,7,6,m=5);s.beard(0x211815,50,.040,.0150)
    s.kerchief(rope_paint(0xc9a86a),.070,.013,tails=(.16,.13),off=.018);s.cowries([(cast(s.vis.H,V(0,.066+.0,.012)[None],norm(V(math.sin(a),0,-math.cos(a)))[None],.24,.030,.002)[0]*s.hh+s.hc) for a in (-.55,-.28,0,.28,.55)],.0135,s.w1(head=1),n=5,raw=True,skin=False);s.earrings('ring',GOLD)
    # ---- fists of rock
    lv=lavap(s=24,w=.17);A0=.40
    def blend(q): return ss(A0-.04,A0+.10,(q['P']*[1,1,1]-J['shoulderA'])@s.hu)
    s.ink_=None;AR=lavap(s=30,w=.20,skin=SK,fade=blend);s.arms(t1=.40)
    def forearm():
        ts=np.linspace(.34,.80,11);P,D=s.arm(s.Ar,ts,18,(I2(ts,[.34,.44,.60,.80],[.002,.016,.030,.036]))[:,None]);P[:,-1]=P[:,0];s.surf(P,glowing(AR),s.armw(),D,'leather',wrap=True,name='embers',dens=1.)
        rs=np.random.RandomState(7);u=s.hu;S=J['shoulderA'];W=s.armw();k=0
        for t,n_,rr,sz in ((.485,7,.066,.046),(.565,7,.082,.054),(.650,7,.092,.058),(.735,7,.094,.058)):
            for i in range(n_): a=(i+.5*(k%2))/n_*6.283+rs.uniform(-.1,.1);d=s.hf*math.cos(a)+s.hb*math.sin(a);R=np.stack([np.cross(d,u),u,d],1);s.rock(S+u*(t+rs.uniform(-.01,.01))+d*rr,(sz*.96,sz*.88,sz*.56),W,rk,seed=k*7+i,R=R,nu=7,nv=4,m=6)
            k+=1
    def rk(q): o,g_=lavap(s=19,w=.10)(q);return dict(rgb=o,mat=np.where(g_>.25,5,2),spec=.25)
    def fist():
        K=J['knuckA'];u=s.hu;W=s.w1(handA=1);WF=s.w1(fingA=.75,handA=.25);b,f_=s.hb,s.hf
        s.rock(K-u*.010,(.098,.105,.088),W,rk,seed=61,R=np.stack([f_,u,b],1),nu=9,nv=5,key='palmrock',m=1)
        for i in range(4): z=(1.5-i)*.050;s.rock(K+u*.082+f_*z+b*.026,(.031,.050,.044),WF,rk,seed=40+i,R=np.stack([f_,u,b],1),m=4,key='kn');s.rock(K+u*.120+f_*z-b*.030,(.029,.040,.042),WF,rk,seed=50+i,R=np.stack([f_,u,b],1),m=4,key='kn')
        s.rock(K+f_*.100-b*.010+u*.018,(.040,.062,.042),s.w1(handA=1),rk,seed=70,R=np.stack([f_,norm(u+f_*.35),b],1),m=1,key='thumb')
    s.on('AB',forearm);s.on('AB',fist);s.bust()
    # ---- legs
    s.pants(CH,.415,1.30,seed=5);s.legring(fab(kentem(.060,a=0xd8a02e,b=0x9c2f24,c=0x2c5a86),trim=0xd8a02e,tw=.006,folds=.4,stitch=False),.385,.455,.0220,.011,nu=20);s.legties(.42,0xe0b04a,.066);s.legwrap(None,.13,.41,nu=18);s.sandal()
    # ---- shells on a cord, harness, sheepskin vest
    N_=[s.at(a,h_,.012)[0] for a,h_ in ((.85,1.800),(.60,1.735),(.30,1.675),(0,1.655),(-.30,1.675),(-.60,1.735),(-.85,1.800))];s.beads(N_,.0060,[0x8a5a34],n=30);c_=curve(N_,40)
    for i,t in enumerate(np.linspace(.20,.80,7)): p=c_[int(t*40)]+V(0,-.012,-.008);k=1-abs(i-3)*.12;s.tooth(p,V((i-3)*-.06,-1,-.15),.052*k,.020*k,0xf0e0be,s.w1(chest=1),flat=.45,bend=.1,nu=7)
    vp=fab(BL,trim=mul(BL,.62),tw=.012,folds=1.2,seed=6,over=mark('piton',0xe8dcc0,(0,1.500),.150));s.top(vp,1.262,1.782,lambda h:.72+1.3*np.maximum(0,h-1.62),.034,nu=36,nv=11,thick=.018,fold=.007,lining=fab(FUR,folds=.8,stitch=False),name='vest');v=s.last('vest');T_=s.fig.torso
    for e in ('left','right'): E=s.edges(v,e);s.fur(E,lambda p:V(-p[0]*2.2,.0,-.14),FUR,.052,.0150,.0150,W=T_,seed=1)
    s.fur(s.edges(v,'bottom'),(0,-1,0),FUR,.040,.021,.0150,W=T_,seed=2,low=2);s.fur(s.edges(v,'top')[2:-2],lambda p:V(p[0]*.5,1.,p[2]*.8),FUR,.045,.019,.0150,W=T_,seed=3)
    def arm_fur(): P,_=s.shoulder(lambda P:s.Ua(P,.08),np.array([.004,.012]),18,.004);P=P[1];P[-1]=P[0];s.fur(P,lambda p:s.hu*.9+(p-J['shoulderA'])*2.,FUR,.044,.019,.0150,W=s.w1(clavA=.45,shM_A=.55),seed=4)
    s.on('AB',arm_fur)
    s.strip([(1.20,1.36),(.90,1.50),(.66,1.62),(.60,1.72),(.75,1.80)],.0190,fab(0x2b2630,trim=0x4e4658,tw=.004,folds=0),.052,.009);p,D=s.at(.68,1.600,.064);s.plaque(p,D,.036,.026,CARVED('piton'),s.w1(chest=1),thick=.008,bw=.005)
    # ---- waist
    s.obi(fab(LB,folds=1.4,stitch=False,dirs=(1.,.15),seed=3,trim=mul(LB,.72),tw=.006),1.318,.034,.030,thick=.014,wob=.004);s.belt(0x3e332f,1.240,.036,.050,.011);s.buckle(CARVED('piton'),.046,.036,1.240,-.10,.004)
    s.skirt(fab(CH,trim=0xb8923a,tw=.014,folds=1.,seed=4,over=border(kentem(.06),.045,0x3a2c18)),1.236,lambda a:.905+.045*np.cos(a*3),.75,5.35,.40,.026,.020,9,nu=30,nv=8,lining=fab(0x1f1b24))
    s.panel(fab(kentem(.080,b=0x9c2f24,c=0x2c5a86),trim=0xd8a02e,tw=.008,folds=.6,stitch=False),.42,.062,1.222,.790,.040,.10,lining=fab(0x5a4418),fringe=(0xe0b040,.034));s.flagcloth('stlucia',-.16,.100,1.215,.640,.058,.12,fr=(0xecc868,.045),trim=0xf0e8d8)
    s.tins(s.rim(-.72,1.215,.070),s.hipw(1.2),2,.044,.056,.0185,0x7a6a5a,(math.cos(.72),0,-math.sin(.72)));p=s.pouch(1.05,1.110,.066,.068,.036,0x8a7058,out=.060,W=s.w1(hips=.4,legA=.6));n=V(math.sin(1.05),0,-math.cos(1.05));s.plaque(p+n*.048+V(0,-.014,0),n,.032,.025,CARVED('butterfly'),s.w1(hips=.4,legA=.6),thick=.006,bw=.004)
    return s
def amara():
    """AMARA, ember jaguar: white locs, a purple robe slipping off the shoulders, hands of coal with burning claws"""
    SK=0x7c4828;P0=0x5e2872;P1=0x3e1a50;G=0xe0b450;W_=0xe6e0dd
    def marks(x,y,z,col,A):
        for i in range(3): col=mix(col,0xf4eee4,A(stroke(np.abs(x),y,[(.050+.007*i,-.018-.002*i),(.047+.007*i,-.036-.002*i)],.0015,.0005)))
        return mix(col,0xf4eee4,A(stroke(x,y,[(0,.060),(0,.038)],.0022,.0006)))
    s=Suit(SK,hair=0xd2ccca,iris=0xf0b020,browc=0xcfc6c2,vis=dict(eh=(.0098,.0062),ew=.0234,tilt=.0080,inner=-.0046,brow=(.0135,.0165,.0430,.0350,.0690,.0290),jaw=.0665,chin=.0150,lash=.0058,wing=.0110,lips=(.0032,.0042)),face=dict(lip=0x5a2430,marks=marks),fem=True,head=1.13,leg=1.03)
    J=s.J;KN=s.hd(0,.120,.090);s.hairset(KN+V(.02,-.02,.05),KN+V(.10,-.40,.18));lp=s.locp(0xe2dcd8);s.crown((0,.108,.090),20,s.hairp(0xcfc8c6,rows=20,hi=1.25),.011,.006)
    s.tail(KN,(.30,.50,.80),36,.80,.0190,lp,1.25,(.26,-.10,.62),.72,.030,.05,8,seg=11,flat=.95,vary=.35,pts=8,prof=([0,.1,.85,1],[.8,1.05,.9,.40]),key='wl',m=6);s.tail(KN,(0,.8,.4),9,.22,.0185,lp,1.5,(.1,-.1,.4),1.4,0,.05,9,seg=7,flat=.95,prof=([0,.1,.85,1],[.8,1.05,.9,.40]),key='wl',m=6,W=s.w1(head=.6,hair0=.4))
    rs=np.random.RandomState(5);cy=gold(.002)
    for i in range(9): # cuffs on the outer locs
        P=s.last('hairclump') if 0 else [p for p in s.parts if p['name']=='hairclump'][i*4]['P'];c=P[:,:-1].mean(1);s._cuff(c[1:-1],.62+.08*(i%3),.0205,cy,s.hairw(),l=.026)
    fw=s.frontw()
    for i,(x,ln,sw) in enumerate(((-.036,.260,-.060),(-.056,.190,-.046),(.036,.240,.060),(.060,.170,.042))): p=s.hd(x*.7,.098,-.062);s.shared('fw',i,2,lambda **c:s.lock([p+V(0,.01,.03),p,p+V(sw*.6,-.020,-.022),p+V(sw,-ln*.45,-.026),p+V(sw*1.05,-ln,-.012)],.0110,lp,fw,6,9,tip=.6,dens=.9,**c))
    s.band(gold(.0035),.070,.0095,.020,.10,mat='metal',thick=.006,name='circlet');p=cast(s.vis.H,V(0,.070,.012)[None],V(0,0,-1)[None],.24,.028,.002)[0]*s.hh+s.hc;s.plaque(p+V(0,-.004,0),(0,.1,-1),.013,.020,steel(0xf07a1a,0xffe0a0,.004,wear=0),s.w1(head=1),low=2);s.earrings('disc',0xe8b83c,.030)
    # ---- coal hands: skin turns to ember above the wrist
    AR=lavap(s=34,w=.19,skin=SK,fade=lambda q:ss(.46,.66,(q['P']-J['shoulderA'])@s.hu));s.ink_=lambda q,o,part:(lambda r:(r[0],r[1]))(AR(q)) if part=='arm' else o;s.bust();s.arms();HL=glowing(lavap(s=34,w=.17));s.mitts(skin=HL)
    def claws(): # nails of fire
        u,K=s.hu,J['knuckA'];em=ember()
        for i in range(4): z=(1.5-i)*.0225;b=K+u*(.088-.006*abs(i-1.2))+s.hf*z+s.hb*.006;s.shared('claw',0,1,lambda **k:s.tube([b-u*.022,b+u*.045+s.hb*.014,b+u*.105+s.hb*.010,b+u*.165-s.hb*.018],[.0095,.0105,.0070,.0006],em,s.w1(fingA=1),6,'glow',flat=.75,up=s.hb,name='claw',low=3,**k))
        b=K+s.hf*.062+u*.010;d=norm(u+s.hf*.7);s.shared('claw',0,1,lambda **k:s.tube([b-d*.014,b+d*.035,b+d*.080,b+d*.115-s.hf*.010],[.0090,.0098,.0065,.0006],em,s.w1(handA=1),6,'glow',flat=.75,up=s.hb,name='claw',low=3,**k))
    s.on('AB',claws)
    # ---- legs
    s.calves(y1=1.04,nv=20);s.tight(0x2b2230,.965,top=1.24);s.legwrap(None,.13,.50);s.sandal();[s.legring(fab(0x2b2230,trim=0x5a4a60,tw=.003,folds=0),y,y+.022,.0055,q='B') for y in (.80,.74)];s.legring(gold(.003),.775,.785,.0070,q='B',mat='metal')
    # ---- bodice, robe with woven gold
    s.top(fab(0x2b2230,trim=G,tw=.0055,folds=.6),lambda a:1.415,lambda a:1.650-.055*np.exp(-(a/.24)**2)-.02*ss(1.2,2.4,np.abs(a)),None,.010,nu=34,nv=8,inner=False,name='bodice');[s.strip([(sg*.50,1.640),(sg*.62,1.715),(sg*.80,1.765)],.007,fab(0x2b2230,trim=G,tw=.0025,folds=0),.009,.005,n=8) for sg in (1,-1)]
    zg=zigm(P1,G,.055);bd=border(zg,.075,G);sp=mark('spiral',G,(0,.86),.135)
    def robe(sd,**k): return fab(P0,trim=G,tw=.0065,folds=1.2,seed=sd,over=bd,ao=.55,**k)
    lin=fab(0x3a1848,folds=.7,seed=3);s.top(fab(P0,trim=G,tw=.0065,folds=1.1,seed=5,over=lambda q,o:mix(o,G,aaw(np.abs(q['P'][:,1]-1.575)-.0016,q))),1.275,lambda a:1.600-.02*np.cos(a),lambda h:.42-.9*(1.50-h)*(h<1.50)+1.2*np.maximum(0,h-1.50),.024,nu=34,nv=9,thick=.011,lining=lin,name='robe')
    s.bigsleeve(fab(P0,trim=G,tw=.0065,folds=1.2,seed=7,ends=True,dirs=(.9,.3),over=border(zg,.070,G)),.085,.560,.086,.150,2.0,.66,lining=lin,nu=24,nv=11,point=.10,fold=.012)
    def fold_(): ts=np.array([.060,.075,.110,.130]);P,D=s.arm(s.Ar,ts,22,np.array([.016,.032,.034,.018])[:,None]);P[:,-1]=P[:,0];s.sheet(P,.010,fab(zg,trim=G,tw=.006,folds=.5,ends=True,stitch=False),s.armw(),D,name='robefold',wrap=True,inner=True)
    s.on('AB',fold_)
    s.obi(fab(P1,trim=0x8a4aa0,tw=.006,folds=.9,dirs=(1.,.1)),1.320,.044,.020,thick=.011);s.obi(fab(0x8a3a90,folds=1.2,stitch=False,dirs=(1.,.1)),1.272,.018,.036,thick=.010);q,D=s.at(.12,1.272,.056)
    a=np.linspace(-np.pi,np.pi,41);RP=np.array([s.tor(np.array([x]),np.array([1.322+.005*math.sin(x*2)]),.040)[0][0] for x in a]);RP[-1]=RP[0];s.rope(RP,.0095,0xc85aa8,s.hipw(1.31),raw=True,name='ropebelt');q,D=s.at(.10,1.320,.050);s.knot(q,(0,0,-1),.0098,0xc85aa8,s.hipw(1.31),1.15);s.place['cordA']=('hips',q+V(0,-.02,-.01));s.cordtail(q+V(.010,-.022,-.010),(0,0,-1),.170,.0085,0xc85aa8,'cordA',.010,G,.080);s.cordtail(q+V(-.024,-.020,-.008),(0,0,-1),.120,.0085,0xc85aa8,'cordA',-.010,G,.080);s.plaque(q+V(.012,-.115,-.016),(0,0,-1),.015,.022,gold(.004),s.w1(cordA=1),low=2)
    s.tailbone(1.235);s.skirt(robe(9),1.262,lambda a:.300+.10*np.cos(a)+.05*np.sin(a*2),.62,2*np.pi-.30,.62,.022,.028,10,nu=40,nv=15,lining=lin,W=s.robew(1.24),name='robeskirt');s.skirt(fab(P0,trim=G,tw=.0065,folds=1.,seed=12,over=border(zg,.055,G)),1.268,lambda a:.985-.10*np.sin(a+.4),.85,2*np.pi-.95,.66,.046,.016,9,nu=28,nv=7,lining=lin,name='robeover')
    s.flagcloth('dominicana',.10,.074,1.240,.655,.040,.09,fr=None,trim=0xf0e8d8,point=.05);s.belt(0x6a2a70,1.262,.012,.052) if 0 else None
    s.beads([V(-.060,1.815,-.048),V(-.035,1.795,-.074),V(0,1.788,-.084),V(.035,1.795,-.074),V(.060,1.815,-.048)],.0085,[G,0x8a2a3a],s.w1(neck=.8,chest=.2),n=12,skin=False)
    return s
def diego():
    """DIEGO, coquí blade: the hood of the little tree frog, camouflage cloth, bandaged forearms"""
    SK=0x7a4a2c;G=0x3a7236;DG=0x24502a;Y=0xe0c040;CR=0xd4c4a4;BK=0x2a272c
    def mask(x,y,z,col,A): # painted under the cloth mask, seen at the edges only
        return col
    s=Suit(SK,hair=0x211815,iris=0x8a5a1c,vis=dict(eh=(.0094,.0068),ew=.0216,tilt=.0056,inner=-.0040,brow=(.0115,.0110,.0420,.0310,.0680,.0265),browh=.0090,jaw=.0745,chin=.0195),face=dict(wrinkle=.35),sw=.210,bulk=.92,arm=.90,head=1.17,muscle=.9)
    J=s.J;h=s.hh;c=s.hc
    # ---- curls under the hood, the coquí hood with its eyes, the frog mask
    s.scalp(rows=12,off=.004);s.curls(34,.0125,.012,s.locp(0x2a1f1a),.30,.98,4,.0,.85,s.w1(head=1),5,6);fw=s.w1(head=1)
    for i,(x,y1,sw,r) in enumerate(((-.060,.022,-.020,.0125),(-.040,.034,-.026,.0135),(-.018,.040,-.018,.0135),(.006,.038,.012,.0135),(.030,.036,.024,.0135),(.052,.026,.022,.0125))): s.clump([s.hd(x*.8,.110,-.070),s.hd(x,.092,-.108),s.hd(x+sw*.6,.066,-.122),s.hd(x+sw,y1+.014,-.112),s.hd(x+sw*.55,y1+.002,-.108)],r,s.hairp(0x2a1f1a),fw,7,6,.7,up=(1,0,0),key='fr',i=i,m=3,prof=([0,.15,.5,.8,1],[.7,1.,1.1,.8,.25]))
    def hp(q):
        o=camo([G,DG],9)(q);v=q['v'];return o
    s.hoodup(fab(hp,trim=Y,tw=.010,folds=.7,seed=3),fab(DG,folds=.6),rx=.150,ry=.182,back=.190,front=-.088,cy=.020,open_=2.42)
    for sg in (1,-1):
        e=c+V(sg*.088,.196,-.020)*h;n=norm(V(sg*.42,.16,-1.))
        def eye(q,e=e,n=n): d=norm(q['P']-e);k=d@n;o=fill(len(k),G);px=dict(px=q['px']/.05);o=mix(o,0x1a2a16,aaw(.42-k,px));o=mix(o,0xf4b81e,aaw(.52-k,px));u_=d-n*k[:,None];o=mix(o,0xffe27a,aaw(.52-k,px)*(u_[:,1]<-.12));o=mix(o,0x17131a,aaw(np.maximum(np.abs(u_[:,1])-.13-.10*np.clip(1-np.abs(u_[:,0])*2,0,1),np.abs(u_[:,0])-.52),px)*(k>.5));return dict(rgb=mix(o,0xffffff,aaw(np.hypot(u_[:,0]+.22,u_[:,1]-.24)-.09,px)*(k>.5)),spec=.9,ao=.2)
        s.surf(np.array([[e+V(math.cos(a)*math.cos(b),math.sin(b),math.sin(a)*math.cos(b))*V(.047,.052,.047) for a in np.linspace(0,6.2832,15)] for b in np.linspace(-1.5,1.5,9)]),eye,s.w1(head=1),e,'leather',wrap=True,name='frogeye',dens=1.4,low=3)
        s.tube([e+V(sg*x*1.,y,z) for x,y,z in ((-.052,-.010,-.022),(-.034,.036,-.030),(.004,.056,-.020),(.040,.030,-.016),(.053,-.012,-.006))],[.006,.0105,.0115,.0105,.006],fab(DG,folds=0,stitch=False),s.w1(head=1),6,name='froglid',up=(0,0,-1),caps=(.8,.8),low=2)
    def mk(q):
        L=(q['P']-c)/h;x,y=L[:,0],L[:,1];ax=np.abs(x);o=fill(len(x),0x74b23a);m=np.abs(y+.076-.006*np.cos(ax*60)+ax*ax*3.)-.0016;o=mix(o,0x2c5a20,aaw(m,q)*(ax<.062));o=mix(o,0x2c5a20,aaw(np.hypot(ax-.011,y+.046)-.0035,q));sp=np.minimum(np.hypot(ax-.052,y+.040)-.008,np.hypot(ax-.066,y+.062)-.006);return mix(o,0x4a8628,aaw(sp,q))
    a=np.linspace(-1.42,1.42,17);vs=np.linspace(0,1,7)[:,None];top=lambda a_:-.030+.018*np.exp(-(a_/.22)**2)-.012*np.abs(a_);y=top(a)[None]*(1-vs)+(-.118+.030*np.abs(a)[None])*vs;D=np.stack([np.sin(a),0*a,-np.cos(a)],-1);O=np.stack([0*y,y,0*y-.010],-1);M=cast(s.vis.H,O,np.repeat(D[None],7,0),.24,.0085,.002)*h+c;s.sheet(M,.005,fab(mk,trim=0x35661f,tw=.0040,folds=0,stitch=False,weave=0),s.w1(head=1),np.repeat(D[None],7,0),name='frogmask',inner=False,dens=1.5)
    # ---- skin with cane-leaf tattoos
    def tat(q,o,part):
        if part!='arm': return o
        P=q['P'];t=(P-J['shoulderA'])@s.hu;r=P-J['shoulderA']-s.hu*t[:,None];a=np.arctan2(r@s.hb,r@s.hf);d=np.abs(np.sin(a*2.5+3.2*np.sin(t*30)+t*26))-.42;return mix(o,0x33201c,aaw(d*.012,q)*(t>.02)*(t<.185)*.85)
    s.ink_=tat;s.arms(t1=.62);s.ring(0xe8e0d0,.205,.222,.0060,.005);s.ring(fab(BK,trim=0x4a444e,tw=.003,folds=0),.228,.256,.0070,.006);s.ring(fab(BK,trim=0x4a444e,tw=.004,folds=.4,ends=True),.465,.585,.0085,.008,n=4,name='armguard');s.handwrap(0xe4dacb,.585,.770,.60);s.mitts(fab(BK,trim=Y,tw=.004,folds=.4,mat=2));s.ring(fab(camo([G,DG,Y],30),folds=0,stitch=False),.735,.760,.0120,.006)
    # ---- legs
    s.pants(CR,.415,1.20,seed=7);s.legring(fab(mul(CR,.90),folds=.6),.396,.432,.0195,.009);s.legwrap(None,.13,.42);s.sandal(strap=0x2a2628);s.legring(fab(camo([G,DG,Y],26),folds=.3,trim=Y,tw=.003,stitch=False),.150,.185,.0135,.007,q='A');s.legring(fab(0x5a4028,folds=0),.860,.886,.0070,q='B',sdf=s.Pn,nu=20)
    # ---- shirt, cape, sash
    s.top(fab(BK,folds=.9,trim=0x4a444e,tw=.006,seed=3),1.23,1.760,None,.0085,nu=32,nv=11,inner=False,name='tank');s.throat(1.735)
    cm=camo([G,DG,mul(G,1.25)],7);cp=fab(cm,trim=Y,tw=.012,folds=1.1,seed=5,over=mark('spiral',Y,(0,1.440),.105));s.cape(cp,lambda t:1.075+.03*np.cos(t*7)-.05*np.cos(t-np.pi),lambda y:2.72-.95*ss(1.62,1.30,y),1.752,.34,.018,8,ragged=.022,off=.030,lining=fab(DG,folds=.6),seed=4,nu=34,nv=11,mid=1.55)
    s.scarf(fab(cm,folds=.9,stitch=False,seed=4),.104,.038,1.800,2,.034);p,D=s.at(.0,1.690,.060);s.both('cord','chest',p+V(.012,.02,0));s.on('AB',lambda:s.cordtail(p+V(.014,.012,-.006),(0,0,-1),.085,.0048,0xd8c48a,'cordA',.006,Y,.034))
    s.obi(fab(camo([0x5a7a34,0x2f4a24,0xc8b43a],15),folds=.9,stitch=False,dirs=(1.,.1)),1.292,.036,.026,thick=.012);s.belt(0x5a4028,1.232,.020,.046);s.buckle(CARVED('spiral',0x9a6a3a),.030,.024,1.232,-.06,.004)
    s.skirt(fab(camo([G,DG,mul(G,1.25)],7),trim=mul(DG,.7),tw=.008,folds=1.,seed=8),1.232,lambda a:.915+.05*np.sin(a*3),.62,5.55,.42,.028,.018,9,nu=30,nv=8,ragged=.022,lining=fab(mul(DG,.7)));s.flagcloth('puertorico',-.52,.078,1.224,.800,.050,.08,trim=0xf0e8d8)
    p=s.pouch(1.08,1.120,.052,.052,.030,0x6e543c,out=.050,W=s.w1(hips=.4,legA=.6));n=V(math.sin(1.08),0,-math.cos(1.08));s.plaque(p+n*.040+V(0,-.012,0),n,.024,.020,CARVED('spiral',0x9a6a3a),s.w1(hips=.4,legA=.6),thick=.005,bw=.004);s.pouch(-1.60,1.130,.034,.044,.024,0x6e543c,out=.050,W=s.w1(hips=.4,legB=.6));s.legties(.415,0x4a7a34,.050)
    return s
CAST=dict(kairo=kairo,zaria=zaria,makoa=makoa,amara=amara,diego=diego)
