"""The healing team, drawn after its character sheet: Imani, Celeste, Kwame, Anya, Lucien."""
from look import *
CR=0xf0d8c2
def sea(x,y,R=.062,h=.045,step=.150,seed=0.): # solid blue below, great curls standing on it, white lines wound into them; returns (blue, white)
    i=np.floor(x/step+seed);b=np.full(len(x),9.);w=np.full(len(x),9.)
    for k in (-1,0,1): j=i+k;cx=(j+.5-seed)*step;rr=R*(.80+.42*hsh(j,5));cy=h+rr*.55+.012*hsh(j,9);fl=np.where(hsh(j,2)>.35,1.,-1.);X=(x-cx)*fl;Y=y-cy;d=np.hypot(X,Y);b=np.minimum(b,d-rr);b=np.minimum(b,stroke(X/rr,Y/rr,[(.55,.75),(1.15,.70),(1.55,.20),(1.50,-.20)],.16,.03,14)*rr);t=np.arctan2(Y,X)/(2*np.pi);sp_=np.abs(((d/rr*1.75-t)%1)-.5)/1.75*rr-rr*.050;w=np.minimum(w,np.where((d<rr*.90)&(Y>-rr*.62),sp_,9.))
    b=np.minimum(b,y-h-.016*np.sin(x*2*np.pi/step*1.5+1.));w=np.minimum(w,np.where(y<h*.9,np.abs(y-h*.42-.010*np.sin(x*2*np.pi/step*1.5+1.4))-.0036,9.));return b,w
def big_waves(a,b,y0=.60,k=1.): # great breaking waves painted round the lower part of a trouser leg or a sleeve
    def f(x,y,o,q):
        d=np.minimum.reduce([wave_(x+.035,y-.055*k,.060*k),wave_(x-.105,y-.015*k,.052*k),wave_(-x-.165,y-.045*k,.050*k)]);d=np.minimum(d,np.maximum(y+.040*k-.012*np.sin(x*38),-9.));return mix(o,b,aaw(d,q))
    return f
def imani():
    """IMANI, root medicine: great dark locs with leaves and white flowers, a yellow shawl, gourds on the belt, a bamboo staff"""
    SK=0xa44d23;O=0x55613a;Y=0xe4a614;DO=0x48552f;BR=0x54382e;LE=0x5f3d33
    s=lady(SK)
    s.hairset(s.hd(0,.02,.10),s.hd(0,-.28,.17));s.scalp(rows=12,off=.010,paint=s.hairp(0x221a20,rows=12,hi=1.5));lp=s.locp(0x241b21)
    s.locs(50,.60,.0235,lp,(0,-.20,.30),1.25,.05,.0,.60,14,.28,.05,None,True,0,0,7,9,m=6,tip=.80,keep=lambda n:n[1]<.80 and (n[2]>-.05 or (abs(n[0])>.86 and n[1]<.4)));s.locs(18,.24,.0225,lp,(0,-.02,.45),.75,.13,.50,.60,3,.3,.06,None,True,0,0,7,7,m=4,tip=.80,keep=lambda n:n[2]>-.20 and n[1]<.88)
    WH=s.w1(head=1);lf=lambda a,b:lambda q:dict(rgb=mix(lerpc(q,mul(a,.75),b,ss(0,.8,q['v'])),mul(b,1.35),(np.abs(q['u']-.5)<.06)),spec=.2);G1=lf(0x4e7a34,0x86a04a)
    for i,(b,d,l) in enumerate((((.012,.150,-.090),V(.05,1.,-.10),.115),((.045,.140,-.092),V(.85,.62,-.10),.105),((-.080,.132,-.080),V(-.9,.55,-.12),.095),((.070,.120,-.090),V(.95,.10,-.2),.070),((-.098,.075,-.070),V(-.5,-.75,-.25),.060))): b=s.hd(*b);d=norm(d);s.leaf(b,b+d*l,l*.28,G1,WH,n=norm(V(d[0]*.2,.25,-1)),nu=2,nv=5,key='hl',i=0,m=1)
    for (x,y,z),n,r in (((-.052,.136,-.112),(-.25,.35,-1),.047),((.088,.110,-.100),(.45,.25,-1),.042),((-.106,.070,-.075),(-.75,.1,-.75),.028)): s.flower(s.hd(x,y,z),n,r,0xfff0de,0xeeb040,WH,low=2)
    hoops(s,.029,.0055);s.bust();s.arms();s.mitts(fab(BR,folds=.4,mat=2,trim=mul(BR,1.25),tw=.003));s.handwrap(CR,.480,.660,.62,off=.011);s.ring(fab(BR,folds=.5,mat=2),.650,.735,.0085,.007,name='bracer')
    legs(s,O,loose=1.42,strap=0x5a4138,sole=0x2f2320,cuff=0x4a3a30,band=BR,seed=3)
    s.top(fab(DO,folds=1.1,trim=mul(DO,1.3),tw=.006),lambda a:1.462+0*a,lambda a:1.665-.075*np.exp(-(a/.24)**2)-.030*ss(.8,1.9,np.abs(a)),None,.0120,nu=40,nv=8,inner=False,name='croptop');s.strip([(-.42,1.652),(-.12,1.590),(0,1.560),(.12,1.590),(.42,1.652)],.008,fab(CR,folds=.3),.021,.005,n=12)
    s.top(wrapcloth(CR,.026),1.275,1.402,None,.0105,nu=38,nv=5,inner=False,name='bellywrap')
    # ---- shawl: a deep cowl and a cloth over both shoulders, white flowers near the hem
    fw=lambda q,o:mix(o,0xf8e8d4,aaw(flower_((((q['x']+.075)/.150)%1-.5)*.150,q['Lv']-q['t']-.080,.036),q))
    sh=fab(Y,trim=0xf4d08a,tw=.009,folds=1.2,seed=5,dirs=(.15,1.),over=fw);CW=s.capew(lift=.66,t1=.12,r0=.29,r1=.12)
    s.cape(sh,lambda t:1.375-.060*np.cos(t)*0+.020*np.cos(t*2),lambda y:2.86-.62*ss(1.62,1.40,y),1.752,.52,.012,8,off=.064,lining=fab(mul(Y,.60),folds=.8),seed=4,nu=50,nv=9,mid=1.585,name='shawl',W=CW)
    s.scarf(fab(Y,folds=1.4,fs=.6,seed=8),.146,.062,1.768,2,.060);s.scarf(fab(Y,folds=1.4,fs=.6,seed=9),.116,.050,1.818,1,.040)
    # ---- belt hung with little things
    s.belt(BR,1.236,.030,.036);HB=lambda a:s.w1(hips=.9,legA=.1)
    def gourd(a,y,k,col=0xe8c8a0): q=s.rim(a,y,.075);s.tube([q+V(0,yy*k,0) for yy in (-.050,-.044,-.022,.004,.018,.034,.046,.056)],[.014*k,.028*k,.034*k,.024*k,.015*k,.019*k,.013*k,.006*k],lambda q_:dict(rgb=mix(fill(len(q_['v']),col),mul(col,.62),(q_['v']<.10)*1.)),s.w1(hips=1),9,name='gourd',low=2);s.tube([q+V(0,.050*k,0),q+V(0,.080*k,.004)],[.0045,.0045],fab(BR,folds=0),s.w1(hips=1),5,name='gcord',low=1)
    for a,y,k,c in ((-.10,1.150,1.12,0xe8c8a0),(.98,1.165,.95,0x8a8a48),(1.28,1.150,.90,0xb8a058)): gourd(a,y,k,c)
    lin=fab(mul(Y,.62),folds=.7)
    for a,w,y0 in ((.80,.044,1.060),(-.52,.050,1.060),(.52,.034,1.090)): s.panel(fab(Y,trim=0xf4dcae,tw=.010,folds=.9,seed=int(a*9)),a,w,1.215,y0,.056,.06,.012,lining=lin,taper=.35)
    s.panel(fab(Y,trim=0xf6dcae,tw=.008,folds=1.,seed=3,over=on_(flower_,0xf8e8d4,0,.110,.060)),.34,.092,1.226,.700,.058,.12,.0,lining=lin,taper=.42,point=.020)if 0 else s.panel(fab(Y,trim=0xf6dcae,tw=.008,folds=1.,seed=3,over=on_(flower_,0xf8e8d4,0,.110,.060)),.34,.092,1.226,.700,.058,.12,.020,lining=lin,taper=.42)
    s.pouch(-.98,1.150,.052,.054,.032,0x4e3b34,out=.056,W=s.w1(hips=.7,legB=.3));thighbag(s,-1,.955,LE,w=.062,h=.074,d=.036);thighbag(s,1,.945,LE,w=.044,h=.056,d=.028,a=1.50)
    return s
def celeste():
    """CELESTE, keeper of the springs: a cloud of black curls behind a painted band, white cloth with blue waves"""
    SK=0xa24e27;B=0x3a48a8;SB=0x5a68b6;W=0xf0d8ca;DB=0x3a3680
    s=lady(SK)
    c=s.hc;s.hairset(s.hd(0,.02,.12),s.hd(0,-.32,.19));hp_=s.hairp(0x221a22,hi=1.8,spec=.30);s.scalp(rows=14,off=.010,paint=s.hairp(0x1e171e,rows=14,hi=1.6))
    # hair drawn up under the band, then a mass of curls behind
    bal=s.locp(0x221a22);rs=np.random.RandomState(4);W_=s.hairw()
    def curl_(b,d,l,r,i,k="crl",W=None): d=norm(d);e=norm(np.cross(d,V(0,0,1)));f=np.cross(d,e);ph=rs.rand()*6.28;p=[b+d*l*t+(e*math.cos(ph+t*9.)+f*math.sin(ph+t*9.))*r*.95*min(1,t*3) for t in np.linspace(0,1,8)];s.clump([s.free(v) for v in p] if b[1]<c[1]+.05 else p,r,bal,W_ if W is None else W,9,7,.92,key=k,i=i,m=6,prof=([0,.12,.5,.88,1],[.65,1.05,1.12,.95,.35]))
    n=0
    Y_=[.10,.02,-.10,-.22,-.34,-.46,-.56];R_=[.110,.150,.185,.205,.205,.180,.120] # the cloud: a dark mass, then curls all over it
    s.tube([c+V(0,y,.075+.075*k) for y,k in zip(Y_,(0,.5,.9,1.1,1.2,1.2,1.2))],np.array(R_)*.80,s.hairp(0x1c151b,rows=6),W_,12,flat=.45,up=(0,0,1),name='hairmass',caps=(.4,.5))
    for j in range(74):
        t=(j+.5)/74;y=lerp(.085,-.52,t**.92);a=np.pi+(((j*.7548777)%1)-.5)*3.9;r_=I2(np.array([y]),Y_[::-1],R_[::-1])[0];b=c+V(math.sin(a)*r_*.98,y,.060+.05*min(1,-y*2.5 if y<0 else 0)-math.cos(a)*r_*.62);curl_(b,V(math.sin(a)*.35,-1.,-math.cos(a)*.22),.125,.0320,j)
    for j in range(30): a=j*2.39996;k=math.sqrt((j+.5)/30);curl_(s.hd(math.sin(a)*k*.082,.150+.060*(1-k*k),.050+math.cos(a)*k*.074),V(math.sin(a)*k*1.4,.55-k*.9,math.cos(a)*k*1.3+.25),.075,.0300,j,'crt',s.w1(head=1))
    for sg in (1,-1):
        for j,(z,l) in enumerate(((.010,.12),(.046,.16))): curl_(s.hd(sg*.108,-.020-.05*j,z),V(sg*.16,-1,.12),l,.0185,j,'crs')
    bd=lambda q,o:(lambda x,y:mix(mix(o,0x5a78c8,aaw(np.abs(np.abs(y)-.0125)-.0030,q)),0x4a58b8,aaw(np.minimum(np.maximum(np.hypot(x,y+.0015)-.0085,-9),sp2(np.abs(x),y,[(0,.0155/.01),(.0070/.01,.0),(0,-.0085/.01)],.01,12)),q)))((((q['s']/q['Lu']-.5)*q['Lu'])),q['t']-q['Lv']*.5)
    s.band(fab(W,folds=.2,over=bd),.128,.021,.018,.085,thick=.009,bulge=.005,name='headband',nu=34)
    hoops(s,.027,.0052);s.bust();s.arms();s.mitts();s.handwrap(CR,.560,.655,.62,off=.011);bracer(s,0x453848,.650,.700,tw=.003,off=.010);s.handwrap(CR,.695,.735,.62,off=.012)
    # ---- wide white trousers, waves breaking at the hem
    bw=big_waves(W,B)
    def tr(q): P=q['P'];a=legang(P);y=P[:,1];x=a*.150;o=fill(len(y),W);o=mix(o,0x8a84a8,aaw(np.maximum(np.abs(a+.80)-.24,.62-y),q)*.75);b,w=sea(x,y-.445,.070,.052,.165,.30);return mix(mix(o,B,aaw(b,q)),W,aaw(w,q))
    legs(s,tr,loose=1.62,strap=0x453f86,sole=0x2a2230,cuff=B,band=DB,seed=4)
    # ---- jacket: crossed, blue lapels, big sleeves with waves
    def cr(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;d=np.abs((x+.008)-(y-1.470)*.50)-.022;e=np.abs((x-.008)+(y-1.470)*.50)-.022;o=mix(o,B,aaw(np.maximum(e,1.455-y),q)*f);o=mix(o,B,aaw(np.maximum(d,1.34-y),q)*f);b=np.maximum(np.abs(np.abs(x)-.090)-.030,np.abs(y-1.485+.16*(np.abs(x)-.09))-.028);return mix(mix(o,W,aaw(np.maximum(np.abs(np.abs((x+.008)-(y-1.470)*.50)-.0015)-.0022,1.34-y),q)*f),B,aaw(b,q)*f*(np.abs((x+.008)-(y-1.470)*.50)>.022))
    s.top(fab(W,folds=.9,seed=3,over=cr),1.24,lambda a:1.765-.125*np.exp(-(a/.17)**2),None,.014,nu=42,nv=13,inner=False,sdf=s.Us,name='robe');s.collar(fab(B,folds=.5,trim=W,tw=.004),fab(mul(B,.6)),h=.038,r=.090,open_=.44,flare=.012,y=1.770)
    def sl(q,o): x=q['x'];y=q['t'];L=q['Lv'];b,w=sea(x,L-y-.010,.056,.036,.150,.1);b2,w2=sea(x,L-y-.330,.044,.020,.120,.6);b2=np.maximum(b2,.300-(L-y));return mix(mix(mix(mix(o,B,aaw(b,q)),W,aaw(w,q)),B,aaw(b2,q)),W,aaw(np.maximum(w2,.300-(L-y)),q))
    s.bigsleeve(fab(W,trim=B,tw=.013,folds=.9,seed=5,ends=True,dirs=(.9,.3),over=sl),-.045,.545,.080,.112,2.2,.74,lining=fab(B,folds=.9,trim=mul(B,1.3),tw=.008),nu=26,nv=12,point=.14,fold=.012)
    # ---- wide pale-blue sash, blue skirts of the jacket
    lin=fab(DB,folds=.7)
    s.skirt(fab(B,trim=0x6a78c8,tw=.006,folds=1.1,seed=7),1.250,lambda a:.985+.035*np.cos(a*3),-1.85,-.05,.36,.030,.014,7,nu=18,nv=7,lining=lin);s.skirt(fab(W,trim=mul(W,.86),tw=.004,folds=1.2,seed=9),1.246,lambda a:.760+.03*np.cos(a*2),.10,2*np.pi-1.85,.34,.022,.020,8,nu=30,nv=8,lining=fab(0xb8b0cc,folds=.8))
    s.obi(fab(SB,folds=1.2,fs=.55,dirs=(1.,.12)),1.315,.056,.020,thick=.012);s.obi(fab(mul(SB,.88),folds=.5,trim=0x8a96d0,tw=.004),1.318,.016,.034,thick=.008);s.panel(fab(DB,folds=.8),-.30,.034,1.262,.900,.046,.05,.0,lining=lin)
    s.pouch(1.12,1.055,.066,.080,.040,0x4e3b3c,out=.092,W=s.w1(hips=.5,legA=.5))
    return s
def kwame():
    """KWAME, pulse of the pan: thick upright locs, a red waistcoat edged in gold over a bare chest, black trousers with a red band"""
    SK=0x93411b;R0=0xc6121e;BK=0x352a31;W=0xf2dccc;Y=0xe8a02a
    s=man(SK,beard=(stubble(.45),),sw=.234,bulk=1.04,arm=1.20)
    s.hairset(s.hd(0,.05,.08),s.hd(0,-.06,.18));s.scalp(rows=12,off=.010,paint=s.hairp(0x221a20,rows=12,hi=1.4));lp=s.locp(0x261d24);s.locs(66,.165,.0200,lp,(0,.06,.0),.30,.16,.12,.60,21,.22,.06,None,True,0,0,8,7,m=6,tip=.92);hoops(s,.022,.0052)
    s.bust();s.arms();s.mitts();s.ring(fab(0xf4e4dc,trim=mul(0xf4e4dc,.86),tw=.004,folds=.5,ends=True),.500,.640,.0145,.010,n=5,flare=.012,name='cuff');s.ring(fab(0x7a2430,folds=.4),.632,.665,.0105,.007,name='cuff2')
    def tr(q): P=q['P'];a=legang(P);y=P[:,1];return mix(fill(len(y),BK),R0,aaw(np.abs(y-.640-.055*np.sin(a-.5))-.030,q))
    legs(s,tr,loose=1.46,strap=0x3a2e38,cuff=0x2c2228,band=0x2c2228,seed=4,w0=.29)
    # ---- waistcoat
    lin=fab(0x7a1a24,folds=.6)
    def vs(q,o): P=q['P'];d=q['e'];return mix(mix(o,Y,aaw(np.abs(d-.026)-.0050,q)),BK,aaw(np.abs(d-.016)-.0060,q))
    s.top(fab(R0,trim=Y,tw=.010,folds=1.,seed=6),1.235,1.765,lambda h:.46+1.3*np.maximum(0,h-1.60)-.06*ss(1.45,1.27,h),.024,nu=42,nv=13,thick=.013,fold=.005,lining=lin,name='vest')
    for sg in (1,-1): s.strip([(sg*(.56+1.3*max(0,h-1.60)),h) for h in (1.25,1.35,1.46,1.58,1.66,1.735)],.0125,fab(BK if sg>0 else R0,trim=Y,tw=.004,folds=.3),.036,.007,n=14)
    s.collar(fab(R0,trim=Y,tw=.013,folds=.5),fab(Y,folds=.5),h=.090,r=.092,open_=.52,flare=.040,y=1.755,thick=.010)
    s.sleeve(fab(R0,trim=Y,tw=.013,folds=.7,ends=True),-.066,.070,None,((-.07,.0,.07),(.010,.018,.044)),fold=.2,nu=20,nv=6,name='shouldercap')
    # ---- waist
    s.obi(fab(BK,folds=1.,fs=.5),1.268,.026,.018,thick=.011);s.belt(fab(0xe8d2bf,folds=.6,trim=mul(0xe8d2bf,.8),tw=.003),1.238,.017,.040,mat='cloth')
    def fr(q,o): # black, a white slant, red, triangles at the hem
        x,y=q['x'],q['Lv']-q['t'];o=fill(len(x),R0);o=mix(o,W,aaw(-(x+.004-(y-.10)*.10),q));o=mix(o,BK,aaw(-(x-.020-(y-.10)*.10),q));h=.085;z=aaw(y-h,q);o=mix(o,W,z);tx=tri(x/.030+.5)
        return mix(o,R0,aaw(np.minimum(np.maximum(np.abs(y-.052)-.022+(1-tx)*.030-.004,-9),np.abs(y-.020)-.004+(1-tx)*.007),q)*z)
    s.panel(fab(R0,trim=Y,tw=.008,folds=.6,seed=3,over=fr),.10,.092,1.232,.660,.056,.10,.0,lining=lin,fringe=(Y,.046),taper=.22)
    s.panel(fab(W,trim=mul(W,.86),tw=.004,folds=.4,over=lambda q,o:mix(o,R0,aaw(np.abs((np.abs(((q['x']/.036)%1)-.5)+np.abs((((q['Lv']-q['t'])/.050)%1)-.5))-.30)*.036-.0050,q))),-.46,.050,1.226,1.010,.058,.05,.03,taper=.1);s.panel(fab(R0,trim=Y,tw=.008,folds=.8),-1.05,.070,1.226,.840,.040,.12,.0,lining=lin,fringe=(Y,.036));s.panel(fab(BK,trim=Y,tw=.008,folds=.8),.92,.070,1.226,.860,.040,.14,.0,lining=lin)
    s.skirt(fab(BK,trim=R0,tw=.010,folds=1.,seed=4),1.226,lambda a:.900,1.45,2*np.pi-1.45,.34,.022,.016,8,nu=20,nv=7,lining=lin)
    s.pouch(1.22,1.110,.056,.076,.036,0x4a3a38,out=.080,W=s.w1(hips=.55,legA=.45))
    return s
def anya():
    """ANYA, the humming bird's claws: a round head of curls, a violet scarf, a cloak of feathers on one shoulder"""
    SK=0x954521;P0=0x7a2f7e;DP=0x4a2452;O=0x4e5a34;LG=0x8a9a50;CRM_=0xecd0ae;RP=0xc09a9e;LE=0x67443a
    s=lady(SK,arm=1.02)
    s.hairset(s.hd(0,.02,.08),s.hd(0,-.05,.15));s.scalp(rows=8,off=.014);cp=s.locp(0x241b20);s.curls(60,.0235,.034,cp,-.05,.52,2,.024,1.15,s.w1(head=1),7,7,m=5);s.curls(26,.0235,.064,cp,.22,.56,6,.03,1.15,s.w1(head=1),7,7,m=4,low=2);hoops(s,.025,.0050)
    s.bust();s.arms();s.mitts(fab(0x4a3230,folds=.4,mat=2,trim=0x7a5a50,tw=.003));bracer(s,0x35252f,.470,.700,trim=0x6a5464,tw=.006,off=.013)
    legs(s,O,loose=1.42,strap=0x4a302e,sole=0x2a1e20,cuff=mul(O,.75),band=0x4a302c,seed=5)
    # ---- cream wrap, violet waist
    def ct(q,o): P=q['P'];f=P[:,2]<0;d=np.abs((P[:,0]+.004)-(P[:,1]-1.50)*.40)-.0016;return mix(o,mul(CRM_,.62),aaw(d,q)*f)
    s.top(fab(CRM_,folds=1.1,fs=.7,seed=3,over=ct),1.36,lambda a:1.755-.150*np.exp(-(a/.17)**2),None,.0125,nu=42,nv=11,inner=False,name='wraptop');lin=fab(DP,folds=.7)
    s.top(fab(DP,folds=1.1,fs=.6,seed=5,dirs=(1.,.15)),1.255,lambda a:1.412-.020*np.exp(-(a/.4)**2),None,.0190,nu=40,nv=6,inner=False,name='corset');s.obi(fab(P0,folds=1.,fs=.5,trim=mul(P0,1.3),tw=.004,dirs=(1.,.1)),1.352,.024,.018,thick=.009)
    s.ropebelt(RP,1.272,.0135,.034,2,dy=.026);p=s.rim(.30,1.262,.058);s.knot(p,V(math.sin(.3),0,-math.cos(.3)),.0125,RP,s.hipw(1.26),1.25)
    s.panel(fab(P0,trim=0xd8a8c0,tw=.011,folds=.7,seed=3,over=on_(bird_,0xf0dccb,0,.115,.062)),-.10,.092,1.240,.590,.050,.12,.0,lining=lin,taper=.20)
    for a0,a1,sd in ((.34,1.75,3),(-1.75,-.55,5)): s.skirt(fab(LG,trim=0xb8c070,tw=.008,folds=1.,seed=sd),1.246,lambda a,m=(a0+a1)/2:1.060-.170*np.clip(1-np.abs(a-m*1.05)/.62,0,1),a0,a1,.44,.024,.010,6,nu=14,nv=7,lining=fab(mul(O,.8)),name='flap%d'%sd)
    thighbag(s,1,.930,LE,w=.064,h=.074,d=.036,a=.85)
    # ---- feathers on the right shoulder, long ones down the back
    def fp(a,b): return lambda q:dict(rgb=mix(mix(lerpc(q,a,b,ss(.15,.95,q['v'])),mul(b,1.25),(np.abs(np.abs(q['u']-.5)-.5)<.10)*.45),mul(a,.55),np.abs(q['u']-.5)<.05),spec=.15)
    GR=fp(0x3f7a3c,0x8ab84a);YL=fp(0x9ab84a,0xf0d070);PU=fp(0x6a2a78,0xa84a9a);PD=fp(0x55246a,0x8a3a8c);CW=s.capew(1.64,1.0,lift=.55,t1=.12,r0=.27,r1=.10)
    B_=lambda t,h,o:s.tor(np.array([t]),np.array([h]),o,lambda P:s.Ut(P,.12,.08))[0][0]
    for row,(h,o,l,w,pt,m,lo,hi,dn) in enumerate(((1.56,.050,.78,.058,PD,12,1.15,3.55,-1.),(1.60,.060,.60,.056,PU,12,1.05,3.45,-1.),(1.63,.062,.25,.046,YL,10,.95,3.35,-.8),(1.675,.060,.20,.046,GR,10,.85,3.25,-.72),(1.720,.052,.15,.042,GR,9,.78,3.10,-.6))):
        for j in range(m):
            t=lo+(hi-lo)*(j+.5*(row%2)*.6)/(m-1);b=B_(t,h,o);d=norm(V(math.sin(t)*(.60 if row>1 else .62),dn,-math.cos(t)*(.55 if row>1 else .26)));L=l*(1.0-(.32*abs((j/(m-1))-.42) if row<2 else .10*(j%2)));mid=b+d*L*.5+norm(V(math.sin(t),0,-math.cos(t)))*.035*(L/.3);s.leaf(b,b+d*L+norm(V(math.sin(t),0,-math.cos(t)))*(.02+.10*(row<2)),w*(1.35 if row<2 and t<2.3 else 1),pt,CW,n=norm(V(math.sin(t)*.30,.22,-1.) if t<2.3 else V(math.sin(t)*.5,.2,-math.cos(t))),nu=2,nv=5,bend=.05,cup=.12,key='fe%d%d'%(row,t<2.3),i=0,m=1,shape=(.55,.95,1.,.80,.05),low=2)
    for j in range(5): t=-.95-.30*j;b=B_(t,1.70,.050);d=norm(V(math.sin(t)*.7,-.6,-math.cos(t)*.6));s.leaf(b,b+d*.13,.034,(GR,YL)[j%2],CW,n=norm(V(math.sin(t),.35,-math.cos(t))),nu=2,nv=4,bend=.12,cup=.2,key='fl%d'%(j%2),i=0,m=1,shape=(.55,.95,1.,.80,.05),low=2)
    s.scarf(fab(P0,folds=1.4,fs=.55,seed=4),.138,.056,1.772,2,.052);s.scarf(fab(P0,folds=1.4,fs=.55,seed=6),.112,.046,1.818,1,.036);s.panel(fab(P0,folds=1.1,fs=.6,seed=8),2.6,.070,1.76,1.42,-.010,.10,.02,W=s.w1(chest=1),taper=.2)
    return s
def lucien():
    """LUCIEN, the moon on the road: silver braids tied back, a violet waistcoat with broad shoulders, a crescent on a black staff"""
    SK=0x803f20;V0=0x4c3570;V1=0x7a52ae;ED=0xc8a6c4;TR=0x3c3150;RP=0xe0c4a2;HR=0xa49a9e
    s=man(SK,iris=0x8a4a16,browc=0x2a2024,beard=(trimmed(.95),),sw=.238,bulk=1.03,arm=1.18)
    s.haircol=None;KN=s.hd(.012,.070,.110);s.hairset(KN,KN+V(.03,-.34,.12));lp=s.locp(HR);s.crown((.0,.090,.100),13,s.hairp(HR,rows=13,hi=1.35),.014,.012)
    br=s.locp(HR)
    for j,(x,z,l,yy) in enumerate(((.050,.110,.42,.10),(.075,.095,.36,.06),(.030,.130,.46,.06),(-.010,.130,.44,.09),(.090,.070,.30,.11),(-.045,.115,.36,.05),(.055,.130,.50,.02),(.010,.120,.40,.13))): b=s.hd(x,yy,z);p=[s.free(v) for v in (b,b+V(.055+x*.4,.012,.060),b+V(.115+x*.6,-l*.32,.090),b+V(.140+x*.7,-l*.72,.085),b+V(.150+x*.7,-l,.070))];s.shared('sbr',j,4,lambda **c:s.lock(p,.0265,br,s.hairw(),8,11,tip=.62,dens=.8,**c));s.shared('nc',0,1,lambda **c:s._cuff(p,.90,.0215,gold(.002),s.hairw(),l=.034,**c)) if j%2==0 else None
    for j,(x,y,z) in enumerate(((.020,.168,.010),(-.034,.160,.0),(.0,.176,.050),(.048,.150,.030),(-.060,.146,.040))): s.clump([s.hd(x,y-.012,z-.05),s.hd(x*1.1,y+.012,z-.01),s.hd(x*1.1,y+.004,z+.045),s.hd(x*.9,y-.03,z+.085)],.0240,br,s.w1(head=1),7,7,.8,key='top',i=j,m=3,prof=([0,.2,.6,1],[.7,1.05,1.05,.7]))
    hoops(s,.020,.0050);s.throat(1.62)
    s.bust();s.arms();s.mitts(fab(0x2f2a42,folds=.4,mat=2,trim=0x5a5474,tw=.004));bracer(s,0x3a3150,.470,.600,trim=0x6a6288,tw=.005,off=.013);s.handwrap(0xf0d6c4,.590,.700,.62,off=.013)
    s.pants(TR,.350,1.90,seed=4);s.legring(fab(mul(TR,.75),folds=.7,fs=.5),.328,.362,.0175,.010);s.legring(fab(0x2f2744,folds=.7,fs=.6),.200,.330,.0100,.007);s.legwrap(WRAP,.262,.312,.0150,line=.60);s.sandal(0x5a4a8e,0x2a2230)
    # ---- inner shirt crossed, waistcoat with broad wings
    def ins(q,o): P=q['P'];x,y=P[:,0],P[:,1];f=P[:,2]<0;o=mix(o,0xb898d0,aaw(np.abs(np.abs(x)-.010-.62*np.maximum(0,y-1.655))-.0052,q)*f*(y>1.640));o=mix(o,mul(V1,.66),aaw(np.abs(x+.02-(y-1.44)*.9)-.0020,q)*f*(y<1.64));return mix(o,mul(V1,1.22),aaw(np.maximum(np.abs(x-.045-(y-1.44)*.7)-.012,np.abs(y-1.50)-.10),q)*f*.7)
    s.top(fab(V1,folds=1.1,fs=.7,seed=2,over=ins),1.27,lambda a:1.765-.105*np.exp(-(a/.20)**2),None,.0130,nu=42,nv=12,inner=False,name='shirt');lin=fab(mul(V0,.62),folds=.6)
    s.top(fab(V0,trim=ED,tw=.013,folds=1.,seed=6),1.250,1.765,lambda h:.30+1.35*np.maximum(0,h-1.50)-.10*ss(1.42,1.27,h),.026,nu=42,nv=13,thick=.013,fold=.005,lining=lin,name='vest');s.collar(fab(V0,trim=ED,tw=.010,folds=.5),lin,h=.058,r=.094,open_=.60,flare=.022,y=1.758,thick=.010)
    s.sleeve(fab(V0,trim=ED,tw=.013,folds=.7,ends=True),-.066,.092,None,((-.07,.0,.09),(.010,.026,.058)),fold=.2,nu=22,nv=6,name='shouldercap')
    # ---- waist: folded sash, rope with a big knot, tassels
    s.obi(fab(0x3a2f5a,folds=1.1,fs=.55,trim=ED,tw=.007,dirs=(1.,.1)),1.330,.046,.020,thick=.011);s.panel(fab(0x4a3c6a,trim=ED,tw=.008,folds=.4),.02,.072,1.388,1.300,.034,.0,.0,W=s.w1(spine=1))
    s.skirt(fab(TR,trim=mul(TR,1.35),tw=.006,folds=1.1,seed=8),1.262,lambda a:.900+.03*np.cos(a*3),.40,2*np.pi-.40,.44,.022,.016,8,nu=36,nv=8,lining=lin);s.skirt(fab(V0,trim=ED,tw=.012,folds=1.,seed=9),1.268,lambda a:1.045+.02*np.cos(a*3),.34,1.95,.46,.038,.012,7,nu=16,nv=6,lining=lin,name='hipflap');s.skirt(fab(V0,trim=ED,tw=.012,folds=1.,seed=10),1.268,lambda a:.915+.05*ss(-1.,-1.7,a),-1.80,-.62,.42,.038,.012,7,nu=14,nv=7,lining=lin,name='hipflap2')
    s.panel(fab(V0,trim=ED,tw=.012,folds=.7,seed=3,over=on_(moon_,0xf2d8c0,.0,.155,.070)),-.12,.098,1.262,.560,.056,.12,.0,lining=lin,taper=.26)
    ropeknot(s,RP,-.10,1.262,.0155,.054,2,((.150,.17),(.070,.12)),2.0);q=s.rim(-.12,1.190,.112);s.tassel(q,0xe8a838,s.w1(cordA=1),.075,.017,cap=0xf2c052)
    return s
CAST=dict(imani=imani,celeste=celeste,kwame=kwame,anya=anya,lucien=lucien)
