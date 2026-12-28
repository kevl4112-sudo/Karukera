"""Weapons and tools of the cast. Each object is modelled around its own origin, points along -z with y up (the frame art/arsenal.js
moves it in), and hangs on one of the four spare bones gear0..gear3 of the fighter who carries it."""
from extras import *
AWAY=12.  # while the atlas is painted every object stands far from the body, so neither shades the other
def grain(base,line=None,sc=1.,over=None):
    line=line or mul(base,.62)
    def f(q):
        y=q['s'];z=q['t'];o=fill(len(y),base)*(1+.10*np.sin(z*9+2*np.sin(y*60)))[:,None];d=np.abs(((y+.006*np.sin(z*11*sc)+.003*np.sin(z*29))/.021)%1-.5)*.021-.0010*(1+np.sin(z*17+np.floor((y)/.021)*2.1));o=mix(o,line,aaw(d,q)*.8);o=mix(o,np.clip(C(base)*1.35,0,1),(np.abs(q['u']-.35)<.05)*.35)
        if over: o=over(q,o)
        return dict(rgb=o,mat=np.full(len(y),2),spec=.35)
    return f
def wound(col,line=None,pitch=.022,slant=1.): # a grip wrapped with cord or leather
    line=line or mul(col,.45)
    def f(q): d=((q['t']+q['u']*pitch*slant)/pitch)%1;o=fill(len(d),col)*(1.12-.35*np.abs(d-.45))[:,None];return dict(rgb=mix(o,line,aaw(np.abs(d-.5)*pitch*-1+pitch*.44,q)),mat=np.full(len(d),2),spec=.25)
    return f
def lamp(a,b,k=.62): return lambda q:dict(rgb=lerpc(q,mul(a,k),mul(b,k),q['v']),mat=np.full(len(q['v']),5),ink=.6)
class Gear:
    def gear(s,name,build,copies=1):
        """model an object on the next free bone; copies share its geometry's texture"""
        k=len(s.meta.setdefault('gear',[]));n0,c0=len(s.parts),len(s.charts);build(s,s.w1(**{'gear%d'%k:1}));new=s.parts[n0:]
        for c in s.charts[c0:]: c['P']=c['P']+V(AWAY*(k+1),0,0)
        for p in new: p['P']=p['P']+V(AWAY*(k+1),0,0);p['off']=AWAY*(k+1)
        s.meta['gear'].append(name)
        for j in range(1,copies):
            for p in new: W=np.zeros_like(p['W']);W[:,IX['gear%d'%(k+j)]]=1;s.parts.append(dict(p,W=W))
            s.meta['gear'].append(name)
        assert len(s.meta['gear'])<=4;return s
    def turned(s,prof,paint,W,nu=10,mat='metal',at=(0,0,0),ax=(0,0,-1),**k): # a lathe along an axis: (distance, radius)
        ax=norm(np.array(ax,float));return s.tube([np.array(at,float)+ax*z for z,r in prof],[r for z,r in prof],paint,W,nu,mat,up=k.pop('up',(0,1,0) if abs(ax[1])<.9 else (0,0,-1)),**k)
    def edge(s,Z,top,bot,th,paint,honed,W,bev=.34,low=3,name='blade'):
        """a flat blade along -z: two faces, two honed bevels, a spine"""
        Z=np.asarray(Z,float);t=np.array([top(z) for z in Z]);b=np.array([bot(z) for z in Z]);m=b+(t-b)*bev;x=th/2;tp=ss(0,.10,np.abs(Z-Z[-1]))*.8+.2;G=lambda xs,ys:np.stack([np.stack([xx*tp,yy,-Z],1) for xx,yy in zip(xs,ys)],1)
        for A,B_,p,nm in (((x,x),(m,t),paint,'face'),((0*x,x),(b,m),honed,'bevel')):
            a=s.surf(G(A,B_),p,W,np.zeros((len(Z),2,3))+V(1,0,0),'metal',name=name+nm,low=low,dens=.9);s.surf(G([-q for q in A],B_),None,W,np.zeros((len(Z),2,3))+V(-1,0,0),'metal',name=name+nm,low=low,cid=a['cid'],uv=a['uv'])
        s.surf(G((-x,x),(t,t)),honed,W,np.zeros((len(Z),2,3))+V(0,1,0),'metal',name=name+'spine',low=low,dens=.5);return s
    def hoop(s,C_,r,paint,W,nu=6,n=28,mat='metal',shape=None,up=(0,0,1),**k): # a closed ring through C_(angle)
        P=np.array([C_(a) for a in np.linspace(0,2*np.pi,n+1)]);P[-1]=P[0];rr=r if np.ndim(r)==0 else np.array(r);c=P[:-1].mean(0);T=norm(np.gradient(P,axis=0));T[0]=T[-1]=norm(P[1]-P[-2]);u=norm(np.array(up,float));E1=norm(np.cross(T,u));E2=np.cross(T,E1);a=np.linspace(0,2*np.pi,nu+1);sh=(lambda v,b:1) if shape is None else shape;R=np.broadcast_to(rr,(n+1,))[:,None]*sh(np.linspace(0,1,n+1)[:,None],a[None])*np.ones((n+1,nu+1));fl=k.pop('flat',1.);Q=P[:,None]+E1[:,None]*(np.cos(a)[None]*R)[...,None]+E2[:,None]*(np.sin(a)[None]*R*fl)[...,None];Q[:,-1]=Q[:,0];Q[-1]=Q[0];return s.surf(Q,paint,W,Q-P[:,None],mat,wrap=True,**k)
box=lambda n:(lambda v,b:1/(np.abs(np.cos(b))**n+np.abs(np.sin(b))**n)**(1/n))   # a rounded square section
GO=0xe2ae3a;gd=lambda bw=.003,**k:steel(GO,0xffe9a8,bw,wear=0,**k);SI=lambda bw=.004,**k:steel(0xb4bac8,0xffffff,bw,wear=.3,**k)
# ------------------------------------------------------------------ the objects
def hammer(s,W):
    """a six-sided block of grey iron with a golden sun, a dark haft with golden ferrules"""
    IR=0x6d6a72;LI=0x8f8c94;s.turned([(-.74,.034),(-.68,.036),(-.3,.036),(.16,.040)],lambda q:dict(rgb=mix(fill(len(q['v']),0x4a3230),0x2e2024,aaw(np.abs(((q['t']+q['u']*.05)/.055)%1-.5)*.055-.0030,q)),mat=np.full(len(q['v']),2),spec=.3),W,10,dens=.5,name='haft')
    for a,b,r in ((-.82,-.68,.050),(-.06,.14,.052)): s.turned([(a,r*.4),(a+.012,r*.96),(a+.045,r*1.08),(a+.055,r*.90),(b-.050,r*.90),(b-.040,r*1.08),(b-.010,r*.98),(b,r*.6)],gd(.002),W,12,name='ferrule')
    hx=lambda v,b:1/np.maximum(np.maximum(np.abs(np.cos(b)),np.abs(np.cos(b+np.pi/3))),np.abs(np.cos(b-np.pi/3)))*.92
    def body(q):
        v=q['v'];x=(v-.5)*.60;u=(q['u']*6+.5)%1-.5;o=fill(len(v),IR);o=mix(o,LI,aaw(.142-np.abs(x)*1.,q)*.9);e=np.minimum(np.abs(np.abs(u)-.5)*.25,1.);o=mix(o,LI,aaw(e-.010,q));o=mix(o,0x47444e,aaw(np.abs(e-.012)-.0022,q));o=mix(o,0x47444e,aaw(np.abs(np.abs(x)-.142)-.0032,q));c=noise(q['P'],16,3);o=mix(o,mul(IR,.84),(np.abs(c)<.02)*.8);return dict(rgb=o,mat=np.full(len(v),3),spec=.3)
    X=[(-.300,.004),(-.298,.200),(-.275,.226),(-.150,.236),(-.135,.226),(.135,.226),(.150,.236),(.275,.226),(.298,.200),(.300,.004)];s.tube([V(x,0,-.36) for x,_ in X],[r for _,r in X],body,W,18,'metal',up=(0,1,0),shape=hx,twist=0,name='hammerhead',dens=.9)
    sun=lambda x,y,r:np.minimum(np.minimum(np.abs(np.hypot(x,y)-.46*r)-.075*r,np.hypot(x,y)-.17*r),np.maximum(np.maximum(.62*r-np.hypot(x,y),np.hypot(x,y)-r),(np.abs(((np.arctan2(y,x)/(2*np.pi)*9)%1)-.5)*2*np.pi/9*np.hypot(x,y)-.24*r*(1.15-np.hypot(x,y)/r)*1.5)))
    for sg in (1,-1):
        s.plaque(V(sg*.304,0,-.36),(sg,0,0),.150,.150,steel(IR,LI,.016,wear=.6,seed=4,art=lambda q,o:mix(o,0xe2a642,aaw(sun(q['x'],q['t']-q['Lv']/2,.105),q))),W,thick=.010,bw=.014,name='strikingface')
        s.plaque(V(0,sg*.214,-.36),(0,sg,0),.128,.118,steel(IR,LI,.006,wear=.4,seed=5,art=lambda q,o:mix(o,0xe2a642,aaw(sun(q['x'],q['t']-q['Lv']/2,.098),q))),W,up=(0,0,-1),thick=.006,bw=.006,name='seal')
def spear(s,W):
    """a black shaft with golden collars, a leaf of bright steel, two blue ribbons"""
    s.turned([(-1.02,.021),(0,.024),(.90,.023)],fab(0x2f2a30,folds=0,mat=2),W,8,dens=.4,name='shaft')
    for a,b,r in ((-1.12,-.98,.034),(-.36,-.27,.033),(.24,.33,.033),(.80,.90,.036)): s.turned([(a,r*.5),(a+.008,r),(a+.026,r*1.16),(a+.034,r*.92),(b-.034,r*.92),(b-.026,r*1.16),(b-.008,r),(b,r*.6)],gd(.002),W,10,name='collar',low=2)
    bl=lambda q:dict(rgb=mix(fill(len(q['v']),0xd6d4de),0xa9a7b6,((q['u']*2%1)>.5)*1.),mat=np.full(len(q['v']),3),spec=.5)
    s.tube([V(0,0,-z) for z in (.90,.93,.96,1.045,1.055,1.24,1.44)],[.020,.030,.036,.088,.088,.046,.001],bl,W,8,'metal',up=(1,0,0),flat=.40,shape=lambda v,b:1/(np.abs(np.cos(b))+np.abs(np.sin(b))),name='spearhead')
    bl2=fab(0x3a55b4,folds=1.,fs=.5);s.turned([(.735,.026),(.745,.040),(.775,.043),(.795,.038),(.805,.026)],bl2,W,9,mat='cloth',name='ribbonknot',low=2)
    for i,(x,l,z) in enumerate(((.055,.34,.03),(.095,.27,-.02))):
        v=np.linspace(0,1,8)[:,None];U=np.linspace(-1,1,4);G=np.stack([U*.0+.026+x*np.sin(v*1.9)*1.,U*(.022+.030*v),-.770+l*v+0*U+.02*np.abs(U)*v],-1);s.sheet(G,.004,bl2,W,np.zeros(G.shape)+V(1,0,0),name='ribbon',inner=False)
def coralstaff(s,W):
    """a long rod of red coral that ends in a square spiral"""
    CO=0xd6493c;LT=0xec7a62;s.turned([(-1.10,.012),(-1.08,.030),(-.6,.031),(0,.032),(.88,.034)],lambda q:dict(rgb=mix(mix(fill(len(q['v']),CO),LT,(np.abs(q['u']-.30)<.10)*.8),mul(CO,.80),(np.abs(q['u']-.75)<.14)*.8),mat=np.full(len(q['v']),2),spec=.4),W,9,dens=.45,name='coralshaft',mat='leather')
    for a in (-1.02,-.80,-.42,-.12,.36,.72): s.turned([(a,.032),(a+.004,.042),(a+.036,.042),(a+.040,.032)],wound(0xe8cca6,0x9a7a5a,.014),W,9,mat='leather',name='binding',low=2)
    TQ=0x3f8f92;s.turned([(.78,.034),(.79,.050),(.83,.052),(.845,.036)],fab(TQ,folds=.8,fs=.4),W,9,mat='cloth',name='cloth',low=2)
    for sg in (1,-1): s.tube([V(sg*.03,0,-.81),V(sg*.075,.01,-.80),V(sg*.080,.0,-.72)],[.016,.020,.010],fab(TQ,folds=.6,fs=.4),W,6,flat=.5,name='clothend',low=2)
    # the square spiral
    pts=[(0,-.86),(.02,-.94),(.115,-1.02),(.138,-1.135),(.080,-1.235),(-.058,-1.25),(-.132,-1.170),(-.120,-1.075),(-.040,-1.030),(.036,-1.075),(.036,-1.140),(-.018,-1.168),(-.046,-1.130)];C_=[V(-x,0,z) for x,z in pts];c=[];
    for a,b in zip(C_[:-1],C_[1:]): c+=[a+(b-a)*t for t in (.10,.5,.90)]
    r=np.interp(np.linspace(0,1,len(c)),[0,.12,.45,.8,1],[.040,.044,.046,.038,.024]);s.tube(np.array(c),r,lambda q:dict(rgb=mix(mix(fill(len(q['v']),CO),LT,(np.abs(((q['u']*4+.5)%1)-.5)*.3<.02)*1.),mul(CO,.78),((q['u']*4)%2<1)*.7),mat=np.full(len(q['v']),2),spec=.4),W,8,'leather',up=(0,1,0),shape=lambda v,b:1/np.maximum(np.abs(np.cos(b)),np.abs(np.sin(b)))*.80,twist=0,name='crook',dens=.8,caps=(0,.5))
def bamboo(s,W):
    """a plain bamboo cane with strips of cloth wound around it"""
    BA=0xa88a44;N_=[-.86,-.52,-.18,.16,.50,.84];z=[-1.10]+sorted([n+d for n in N_ for d in (-.012,0,.012)])+[1.10];r=[.033]+[.033,.039,.033]*6+[.032]
    def bp(q): zz=np.interp(q['v'],[0,1],[z[0],z[-1]]);d=np.min([np.abs(zz-n) for n in N_],0);o=fill(len(zz),BA);o=mix(o,0x7e8a3c,(np.abs(q['u']-.72)<.16)*.55);o=mix(o,0xc8ac62,(np.abs(q['u']-.28)<.09)*.8);return dict(rgb=mix(o,0x5e4a26,aaw(d-.0045,q)),mat=np.full(len(zz),2),spec=.3)
    s.tube([V(0,0,-x) for x in z],r,bp,W,9,'leather',up=(0,1,0),dens=.5,name='cane',caps=(.3,.3))
    for a,l in ((-1.02,.05),(-.74,.04),(-.40,.16),(.02,.22),(.62,.10),(.93,.13)): s.turned([(a,.034),(a+.008,.044),(a+l-.008,.044),(a+l,.034)],wound(0xead6ba,0xa88a6a,.030),W,9,mat='leather',dens=.6,name='binding',low=2)
def crescentstaff(s,W):
    """a black staff bound with gold, a golden crescent, a violet ribbon"""
    s.turned([(-1.10,.010),(-1.08,.030),(0,.031),(.86,.030)],fab(0x38303c,folds=0,mat=2),W,9,dens=.4,name='shaft')
    for a,l in ((-1.04,.05),(-.46,.0),(.30,.04),(.40,.0)): 
        if l: s.turned([(a,.031),(a+.006,.043),(a+l-.006,.043),(a+l,.031)],gd(.002),W,9,name='collar',low=2)
    for a,l in ((-.66,.22),(.62,.10),(.78,.09)): s.turned([(a,.032),(a+.008,.043),(a+l-.008,.043),(a+l,.032)],wound(0xead6c2,0xa8927e,.028),W,9,mat='leather',name='binding',low=2)
    s.turned([(.84,.030),(.86,.046),(.90,.050),(.93,.030)],gd(.002),W,10,name='head');s.dome(V(.050,-.02,-.80),(1,-.2,0),.026,.022,gd(.001),W,nu=8);s.dome(V(-.050,-.02,-.80),(-1,-.2,0),.022,.018,gd(.001),W,nu=8)
    a=np.linspace(-2.30,2.30,27);R=.172;c=V(0,0,-1.095);w=.070*np.sin(np.linspace(0,np.pi,27))**.70+.0012;yw=-.62;C_=np.array([c+V(math.sin(x+yw)*R,0,math.cos(x+yw)*R) for x in a])
    mp=lambda q:dict(rgb=mix(mix(fill(len(q['v']),0xe2a642),0xf6d27a,(np.abs((q['u']*2)%1-.72)<.13)*1.),mul(0xe2a642,.72),(np.abs((q['u']*2)%1-.22)<.16)*.8),mat=np.full(len(q['v']),3),spec=.5)
    T=norm(np.gradient(C_,axis=0));E1=np.cross(T,V(0,1,0));u=np.linspace(0,2*np.pi,9);RR=w[:,None]/(np.abs(np.cos(u))+np.abs(np.sin(u)))[None]**.6;P=C_[:,None]+E1[:,None]*(np.cos(u)[None]*RR)[...,None]+V(0,1,0)*(np.sin(u)[None]*RR*.34)[...,None];P[:,-1]=P[:,0];s.surf(P,mp,W,P-C_[:,None],'metal',wrap=True,name='crescent')
    vi=fab(0x6a3f98,folds=1.,fs=.5);s.turned([(.74,.030),(.75,.044),(.775,.044),(.785,.030)],vi,W,9,mat='cloth',name='ribbonknot',low=2)
    for l,x in ((.46,.13),(.34,.09)): v=np.linspace(0,1,9)[:,None];U=np.linspace(-1,1,4);G=np.stack([-(.030+x*np.sin(v*2.4))+0*U,U*(.022+.012*v),-.765+l*v+0*U],-1);s.sheet(G,.004,vi,W,np.zeros(G.shape)+V(-1,0,0),name='ribbon',inner=False)
def bow(s,W):
    """a tall yellow bow with black lightning; its string is an object of its own, because it is drawn while the archer waits"""
    N=0x2b2730;Y=0xf2bc10;L=[(.0,.0),(.10,-.012),(.22,-.050),(.40,-.105),(.58,-.110),(.74,-.040),(.86,.060),(.95,.110),(1.0,.080)];r=[.026,.030,.040,.044,.040,.032,.024,.017,.007]
    def lp(q): t=q['t'];y=(q['u']*2)%1-.5;o=fill(len(t),Y);zz=lambda c,a,w:aaw(np.abs(t-c-a*(tri(y*2+.5)-.5)-.06*y)-w,q);o=mix(o,N,zz(.30,.10,.036));o=mix(o,N,zz(.52,-.10,.040));o=mix(o,N,zz(.74,.08,.030));o=mix(o,N,aaw(t-.120,q));o=mix(o,N,aaw(.93-t,q));return dict(rgb=o,mat=np.full(len(t),2),spec=.4)
    for sg in (1,-1): c=curve([V(0,sg*y,z) for y,z in L],18);rr=np.interp(np.linspace(0,1,19),np.linspace(0,1,9),r);a=s.tube(c,rr,lp,W,8,'leather',up=(1,0,0),flat=.55,name='limb',dens=.75,cid=None if sg>0 else a['cid'],uv=None if sg>0 else a['uv'])
    s.turned([(-.115,.030),(-.105,.038),(0,.034),(.105,.038),(.115,.030)],wound(0x6a4632,0x3a2620,.024),W,9,mat='leather',ax=(0,1,0),at=(0,0,.0),name='grip')
def bowstring(s,W):
    """the string pulled back to the cheek, and the arrow on it"""
    b=V(0,.0,.54);st=lambda q:dict(rgb=fill(len(q['v']),0xf0d878),mat=np.full(len(q['v']),1))
    for sg in (1,-1): s.tube([V(0,sg*.99,.085),(V(0,sg*.99,.085)+b)/2,b],[.0055,.0055,.0055],st,W,5,up=(1,0,0),name='string',low=2,dens=.4)
    s.turned([(-.56,.010),(.62,.010)],fab(0x4a4474,folds=0,mat=2),W,6,name='arrowshaft',dens=.4);s.tube([V(0,0,-z) for z in (.60,.635,.65,.80)],[.012,.046,.044,.001],SI(.002),W,4,'metal',up=(1,0,0),flat=.35,name='arrowhead',low=2)
    for i in range(3): a=i*2.09+.5;d=V(math.cos(a),math.sin(a),0);s.surf(np.array([[V(0,0,.38)+d*.008,V(0,0,.44)+d*.052],[V(0,0,.54)+d*.008,V(0,0,.57)+d*.052]]),fab(0xf0e6da,folds=0,trim=0xc2404a,tw=.010),W,np.zeros((2,2,3))+np.cross(d,V(0,0,1)),name='fletch',low=2);s.surf(np.array([[V(0,0,.38)+d*.008,V(0,0,.44)+d*.052],[V(0,0,.54)+d*.008,V(0,0,.57)+d*.052]]),fab(0xf0e6da,folds=0,trim=0xc2404a,tw=.010),W,np.zeros((2,2,3))-np.cross(d,V(0,0,1)),name='fletch',low=2)
def machete(s,W):
    """a broad bush blade, a dark wooden handle"""
    st=lambda q:dict(rgb=mix(fill(len(q['v']),0x8c8b98),0xa7a6b2,(noise(q['P'],9,2)>.25)*.6),mat=np.full(len(q['v']),3),spec=.3);ho=lambda q:dict(rgb=fill(len(q['v']),0xd6d4dc),mat=np.full(len(q['v']),3),spec=.5)
    Z=[.05,.12,.28,.46,.64,.80,.92,1.00,1.055,1.08];top=lambda z:np.interp(z,[.05,.5,.86,.98,1.045,1.08],[.050,.060,.082,.070,.026,-.030]);bot=lambda z:np.interp(z,[.05,.12,.4,.7,.92,1.02,1.08],[-.044,-.056,-.066,-.092,-.108,-.090,-.040]);s.edge(Z,top,bot,.020,st,ho,W,bev=.30)
    s.turned([(-.270,.020),(-.262,.042),(-.215,.045),(-.205,.034),(-.10,.033),(.0,.034),(.040,.030)],wound(0x4a3634,0x2a1e22,.040),W,9,flat=1.25,name='handle',mat='leather');s.turned([(.030,.030),(.034,.052),(.064,.052),(.070,.030)],steel(0x6a4a3a,0x9a7450,.003,mat=2,wear=0),W,9,name='guard',low=2,flat=1.5)
    for z in (-.13,-.05): s.dome(V(.044,0,-z),(1,0,0),.0085,.004,gd(.001),W,nu=6,low=1)
def knife(s,W):
    """a curved dagger, gold at the guard"""
    st=lambda q:dict(rgb=mix(fill(len(q['v']),0xb6b8c8),0xd2d2de,(q['u']>.5)*.6),mat=np.full(len(q['v']),3),spec=.4);ho=lambda q:dict(rgb=fill(len(q['v']),0xeeeaf0),mat=np.full(len(q['v']),3),spec=.5)
    Z=[.03,.08,.16,.26,.36,.46,.54,.60,.64,.655];top=lambda z:np.interp(z,[.03,.2,.4,.52,.6,.655],[.030,.036,.018,-.020,-.066,-.116]);bot=lambda z:np.interp(z,[.03,.08,.2,.4,.52,.6,.655],[-.030,-.038,-.040,-.066,-.100,-.124,-.124]);s.edge(Z,top,bot,.015,st,ho,W,bev=.40)
    s.turned([(-.190,.018),(-.180,.032),(-.15,.034),(-.10,.027),(-.02,.030),(.02,.026)],wound(0x4e3a32,0x2a1e22,.022),W,8,flat=1.25,name='handle',mat='leather');s.turned([(.008,.026),(.013,.046),(.036,.046),(.042,.024)],gd(.002),W,9,name='guard',low=2,flat=1.4);s.turned([(-.215,.008),(-.210,.030),(-.186,.034),(-.176,.022)],gd(.002),W,9,name='pommel',low=2)
def mirror(s,W):
    F=0xc08a38;EL=lambda R,z=0.:lambda a:V(math.sin(a)*R,math.cos(a)*R*1.36,z)
    fr=lambda q:(lambda o:dict(o,rgb=mix(o['rgb'],mul(F,.40),aaw(np.abs(((q['t']/.034+q['u'])%1)-.5)*.034-.0045,q)*(np.abs((q['u']*2)%1-.5)<.33))))(steel(F,0xf0dc98,.0,wear=0,streak=.6)(dict(q,e=q['e']*0+9)));s.hoop(EL(.262),.030,fr,W,8,34,flat=.62,shape=lambda v,b:1+.16*np.cos(v*2*np.pi*20)*(np.cos(b)>0.2 if 0 else 1)*ss(-.2,.6,-np.cos(b)),name='frame');s.hoop(EL(.226),.010,gd(.001),W,5,30,name='inner',low=2)
    def gl(q): # a woman of light looks out of the glass
        r=q['v'];a=q['u']*2*np.pi;x=np.sin(a)*r*.225;y=np.cos(a)*r*.225*1.36;o=lerpc(q,0x2a4ab8,0x16245e,ss(.2,1.,r));o=mix(o,0x5a8af0,(np.abs(np.sin(x*20+y*9+2*np.sin(y*16)))<.10)*.35);X_=np.abs(x);robe=poly_sd(X_,y,[(0,.030),(.014,.028),(.017,.002),(.060,-.022),(.084,-.060),(.094,-.150),(.080,-.232),(0,-.262)]);face_=poly_sd(X_,y,[(0,.098),(.036,.094),(.038,.060),(.024,.030),(0,.018)]);wrap=np.minimum(poly_sd(X_,y,[(0,.176),(.030,.172),(.054,.146),(.056,.112),(.040,.092),(0,.098)]),np.hypot(x-.012,(y-.185))-.024);o=mix(o,0x4a78e8,aaw(np.minimum(np.minimum(robe,face_),wrap)-.012,q)*.45);o=mix(o,0x86b4ff,aaw(robe,q));o=mix(o,0xe4f2ff,aaw(np.maximum(np.abs(X_-.022+.32*(y+.03))-.0035,y+.0),q)*(robe<0));o=mix(o,0xc4deff,aaw(face_,q));o=mix(o,0x6a96f4,aaw(wrap,q));o=mix(o,0xc4deff,aaw(np.abs(y-.118-.5*X_)-.003,q)*(wrap<0));o=mix(o,0x1a2a78,aaw(np.hypot((X_-.017)*.7,(y-.066)*1.9)-.0065,q));o=mix(o,0xf4fbff,aaw(np.hypot(X_-.044,y-.036)-.0065,q));s_=np.abs(x*.8+y*.45-.115)-.013;o=mix(o,0xf4fbff,aaw(s_,q)*.75);return dict(rgb=o*.60,mat=np.full(len(r),5),ink=.3)
    a=np.linspace(0,2*np.pi,29);P=np.array([[V(math.sin(x)*r,math.cos(x)*r*1.36,-.006-.012*(1-(r/.225)**2)) for x in a] for r in (.0008,.08,.16,.225)]);P[:,-1]=P[:,0];f=s.surf(P,gl,W,np.zeros(P.shape)+V(0,0,-1),'glow',wrap=True,name='glass',low=3);Q=P*V(1,1,-1);s.surf(Q,None,W,np.zeros(P.shape)+V(0,0,1),'glow',wrap=True,name='glass',low=3,cid=f['cid'],uv=f['uv'])
    for sg in (1,-1):
        s.dome(V(0,sg*.385,-.004),(0,sg*.2,-1),.040,.026,gd(.002),W,nu=9);s.hoop(lambda x:V(math.sin(x)*.044,sg*.385+math.cos(x)*.044,0),.010,gd(.001),W,6,16,name='crest',low=2)
        for x in (1,-1): s.tube([V(x*.03,sg*.40,0),V(x*.085,sg*.430,0),V(x*.120,sg*.395,0),V(x*.098,sg*.365,0),V(x*.085,sg*.385,0)],[.012,.012,.011,.008,.003],gd(.001),W,5,'metal',up=(0,0,1),name='scroll',low=2)
def sunring(s,W):
    """a round band of gold with pointed rays"""
    Y=0xe6ac3c;a=np.linspace(0,2*np.pi,49);sec=[(.470,-.020),(.480,-.034),(.560,-.034),(.572,-.020),(.572,.020),(.560,.034),(.480,.034),(.470,.020),(.470,-.020)]
    rp=lambda q:dict(rgb=mix(fill(len(q['u']),Y),0xf6cf6a,(((q['u']>.14)&(q['u']<.40))|((q['u']>.64)&(q['u']<.90)))*1.),mat=np.full(len(q['u']),3),spec=.5)
    P=np.array([[V(math.cos(x)*r,y,math.sin(x)*r) for r,y in sec] for x in a]);P[-1]=P[0];P[:,-1]=P[:,0];ct=np.array([[V(math.cos(x)*.52,0,math.sin(x)*.52)]*9 for x in a]);s.surf(P,rp,W,P-ct,'metal',wrap=True,name='sunband',edge=False)
    sp=lambda q:dict(rgb=mix(fill(len(q['u']),0xf0bc4a),mul(Y,.80),(q['s']/q['Lu']>.5)*0.),mat=np.full(len(q['u']),3),spec=.5)
    for i in range(12):
        x=(i+.5)*np.pi/6;l,w=.185,.058;d=V(math.cos(x),0,math.sin(x));t=V(-d[2],0,d[0]);o=d*.560;tip=o+d*l;up=V(0,1,0)
        for j,(p,q_) in enumerate(((t*w,up*w*.55),(up*w*.55,-t*w),(-t*w,-up*w*.55),(-up*w*.55,t*w))): G=np.array([[o+p,o+q_],[tip,tip]]);s.shared('ray%d'%(j%2),0,1,lambda **k:s.surf(G,(lambda q:dict(rgb=fill(len(q['u']),0xf2c052 if j%2==0 else 0xc98a2c),mat=np.full(len(q['u']),3),spec=.4)),W,np.zeros(G.shape)+(p+q_)+d*.2,'metal',name='ray',**k))
def pan(s,W):
    Y=0xc8ced8;pr=[(.002,-.060),(.10,-.050),(.20,-.012),(.285,.055),(.318,.098),(.330,.112),(.345,.118),(.356,.112),(.358,.098),(.350,.090),(.350,-.075),(.356,-.085),(.352,-.098),(.334,-.098)]
    def pp(q):
        o=steel(0xb6bdca,0xffffff,.0,wear=0,streak=1.2)(dict(q,e=q['e']*0+9));c=o['rgb'];P=q['P'];x=P[:,0]-round(float(P[0,0])/AWAY)*AWAY;z=P[:,2];y=P[:,1];r=np.hypot(x,z);a=np.arctan2(x,z);ins=q['v']<.44
        for n_,R,w,o_ in ((7,.228,.052,0),(4,.105,.040,.4)): b=((a+o_)/(2*np.pi)*n_)%1-.5;d=np.hypot(b*2*np.pi/n_*R,(r-R)*.85)-w;c=np.where((ins&(d<0))[:,None],c*(1.10-.25*ss(-.03,0,d))[:,None],c);c=mix(c,0x4a5060,aaw(np.abs(d)-.0024,q)*ins)
        out=(r>.344)&(y<.088);k=((a/(2*np.pi)*20)%1);c=mix(c,0xc02430,(out&(np.abs(y-.008)<.036))*1.);c=mix(c,0xf4eee4,out*aaw(np.abs(np.abs(y-.008)-.036)-.0035,q));c=mix(c,0x1f1b1f,out*(np.abs(k-.5)*2*.075<.040-np.abs(y-.008)*1.1)*1.);return dict(rgb=c,mat=np.where(out&(np.abs(y-.008)<.040),2,3),spec=.4)
    a=np.linspace(0,2*np.pi,29);P=np.array([[V(math.sin(x)*r,y,math.cos(x)*r) for x in a] for r,y in pr]);P[:,-1]=P[:,0];o=np.array([[V(math.sin(x)*(1 if i>5 else -.3 if i<5 else 0),1 if i<8 else (0 if i<11 else -.3),math.cos(x)*(1 if i>5 else -.3 if i<5 else 0)) for x in a] for i in range(len(pr))]);s.surf(P,pp,W,o,'metal',wrap=True,name='pan')
    B=np.array([[V(math.sin(x)*r,y,math.cos(x)*r) for x in a] for r,y in ((.334,-.098),(.332,.085),(.285,.040),(.20,-.028),(.10,-.066),(.002,-.076))]);B[:,-1]=B[:,0];s.surf(B,steel(0x7a8090,0xb8c0cc,.0,wear=0),W,np.zeros(B.shape)+V(0,-1,0)-B*V(.4,0,.4),'metal',wrap=True,name='panunder',low=2,dens=.4)
    for i in range(4): x=i*np.pi/2+.4;s.turned([(-.008,.004),(-.006,.013),(.004,.013),(.010,.004)],SI(.001),W,6,at=V(math.sin(x)*.358,.062,math.cos(x)*.358),ax=(math.sin(x),0,math.cos(x)),name='bolt',low=1)
def mallet(s,W):
    s.turned([(-.085,.010),(-.08,.014),(.10,.012),(.285,.0095)],grain(0xc08a48),W,7,name='stick',dens=.7);s.turned([(-.07,.0145),(-.065,.0165),(.055,.0165),(.06,.0145)],wound(0x1f1b1f,0xc02430,.014),W,7,mat='leather',name='grip',low=2);s.turned([(.270,.010),(.276,.030),(.300,.045),(.330,.050),(.360,.044),(.382,.026),(.388,.004)],lambda q:dict(rgb=mix(fill(len(q['v']),0xd02430),0x7a1018,(np.abs(q['v']-.30)<.05)),spec=.5),W,10,mat='leather',name='bulb')
def fan(s,W):
    """a war fan: dark red paper on golden ribs, a white zigzag edge"""
    nf=12;hn=6;R=.62;u=np.linspace(0,1,nf*2+1);v=[0,.20,.52,.80,.82,1.];A=lambda x:(x-.5)*2*1.16;r=lambda t:.115+(R-.115)*t;P=np.array([[V(math.sin(A(x))*r(t)*(1-.035*(i%2)*(t>.9)),.010*(1 if i%2 else -1)*(.35+t),-math.cos(A(x))*r(t)*(1-.035*(i%2)*(t>.9))) for i,x in enumerate(u)] for t in v])
    def fp(q):
        a=A(q['u']);rr=np.hypot(q['P'][:,0]-round(float(q['P'][0,0])/AWAY)*AWAY,q['P'][:,2]);o=fill(len(a),0x8a3038);k=((q['u']*nf*1.)%1);o=mix(o,0x74262f,(k>.5)*1.);o=mix(o,0x9c4046,(noise(q['P'],18,4)>.45)*.5);e=rr-.500;o=mix(o,0xd8d2dc,aaw(-e,q));o=mix(o,0xb4b0c0,aaw(-e,q)*(k>.5));o=mix(o,0x3a2028,aaw(np.abs(e)-.0035,q));d=np.abs(((q['u']*hn+.5)%1)-.5)/hn*2.32*rr-.0060;o=mix(o,0x5a3422,aaw(d-.003,q)*(rr<.60));return dict(rgb=mix(o,0xe2a642,aaw(d,q)*(rr<.585)),mat=np.full(len(a),1),spec=.2)
    s.sheet(P,.006,fp,W,np.zeros(P.shape)+V(0,1,0),name='fanleaf',fine=False,ldens=1.)
    for i in range(hn+1): a=A(i/hn);d=V(math.sin(a),0,-math.cos(a));s.tube([d*-.020,d*.06,d*.150],[.012,.014,.0065],fab(0x3a2a30,folds=0,mat=2),W,6,'leather',up=(0,1,0),flat=.7,name='rib',low=2)
    for sg in (1,-1): a=A(.5+sg*.5);d=V(math.sin(a),0,-math.cos(a));s.tube([d*.10,d*.34,d*.60],[.0115,.0105,.0080],fab(0x3a2a30,folds=0,mat=2),W,6,'leather',up=(0,1,0),flat=.7,name='guardrib',low=2)
    for sg in (1,-1): s.dome(V(0,sg*.010,0),(0,sg,0),.026,.016,gd(.001),W,nu=8)
def claw(s,W):
    """a plate on the back of the fist and three long blades"""
    pl=steel(0x9c7a52,0xd6b27e,.006,mat=2,wear=0,art=lambda q,o:mix(mix(o,0x6a4c36,aaw(np.abs(q['x'])-.024,q)*(np.abs(q['t']-q['Lv']/2)<.030)),0xe6c890,aaw(np.minimum(np.abs(q['x']-.010),np.abs(q['x']+.010))-.004,q)*(np.abs(q['t']-q['Lv']/2)<.022)))
    for sg in (1,): s.plaque(V(0,.066,-.030),(0,1,0),.056,.066,pl,W,up=(0,0,-1),thick=.020,bw=.006,name='clawplate')
    s.turned([(-.060,.050),(-.052,.060),(-.016,.060),(-.008,.050)],fab(0x6a4c38,folds=0,mat=2),W,10,mat='leather',name='clawstrap',flat=1.0,low=2);bl=lambda q:dict(rgb=mix(fill(len(q['v']),0xd8d6e0),0xa8a6b8,((q['u']*2)%1>.5)*1.),mat=np.full(len(q['v']),3),spec=.5)
    for x in (-.036,0,.036): s.tube([V(x,.070,-.080),V(x*1.05,.074,-.16),V(x*1.25,.074,-.34),V(x*1.45,.062,-.50),V(x*1.55,.044,-.61)],[.0085,.0135,.0125,.0095,.0006],bl,W,4,'metal',up=(0,1,0),flat=.55,name='clawblade',low=2)
def bird(s,W):
    """the little companion: a green humming bird with a pink throat"""
    G=0x4f9a3a;PK=0xc23a78;WH=0xf0e2c8;K=0x2c2630
    def bp(q): v,u=q['v'],q['u'];b=np.cos((u-.25)*2*np.pi);o=fill(len(v),G);o=mix(o,0x7cc04a,(np.sin(v*46+u*12)>.75)*.6);o=mix(o,WH,ss(.10,.30,-b)*(v>.40)*(v<.86));return mix(o,PK,ss(.0,.25,-b)*(v>.16)*(v<.50))
    s.tube([V(0,.085,-.105),V(0,.088,-.085),V(0,.082,-.050),V(0,.060,-.015),V(0,.022,.020),V(0,-.040,.040),V(0,-.095,.050),V(0,-.130,.055)],[.004,.026,.036,.032,.044,.046,.028,.010],bp,W,10,up=(1,0,0),name='birdbody',dens=1.3)
    s.tube([V(0,.084,-.110),V(0,.088,-.17),V(0,.086,-.255)],[.0080,.0055,.0012],fab(0x5a3a5a,folds=0,mat=2),W,5,'leather',up=(1,0,0),name='beak',low=2)
    for sg in (1,-1): s.dome(V(sg*.031,.092,-.068),(sg,.1,-.2),.0085,.006,lambda q:dict(rgb=fill(len(q['v']),K),spec=.9),W,nu=6,low=1)
    fp=featherp(0x5a7a34,0x7a9a44,0x8a6a9a,(.30,.75));tp=featherp(0x2f6a34,0xc23a78,0x9a2a60,(.25,.65))
    for sg in (1,-1):
        for i in range(6): a=-.15+i*.27;b=V(sg*(.030),.052-.006*i,.004+.006*i);d=norm(V(sg*math.cos(a)*.95,.80-.18*i,.25+.12*i));s.feather(b,b+d*(.215-.018*i),.028,fp,W,(0,.2,-1),i,2,key='bw',low=2)
    for i in range(5): x=(i-2)*.018;b=V(x*.6,-.105,.050);s.feather(b,b+V(x*2.4,-.125+.008*abs(i-2),.030),.016,tp,W,(0,.1,-1),i,2,key='bt',low=2)
def nightblade(s,W):
    """the blade of dusk that floats behind Amara"""
    s.tube([V(0,0,-z) for z in (.12,.16,.30,.52,.76,.94,1.0)],[.020,.052,.066,.060,.046,.020,.001],lambda q:dict(rgb=mix(fill(len(q['v']),0x9a8ad0),0xc6bcec,((q['u']*2)%1>.5)*1.),mat=np.full(len(q['v']),3),spec=.5),W,8,'metal',up=(1,0,0),flat=.30,shape=lambda v,b:1/(np.abs(np.cos(b))+np.abs(np.sin(b)))**.9,name='nightblade')
    s.turned([(-.30,.010),(-.28,.022),(.08,.022),(.10,.018)],wound(0x4a3468,0x2a1c40,.026),W,8,mat='leather',name='nightgrip');s.turned([(.09,.020),(.10,.038),(.13,.038),(.14,.020)],gd(.002),W,9,name='nightcollar',low=2)
    for sg in (1,-1): s.tube([V(sg*.02,0,-.12),V(sg*.10,0,-.10),V(sg*.16,0,-.17),V(sg*.15,0,-.24)],[.022,.026,.018,.001],lambda q:dict(rgb=lerpc(q,0x7a5ab8,0xe28a4a,ss(.3,.9,q['v'])),mat=np.full(len(q['v']),3),spec=.4),W,6,'metal',up=(0,1,0),flat=.4,name='nightguard')
CARRY=dict(zaria=[('fan',fan,2)],amara=[('nightblade',nightblade,1)],diego=[('knife',knife,2)],darius=[('hammer',hammer,1)],taneisha=[('spear',spear,2)],nyla=[('coralstaff',coralstaff,1)],malik=[('bow',bow,1),('bowstring',bowstring,1)],solene=[('mirror',mirror,4)],rafael=[('machete',machete,1)],aaliyah=[('disc',sunring,1)],imani=[('bamboo',bamboo,1)],kwame=[('pan',pan,2),('mallet',mallet,2)],anya=[('claw',claw,2),('bird',bird,1)],lucien=[('crescentstaff',crescentstaff,1)])
