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
    IR=0x5e6676;s.turned([(-1.22,.030),(-1.18,.034),(-.6,.033),(0,.036),(.20,.038)],grain(0x7a5230),W,10,dens=.5,name='haft');s.turned([(-1.12,.040),(-1.10,.043),(-.56,.043),(-.54,.040)],wound(0x4a2f22),W,10,mat='leather',dens=.6,name='grip');s.turned([(-1.33,.004),(-1.32,.034),(-1.28,.050),(-1.23,.050),(-1.20,.036)],SI(.004),W,10,name='pommel',caps=(.2,0))
    for z in (-.50,.02): s.turned([(z-.024,.040),(z-.020,.050),(z+.020,.050),(z+.024,.040)],gd(),W,10,name='ferrule',low=2)
    glow=0xffb050
    def body(q):
        v=q['v'];o=steel(IR,0xc8d0de,.0,seed=2,wear=0,streak=.7)(dict(q,e=q['e']*0+9));c=o['rgb'];x=(v-.5)*1.02;u=(q['u']*4)%1-.5
        for a,b in ((.105,.122),(.285,.302)): c=mix(c,GO,aaw(np.maximum(a-np.abs(x),np.abs(x)-b),q));c=mix(c,mul(GO,.45),aaw(np.abs(np.maximum(a-np.abs(x),np.abs(x)-b))-.0018,q))
        g_=aaw(np.maximum(np.abs(np.abs(x)-.205)-.040,np.abs(u)*.36-.115),q);c=c*(1-.25*g_)[:,None];zg=np.abs(np.abs(((u*.36)/.050)%1-.5)*.050-(np.abs(x)-.180))-.0042;gl=aaw(zg,q)*(np.abs(u)<.30);c=mix(c,mul(glow,.62),gl);return dict(rgb=c,mat=np.where(gl>.5,5,3),spec=o.get('spec',.3))
    X=[(-.483,.004),(-.480,.190),(-.462,.222),(-.440,.232),(-.345,.232),(-.320,.196),(-.110,.186),(-.085,.206),(.085,.206),(.110,.186),(.320,.196),(.345,.232),(.440,.232),(.462,.222),(.480,.190),(.483,.004)];C_=[V(x,0,-.38) for x,_ in X];s.tube(C_,[r for _,r in X],body,W,16,'metal',up=(0,1,0),shape=box(7.),twist=0,name='hammerhead',dens=.9)
    for sg in (1,-1):
        s.plaque(V(sg*.487,0,-.38),(sg,0,0),.115,.115,steel(0x8a92a2,0xe0e6f0,.012,wear=1.,seed=4,art=lambda q,o:carve(q,o,'spiral',0x2e3240)),W,thick=.012,bw=.012,name='strikingface');s.plaque(V(0,sg*.212,-.38),(0,sg,0),.070,.120,gd(.008,art=lambda q,o:carve(q,o,'butterfly',0x5a3408)),W,up=(0,0,-1),thick=.010,bw=.008,name='seal')
    s.rope([V(.0,-.05,.06),V(.05,-.10,.08),V(.055,-.17,.10)],.007,0xc8a868,W,8,name='cord',low=2);s.tassel(V(.055,-.17,.10),0xc83a2a,W,l=.12,r=.017)
def spear(s,W):
    TQ=0x2aa8a0;s.turned([(-1.05,.020),(-1.0,.024),(0,.026),(.92,.024)],grain(0x8a5a30,over=lambda q,o:mix(o,0x3a2414,aaw(np.abs(((q['t']/.30)%1)-.5)*.30-.004,q))),W,8,dens=.45,name='shaft')
    for a,b in ((-.62,-.34),(.18,.50)): s.turned([(a,.026),(a+.008,.031),(b-.008,.031),(b,.026)],wound(TQ,0x10504e),W,8,mat='leather',dens=.6,name='wrap')
    s.turned([(-1.20,.002),(-1.10,.020),(-1.05,.028),(-1.00,.025)],SI(.003),W,8,name='butt',low=2);s.turned([(.88,.026),(.895,.040),(.93,.044),(.965,.036),(.985,.044),(1.01,.030)],gd(),W,10,name='collar')
    bl=lambda q:(lambda o:dict(o,rgb=mix(mix(o['rgb'],mul(0xc4ccd8,.55),aaw(np.abs(np.abs(q['u']*2%1-.5)-.5)*.14-.0028,q)),GO,aaw(np.abs(q['v']-.30-.05*np.abs(np.sin(q['u']*4*np.pi)))*q['Lv']-.0030,q))))(steel(0xc4ccd8,0xffffff,.0,wear=0,streak=.8)(dict(q,e=q['e']*0+9)))
    s.tube([V(0,0,-z) for z in (.99,1.02,1.08,1.16,1.26,1.37,1.47,1.53)],[.020,.030,.066,.082,.070,.045,.018,.001],bl,W,8,'metal',up=(1,0,0),flat=.20,shape=lambda v,b:1/(np.abs(np.cos(b))+np.abs(np.sin(b)))**.8,name='spearhead')
    for sg in (1,-1): s.tube([V(0,sg*.018,-1.00),V(0,sg*.070,-1.03),V(0,sg*.100,-1.10),V(0,sg*.088,-1.18)],[.014,.013,.009,.001],bl,W,6,'metal',up=(1,0,0),flat=.6,name='barb')
    for i,(x,l) in enumerate(((.03,.17),(-.025,.21),(.0,.13))): s.feather(V(x*.4,-.03,-.93),V(x*1.8,-.05-l,-.87+.02*i),.020,featherp(0x1f6a70,TQ,0xf0e6d0),W,(1,.1,.2),i,3)
    s.cowries([V(-.028,-.02,-.86),V(0,-.040,-.86),V(.028,-.02,-.86)],.014,W,n=3,raw=True,skin=False)
def coralstaff(s,W):
    CO=0xd8402c;rs=np.random.RandomState(4)
    def cp(q): d=noise(q['P']-V(round(float(q['P'][0,0])/AWAY)*AWAY,0,0),52,3);o=fill(len(d),CO)*(1.10-.30*ss(.4,.7,d))[:,None];o=mix(o,0xf28a68,(noise(q['P'],150,5)>.80)*.8);return dict(rgb=mix(o,mul(CO,.55),(d<.17)*.7),mat=np.full(len(d),2),spec=.35)
    z=np.linspace(-1.05,.78,16);s.tube([V(.014*math.sin(x*7),.014*math.cos(x*5.3),-x) for x in z],.027+.0055*np.sin(np.arange(16)*2.3),cp,W,8,'leather',up=(0,1,0),dens=.55,shape=lambda v,b:1+.12*np.sin(b*3+v*30),name='coralshaft',caps=(.6,0))
    s.turned([(-.30,.030),(-.29,.037),(.12,.037),(.13,.030)],wound(0xece4d4,0x9a8a78,.030),W,8,mat='leather',dens=.55,name='wrap');s.turned([(.60,.036),(.61,.044),(.65,.044),(.66,.036)],gd(),W,8,name='ring',low=2)
    def branch(a,b,r,depth,side):
        m=(a+b)/2+norm(np.cross(b-a,V(0,1,0)))*side*np.linalg.norm(b-a)*.22;c=curve([a,m,b],5);end=depth==0;s.tube(c,np.linspace(r,r*(.42 if end else .72),6),cp,W,6,'leather',up=(0,1,0),name='branch',caps=(0,1.),low=3 if depth>0 else 2,dens=.6)
        if depth:
            d=norm(b-a);l=np.linalg.norm(b-a)
            for k in (1,-1): e=norm(d+norm(np.cross(d,V(0,1,0)))*k*(.62+.25*rs.rand())+V(0,rs.uniform(-.30,.30),0));branch(b-d*r*.3,b+e*l*(.62+.2*rs.rand()),r*.70,depth-1,k)
    o=V(0,0,-.76)
    for sg in (1,-1): c=curve([o,V(sg*.105,0,-.85),V(sg*.170,.01*sg,-1.00),V(sg*.135,0,-1.16)],8);s.tube(c,np.linspace(.026,.019,9),cp,W,7,'leather',up=(0,1,0),name='horn',dens=.6);branch(c[-1],c[-1]+V(sg*-.02,.02*sg,-.13),.018,1,sg);branch(c[5],c[5]+V(sg*.13,.03,-.05),.015,1,-sg);branch(c[3],c[3]+V(sg*.09,-.03,.03),.012,0,sg)
    branch(V(.02,0,-.46),V(.13,.03,-.56),.014,1,1);branch(V(-.02,0,-.20+.0),V(-.10,-.02,-.30),.012,0,-1)
    pe=lambda q:dict(rgb=mix(lerpc(q,0xffffff,0xe6d8e0,ss(.25,.9,q['v'])),0xcfe6f2,(np.abs(q['v']-.62)<.05)*.6),spec=.9,bias=.10);s.turned([(.88,.004),(.885,.045),(.92,.078),(.97,.092),(1.02,.078),(1.055,.045),(1.06,.004)],pe,W,12,mat='leather',name='pearl')
    for i,(x,l) in enumerate(((.045,.30),(-.030,.22),(.0,.38))): s.cowries([V(x*.5,-.03,-.62),V(x,-.03-l*.35,-.61),V(x*1.2,-.03-l*.7,-.60),V(x*.9,-.03-l,-.60)],.0165,W,n=4+i%2+i//2,raw=False,skin=False)
def bamboo(s,W):
    BA=0xd4ae52;N_=[-.98,-.62,-.26,.10,.46,.82];z=[-1.02]+sorted([n+d for n in N_ for d in (-.012,0,.012)])+[1.06];r=[.034]+[.034,.0415,.034]*6+[.031]
    def bp(q): t=q['t'];zz=np.interp(q['v'],np.linspace(0,1,2),[z[0],z[-1]]);d=np.min([np.abs(zz-n) for n in N_],0);o=fill(len(t),BA)*(1+.10*np.sin(q['u']*31)*np.sin(t*3))[:,None];o=mix(o,0x9aa03c,ss(.10,.0,d)*.45);o=mix(o,0x7a5a22,aaw(d-.0045,q));o=mix(o,0xf2dc8c,(np.abs(q['u']-.30)<.045)*.55);return dict(rgb=mix(o,mul(BA,.70),aaw(np.abs(((q['s'])/.030)%1-.5)*.030-.0009,q)*.5),mat=np.full(len(t),2),spec=.45)
    s.tube([V(0,.004*math.sin(x*3),-x) for x in z],r,bp,W,9,'leather',up=(0,1,0),dens=.5,name='cane',caps=(.3,0));c=[V(0,0,-1.06),V(0,0,-1.10),V(0,.010,-1.16)];s.tube(c,[.031,.026,.003],fab(0xf0dca0,folds=0,stitch=False),W,9,up=(0,1,0),name='cut',low=2)
    s.turned([(-.16,.036),(-.15,.042),(.06,.042),(.07,.036)],wound(0x4a6a2c,0x22381a),W,9,mat='leather',dens=.55,name='grip');s.turned([(.60,.036),(.61,.045),(.70,.045),(.71,.036)],wound(0xe8dcc0,0x9a8a68,.018),W,9,mat='leather',name='binding',low=2)
    lf=lambda a,b:lambda q:dict(rgb=mix(lerpc(q,mul(a,.75),b,ss(0,.8,q['v'])),mul(a,1.7),(np.abs(q['u']-.5)<.05)|((tri(q['v']*5-np.abs(q['u']-.5)*2)<.12)*(np.abs(q['u']-.5)<.42))),spec=.3);G1=lf(0x4a8424,0x7cc03c);G2=lf(0x3a7a4a,0x62b478);rs=np.random.RandomState(2)
    for i in range(12): a=i*2.4;d=norm(V(math.cos(a),math.sin(a),-.65+.5*rs.rand()));b=V(math.cos(a)*.034,math.sin(a)*.034,-.67-.012*i);l=.13+.07*rs.rand();s.leaf(b,b+d*l,l*.24,(G1,G2)[i%2],W,n=norm(V(-d[0]*.4,.2-d[1]*.4,-1)),nu=2,nv=5,bend=.2,key='bl%d'%(i%2),i=0,m=1,low=3 if i%2 else 2)
    for k,(x,y) in enumerate(((.05,.03),(-.03,.055),(.02,-.05))): # sprigs of lavender
        d=norm(V(x*2.2,y*2.2,-.20));b=V(x*.6,y*.6,-.70);s.tube([b,b+d*.20],[.0035,.0030],fab(0x5a8a3a,folds=0,stitch=False),W,4,up=(1,0,0),name='stem',low=1);s.tube([b+d*t for t in (.08,.10,.12,.14,.16,.18,.20,.225)],[.006,.016,.010,.0165,.010,.015,.009,.003],lambda q:dict(rgb=fill(len(q['u']),0x7a4ad0)*(.8+.5*(tri(q['u']*6+q['v']*7)>.3))[:,None]),W,6,up=(1,0,0),name='lavender',low=2)
    g_=V(-.075,-.10,-.56);net=lambda q:dict(rgb=mix(lerpc(q,0xb87a30,0xd89a48,ss(.1,.7,q['v'])),0x5a3818,(np.minimum(tri(q['u']*7+q['v']*5),tri(q['u']*7-q['v']*5))<.15)),spec=.45);s.tube([g_+V(0,y,0) for y in (-.085,-.070,-.030,.012,.040,.058,.080,.100,.112)],[.012,.046,.066,.054,.030,.026,.034,.020,.014],net,W,10,'leather',up=(0,0,-1),name='gourd',caps=(.4,.4),low=2);s.rope([g_+V(0,.11,0),V(-.045,.03,-.585),V(-.01,.040,-.60)],.0055,0xd8c08a,W,6,name='gourdcord',low=2)
def crescentstaff(s,W):
    P0=0x6a3a9a;s.turned([(-1.05,.018),(-1.02,.022),(0,.0225),(.88,.021)],steel(0x8e94a8,0xe8ecf6,.0,wear=0,streak=.6),W,8,dens=.4,name='shaft');s.turned([(-.30,.024),(-.29,.029),(.10,.029),(.11,.024)],wound(0x3a2a5a,0x1a1230),W,8,mat='leather',dens=.55,name='grip')
    for z in (-.98,-.45,.24,.52): s.turned([(z-.020,.024),(z-.014,.034),(z,.028),(z+.014,.034),(z+.020,.024)],SI(.002),W,9,name='collar',low=2)
    s.turned([(-1.16,.002),(-1.08,.018),(-1.05,.026),(-1.03,.022)],SI(.002),W,8,name='foot',low=2);s.turned([(.84,.024),(.86,.040),(.89,.050),(.92,.052),(.95,.040),(.965,.022)],SI(.003),W,10,name='head');s.turned([(.898,.052),(.905,.0565),(.918,.0565),(.925,.052)],gd(.002),W,10,name='headring',low=2)
    for sg in (1,-1): s.plaque(V(0,sg*.056,-.905),(0,sg,0),.026,.026,SI(.003,art=lambda q,o:carve(q,o,'spiral',0x4a4a70)),W,up=(0,0,-1),thick=.008,bw=.004,low=2)
    a=np.linspace(-2.22,2.22,25);c=V(0,0,-1.20);R=.245;w=.074*np.sin(np.linspace(0,np.pi,25))**.62+.0012;C_=np.array([c+V(math.sin(x)*R,0,math.cos(x)*R) for x in a])*1.
    def mp(q): o=steel(0xb8bed2,0xffffff,.0,wear=0,streak=.5)(dict(q,e=q['e']*0+9));c_=o['rgb'];y=np.abs((q['u']*2)%1-.5);d=np.abs(y-.17-.05*np.sin(q['t']*62))*.13-.0024;c_=mix(c_,0x6a6e98,aaw(d,q)*(np.abs(q['v']-.5)<.36));c_=mix(c_,0x6a6e98,aaw(np.hypot((y-.0)*.13,((q['t']/.050)%1-.5)*.050)-.0052,q)*(np.abs(q['v']-.5)<.30));return dict(rgb=c_,mat=np.full(len(y),3),spec=.5)
    s.tube(C_,w,mp,W,8,'metal',up=(0,1,0),flat=1. if 0 else .24,shape=lambda v,b:1/(np.abs(np.cos(b))+np.abs(np.sin(b)))**.7,name='crescent') if 0 else None
    T=norm(np.gradient(C_,axis=0));E1=np.cross(T,V(0,1,0));u=np.linspace(0,2*np.pi,9);RR=w[:,None]/(np.abs(np.cos(u))+np.abs(np.sin(u)))[None]**.7;P=C_[:,None]+E1[:,None]*(np.cos(u)[None]*RR)[...,None]+V(0,1,0)*(np.sin(u)[None]*RR*.26)[...,None];P[:,-1]=P[:,0];s.surf(P,mp,W,P-C_[:,None],'metal',wrap=True,name='crescent')
    s.turned([(1.125,.004),(1.130,.030),(1.155,.055),(1.19,.064),(1.225,.055),(1.25,.030),(1.255,.004)],lambda q:dict(rgb=mix(fill(len(q['v']),0xe4d8ff)*.62,C(0xb49af0)*.62,(noise(q['P'],40,2)>.6)),mat=np.full(len(q['v']),5),ink=.4),W,12,mat='glow',name='moon')
    for sg,l,x in ((1,.52,.10),(-1,.40,.13)):
        v=np.linspace(0,1,9)[:,None];U=np.linspace(-1,1,4);cx=sg*(.045+x*np.sin(v*2.6));cy=-.03-l*v;cz=-.90+.09*np.sin(v*5+sg);G=np.stack([cx+0*U,cy+0*U,cz+U*.030*(.6+.7*v)],-1);s.sheet(G,.004,fab(P0,trim=0xb48ae0,tw=.004,folds=1.),W,np.zeros(G.shape)+V(sg,0,0),name='ribbon',inner=False);s.beads([V(sg*.045+0,-.03-l*.55,-.94),V(sg*.05,-.03-l*.70,-.945),V(sg*.045,-.03-l*.85,-.94)],.0085,[GO,0xd8dcec,GO],W,n=5,skin=False)
def bow(s,W):
    N=0x24346e;Y=0xf2c02a;L=[(.0,.010),(.10,-.020),(.26,-.085),(.44,-.110),(.60,-.055),(.72,.050),(.82,.150),(.90,.185),(.965,.150)];r=[.026,.036,.040,.036,.030,.025,.020,.015,.006]
    def lp(q): t=q['t'];o=fill(len(t),N)*(1.12-.22*np.abs(np.sin(q['u']*np.pi*2)))[:,None];y=(q['u']*2)%1-.5;d=np.abs(np.abs(y)-.36)*.09-.0022;o=mix(o,Y,aaw(d,q)*(t>.10)*(t<.86));k=(t-.30)/.052;o=mix(o,Y,aaw(np.maximum(np.abs(np.abs(y)*.10-.0-.020*np.abs(np.sin(k*1.6)))-.0022,np.abs(t-.42)-.13),q));o=mix(o,0x9ac4ff,aaw(np.abs(t-.62)-.006,q));return dict(rgb=o,mat=np.full(len(t),2),spec=.6)
    for sg in (1,-1):
        c=curve([V(0,sg*y,z) for y,z in L],18);rr=np.interp(np.linspace(0,1,19),np.linspace(0,1,9),r);a=s.tube(c,rr,lp,W,8,'leather',up=(1,0,0),flat=.52,name='limb',dens=.75,cid=None if sg>0 else a['cid'],uv=None if sg>0 else a['uv'])
        s.turned([(-.020,.030),(-.014,.048),(.014,.048),(.020,.030)],gd(),W,8,at=(0,sg*.175,-.048),ax=(0,1,-.36*sg),name='limbring',low=2);s.turned([(-.014,.018),(-.008,.030),(.008,.030),(.014,.018)],gd(),W,8,at=(0,sg*.70,.032),ax=(0,.7,.72*sg),name='limbring',low=2)
        s.sheet(np.array([[V(0,sg*(.30+.15*v),-.128-.050*u*(1-v)*1.) for u in (0,.5,1)] for v in np.linspace(0,1,5)]),.010,steel(0xe0b03a,0xffeaa0,.004,wear=0),W,np.zeros((5,3,3))+V(1,0,0),'metal',name='fin',inner=True)
    s.turned([(-.115,.030),(-.105,.036),(0,.033),(.105,.036),(.115,.030)],wound(0x1c1f36,0x6a5a3a,.018),W,9,mat='leather',ax=(0,1,0),at=(0,0,.008),name='grip')
    for sg in (1,-1): s.plaque(V(sg*.036,0,-.020),(sg,0,0),.018,.030,gd(.003,art=lambda q,o:carve(q,o,'trident',0x5a4416)),W,thick=.006,bw=.003,low=2)
    s.tube([V(0,y,.180+.008*math.cos(y*2)) for y in np.linspace(-.905,.905,7)],.0050,lamp(0x9ad0ff,0x9ad0ff,.70),W,4,'glow',up=(1,0,0),name='string',low=2,dens=.4)
def machete(s,W):
    st=lambda q:(lambda o:dict(o,rgb=mix(o['rgb'],0x5a626e,aaw(np.abs(np.abs(q['u']-.62)*.14-.012*(q['v']<.80))-.0012,q)*(q['v']>.06))))(steel(0x9aa2ae,0xdce2ea,.0,seed=6,wear=1.,streak=1.)(dict(q,e=q['e']*0+9)));ho=steel(0xe2e8f0,0xffffff,.0,wear=.6,seed=3,streak=.3)
    Z=[.05,.12,.28,.46,.64,.80,.92,1.00,1.055,1.08];top=lambda z:np.interp(z,[.05,.5,.92,1.0,1.055,1.08],[.044,.052,.072,.062,.030,-.004]);bot=lambda z:np.interp(z,[.05,.12,.4,.7,.92,1.02,1.08],[-.030,-.046,-.058,-.074,-.090,-.066,-.012]);s.edge(Z,top,bot,.017,st,ho,W)
    s.turned([(-.245,.020),(-.235,.034),(-.19,.036),(-.12,.029),(-.02,.032),(.035,.030),(.045,.024)],grain(0x5a3620,over=lambda q,o:mix(o,0xd8b060,aaw(np.hypot(((q['t']-.05)/.085%1-.5)*.085,(np.abs(q['u']-.5)-.25)*.18)-.0065,q))),W,9,flat=1.35,name='handle',mat='leather');s.turned([(.036,.030),(.040,.046),(.054,.046),(.060,.028)],gd(),W,9,name='guard',low=2,flat=1.4)
    s.rope([V(0,0,.235),V(.02,-.03,.29),V(.0,-.075,.30),V(-.02,-.03,.27),V(0,0,.235)],.006,0xc8a868,W,12,name='lanyard',low=2);s.tassel(V(0,-.075,.30),0xb8242c,W,l=.08,r=.013)
def knife(s,W):
    st=lambda q:(lambda o:dict(o,rgb=mix(o['rgb'],GO,aaw(np.abs(np.abs(q['u']-.60)*.10-.010-.004*np.sin(q['t']*60))-.0014,q)*(q['v']>.10)*(q['v']<.74))))(steel(0xb4bcc8,0xf0f4fa,.0,seed=8,wear=.8,streak=.9)(dict(q,e=q['e']*0+9)));ho=steel(0xe6ecf4,0xffffff,.0,wear=.4,seed=3,streak=.3)
    Z=[.03,.08,.16,.26,.36,.46,.54,.60,.64,.655];top=lambda z:np.interp(z,[.03,.2,.4,.52,.6,.655],[.036,.052,.052,.026,-.022,-.075]);bot=lambda z:np.interp(z,[.03,.08,.2,.4,.52,.6,.655],[-.026,-.040,-.040,-.052,-.078,-.092,-.082]);s.edge(Z,top,bot,.015,st,ho,W)
    s.turned([(-.215,.018),(-.205,.031),(-.17,.034),(-.10,.026),(-.02,.030),(.02,.026)],wound(0x7a2a20,0x2a1010,.018),W,8,flat=1.25,name='handle',mat='leather');s.turned([(.012,.026),(.017,.044),(.032,.044),(.038,.024)],gd(),W,9,name='guard',low=2,flat=1.4);s.hoop(lambda a:V(0,math.sin(a)*.034,.246+math.cos(a)*.034),.0075,gd(.001),W,6,14,up=(1,0,0),name='ring',low=2);s.tassel(V(0,-.034,.246),0xf0b830,W,l=.10,r=.013)
def mirror(s,W):
    F=0x8a7440;EL=lambda R,z=0.:lambda a:V(math.sin(a)*R,math.cos(a)*R*1.36,z)
    fr=lambda q:(lambda o:dict(o,rgb=mix(o['rgb'],mul(F,.40),aaw(np.abs(((q['t']/.034+q['u'])%1)-.5)*.034-.0045,q)*(np.abs((q['u']*2)%1-.5)<.33))))(steel(F,0xf0dc98,.0,wear=0,streak=.6)(dict(q,e=q['e']*0+9)));s.hoop(EL(.262),.030,fr,W,8,34,flat=.62,shape=lambda v,b:1+.16*np.cos(v*2*np.pi*20)*(np.cos(b)>0.2 if 0 else 1)*ss(-.2,.6,-np.cos(b)),name='frame');s.hoop(EL(.226),.010,gd(.001),W,5,30,name='inner',low=2)
    def gl(q): # a woman of light looks out of the glass
        r=q['v'];a=q['u']*2*np.pi;x=np.sin(a)*r*.225;y=np.cos(a)*r*.225*1.36;o=lerpc(q,0x2a4ab8,0x16245e,ss(.2,1.,r));o=mix(o,0x5a8af0,(np.abs(np.sin(x*20+y*9+2*np.sin(y*16)))<.10)*.35);X_=np.abs(x);robe=poly_sd(X_,y,[(0,.030),(.014,.028),(.017,.002),(.060,-.022),(.084,-.060),(.094,-.150),(.080,-.232),(0,-.262)]);face_=poly_sd(X_,y,[(0,.098),(.036,.094),(.038,.060),(.024,.030),(0,.018)]);wrap=np.minimum(poly_sd(X_,y,[(0,.176),(.030,.172),(.054,.146),(.056,.112),(.040,.092),(0,.098)]),np.hypot(x-.012,(y-.185))-.024);o=mix(o,0x4a78e8,aaw(np.minimum(np.minimum(robe,face_),wrap)-.012,q)*.45);o=mix(o,0x86b4ff,aaw(robe,q));o=mix(o,0xe4f2ff,aaw(np.maximum(np.abs(X_-.022+.32*(y+.03))-.0035,y+.0),q)*(robe<0));o=mix(o,0xc4deff,aaw(face_,q));o=mix(o,0x6a96f4,aaw(wrap,q));o=mix(o,0xc4deff,aaw(np.abs(y-.118-.5*X_)-.003,q)*(wrap<0));o=mix(o,0x1a2a78,aaw(np.hypot((X_-.017)*.7,(y-.066)*1.9)-.0065,q));o=mix(o,0xf4fbff,aaw(np.hypot(X_-.044,y-.036)-.0065,q));s_=np.abs(x*.8+y*.45-.115)-.013;o=mix(o,0xf4fbff,aaw(s_,q)*.75);return dict(rgb=o*.60,mat=np.full(len(r),5),ink=.3)
    a=np.linspace(0,2*np.pi,29);P=np.array([[V(math.sin(x)*r,math.cos(x)*r*1.36,-.006-.012*(1-(r/.225)**2)) for x in a] for r in (.0008,.08,.16,.225)]);P[:,-1]=P[:,0];f=s.surf(P,gl,W,np.zeros(P.shape)+V(0,0,-1),'glow',wrap=True,name='glass',low=3);Q=P*V(1,1,-1);s.surf(Q,None,W,np.zeros(P.shape)+V(0,0,1),'glow',wrap=True,name='glass',low=3,cid=f['cid'],uv=f['uv'])
    for sg in (1,-1):
        s.dome(V(0,sg*.385,-.004),(0,sg*.2,-1),.040,.026,steel(0x3a4ab0,0xc0d0ff,.002,wear=0),W,nu=9);s.hoop(lambda x:V(math.sin(x)*.044,sg*.385+math.cos(x)*.044,0),.010,gd(.001),W,6,16,name='crest',low=2)
        for x in (1,-1): s.tube([V(x*.03,sg*.40,0),V(x*.085,sg*.430,0),V(x*.120,sg*.395,0),V(x*.098,sg*.365,0),V(x*.085,sg*.385,0)],[.012,.012,.011,.008,.003],gd(.001),W,5,'metal',up=(0,0,1),name='scroll',low=2)
def sunring(s,W):
    Y=0xe6ac30;n=48;a=np.linspace(0,2*np.pi,n+1);sec=[(.470,-.018),(.478,-.030),(.572,-.030),(.582,-.018),(.582,.018),(.572,.030),(.478,.030),(.470,.018),(.470,-.018)]
    def rp(q):
        o=steel(Y,0xffe9a8,.0,wear=0,streak=.6)(dict(q,e=q['e']*0+9));c=o['rgb'];u=q['u'];w=q['v']*24;t=tri(w);f=((u>.12)&(u<.43))|((u>.62)&(u<.93));y=np.where(u<.5,(u-.12)/.31,(u-.62)/.31);d=(np.abs(t-(1-y)*.92)-.06)*.05;c=mix(c,0x8a4a0c,aaw(d,q)*f);c=mix(c,0xfff2c0,(t<(1-y)*.92-.10)*f*.85);c=mix(c,0x8a4a0c,aaw(np.minimum(np.abs(y-.02),np.abs(y-.98))*.09-.0020,q));return dict(rgb=c,mat=np.full(len(u),3),spec=.5)
    P=np.array([[V(math.cos(x)*r,y,math.sin(x)*r) for r,y in sec] for x in a]);P[-1]=P[0];P[:,-1]=P[:,0];ct=np.array([[V(math.cos(x)*.526,0,math.sin(x)*.526)]*9 for x in a]);N=gnormal(P,True,True);s.surf(P,rp,W,P-ct,'metal',wrap=True,name='sunband',edge=False)
    s.hoop(lambda x:V(math.cos(x)*.425,0,math.sin(x)*.425),.0095,gd(.001),W,5,40,up=(0,1,0),name='innerring',low=2)
    sp=steel(Y,0xfff0b8,.0045,wear=0,streak=.4,art=lambda q,o:mix(o,0x8a4a0c,aaw(np.abs(q['e']-.0105)-.0012,q)))
    for i in range(12):
        x=i*np.pi/6;big=i%3==0;l=.235 if big else .125;w=.050 if big else .034;d=V(math.cos(x),0,math.sin(x));t=V(-d[2],0,d[0]);o=d*(.612 if big else .600);tip=o+d*l;bk=o-d*.022;up=V(0,1,0)
        for j,(p,q_) in enumerate(((t*w,up*w*.55),(up*w*.55,-t*w),(-t*w,-up*w*.55),(-up*w*.55,t*w))): G=np.array([[bk,bk],[o+p,o+q_],[tip,tip]]);s.shared('ray%d%d'%(big,j%2),0,1,lambda **k:s.surf(G,sp,W,np.zeros(G.shape)+(p+q_)+d*.2,'metal',name='ray',**k))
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
def smallmask(s,W):
    WD=0x9a6434;u=np.linspace(-1,1,13);v=np.linspace(0,1,15);X=[];
    def H(x,y): # carved relief: brow, long nose, lips, cheeks
        b=np.sqrt(np.clip(1-x**2*.86-y**2*.80,0,1))*.070;b+=.022*np.exp(-((y-.30-.10*np.abs(x))/.10)**2)*(np.abs(x)<.80);b+=.036*np.exp(-(x/.10)**2)*ss(-.24,-.10,y)*ss(.42,.20,y);b+=.018*np.exp(-(x/.26)**2-((y+.46)/.085)**2);b-=.026*np.exp(-((np.abs(x)-.38)/.17)**2-((y-.10)/.10)**2);return b+.012*np.exp(-((np.abs(x)-.46)/.16)**2-((y+.14)/.13)**2)
    P=np.array([[V(x*.135*(1-.30*max(0,-y)**2-.10*max(0,y)**3),y*.190,-H(np.array(x),np.array(y))) for x in u] for y in (1-2*v)])
    def mp(q):
        x=(q['u']-.5)*2;y=1-2*q['v'];o=grain(WD,sc=.6)(q)['rgb'];o=mix(o,0xe8dcc8,aaw(np.abs(np.abs(y-.30-.10*np.abs(x))-.105)*.19-.0040,q)*(np.abs(x)<.86));ey=np.hypot((np.abs(x)-.38)/.20,(y-.10+.10*(np.abs(x)-.38))/.085)-1;o=mix(o,0x1c100a,aaw(ey*.018-.006,q));g_=aaw(ey*.018+.004,q);o=mix(o,C(0x8afff0)*.72,g_);m=np.hypot(x/.24,(y+.46)/.070)-1;o=mix(o,0x1c100a,aaw(m*.016,q))
        for k in range(3): o=mix(o,0x2f8a86,aaw(np.abs(y+.10+.115*k+.25*(np.abs(x)-.62))*.19-.0042,q)*(np.abs(x)>.40)*(np.abs(x)<.86))
        o=mix(o,0xb03a24,aaw(np.maximum(np.abs(x)*.135-.010,np.abs(y-.62)*.19-.034),q));return dict(rgb=o,mat=np.where(g_>.5,5,2),spec=.3)
    s.sheet(P,.012,mp,W,np.zeros(P.shape)+V(0,0,-1),'leather',lining=grain(mul(WD,.55)),name='maskface',fine=False);s.hoop(lambda a:V(math.sin(a)*.128*(1-.24*max(0,-math.cos(a))**2),math.cos(a)*.182,-.004),.0085,wound(0xd8c49a,0x6a5230,.014),W,5,26,mat='leather',name='maskrope',low=2);pt=(featherp(0x24304a,0x2f6a80,0x4fe8d0),featherp(0x4a2418,0xb04a24,0xf0b83a))
    for i in range(9): a=(i-4)*.27;b=V(math.sin(a)*.115,math.cos(a)*.170,.004);d=V(math.sin(a*1.25),math.cos(a*1.25),.12);s.feather(b,b+d*(.21-.012*abs(i-4)),.026,pt[i%2],W,(0,.1,-1),i,2,key='mf%d'%(i%2),low=3 if i%2==0 else 2)
    for sg in (1,-1): s.beads([V(sg*.112,-.03,.0),V(sg*.122,-.10,.004),V(sg*.118,-.17,.006)],.0085,[0x4fe8d0,0xe8dcc8,0xb03a24],W,n=5,skin=False)
def needle(s,W):
    s.turned([(-.17,.0045),(-.10,.0090),(.0,.0085),(.20,.0062),(.42,.0008)],SI(.0,),W,6,name='needle',dens=.8);s.turned([(-.13,.0105),(-.125,.0130),(-.06,.0130),(-.055,.0100)],wound(0xc8242c,0x5a0c14,.009),W,6,mat='leather',name='thread',low=2);s.dome(V(0,0,.176),(0,0,1),.013,.013,steel(0xe02a34,0xffc0b0,.001,wear=0),W,nu=6)
    for i in range(3): a=i*2.09;d=V(math.cos(a)*.055,math.sin(a)*.055,.17);b=V(0,0,.13);s.feather(b,b+d,.017,featherp(0x2f8a4a,0x5a48b0,0x9a4ad0) if i else featherp(0x1f7a6a,0x2fb890,0x74e0a0),W,(-math.sin(a),math.cos(a),0),i,3,key='nf%d'%(i>0))
def fan(s,W):
    R=0xc8202e;nf=20;u=np.linspace(0,1,nf*1+1);v=[0,.16,.5,.86,1.];A=lambda x:(x-.5)*2*1.18;r=lambda t:.105+.425*t;P=np.array([[V(math.sin(A(x))*r(t)*(1+.018*(i%2)*(t>.9)),.012*(1 if i%2 else -1)*(.35+t),-math.cos(A(x))*r(t)*(1+.018*(i%2)*(t>.9))) for i,x in enumerate(u)] for t in v])
    def fp(q):
        a=A(q['u']);t=q['v'];rr=r(t);o=lerpc(q,0x8a101c,0xe0343a,ss(.0,.75,t));x=np.sin(a)*rr;y=np.cos(a)*rr;o=mix(o,0xffd24a,aaw(np.maximum(.955-t,0)*.425-.0,q)*1.);o=mix(o,0x5a0c14,aaw(np.abs(t-.945)*.425-.0024,q));o=mix(o,0xf6b030,aaw(np.abs(t-.80-.035*np.abs(np.sin(a*14)))*.425-.0030,q))
        for c in (-.70,0.,.70): cx,cy=math.sin(c)*.325,math.cos(c)*.325;p,h,l=hibiscus(x-cx,y-cy,.062);o=mix(o,0xfff0ec,np.clip(p,0,1));o=mix(o,0xf0b030,np.clip(np.maximum(h,l*.6),0,1))
        f_=((q['u']*nf)%2)<1;return dict(rgb=o*np.where(f_,1.,.84)[:,None],mat=np.full(len(a),1),spec=.2)
    s.sheet(P,.005,fp,W,np.zeros(P.shape)+V(0,1,0),name='fanleaf',fine=True,ldens=1.)
    for i in range(0,nf+1,4): a=A(i/nf);d=V(math.sin(a),0,-math.cos(a));s.tube([d*.0,d*.12,d*.46],[.0095,.0085,.0045],grain(0x3a1a18) if 0<i<nf else gd(.001),W,5,'leather' if 0<i<nf else 'metal',up=(0,1,0),flat=.6,name='rib',low=2)
    s.dome(V(0,.006,0),(0,1,0),.022,.014,gd(.001),W,nu=8);s.dome(V(0,-.006,0),(0,-1,0),.022,.014,gd(.001),W,nu=8);s.rope([V(0,-.012,.01),V(.01,-.03,.05),V(0,-.06,.06)],.0045,0xe8b83c,W,6,name='fancord',low=2);s.tassel(V(0,-.06,.06),0xe8b83c,W,l=.11,r=.014)
CARRY=dict(darius=[('hammer',hammer,1)],taneisha=[('spear',spear,1)],nyla=[('coralstaff',coralstaff,1)],malik=[('bow',bow,1)],solene=[('mirror',mirror,4)],rafael=[('machete',machete,1)],aaliyah=[('disc',sunring,1)],imani=[('bamboo',bamboo,1)],kwame=[('pan',pan,2),('mallet',mallet,2)],anya=[('needle',needle,3)],lucien=[('crescentstaff',crescentstaff,1)],baptiste=[('smallmask',smallmask,2)],zaria=[('fan',fan,2)],diego=[('knife',knife,2)])
