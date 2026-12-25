"""Island spirits: twenty-four summoned creatures carved with the fighters' kit. Modelled about 1.3 long; the game scales them up."""
from wear import *
A3=lambda *a:np.array(a,float)
class Beast:
    def __init__(s,kind,tree): # tree: name -> (parent, joint)
        s.kind=kind;s.par={k:v[0] for k,v in tree.items()};s.J={k:A3(*v[1]) for k,v in tree.items()};s.bones=list(tree);s.ix={b:i for i,b in enumerate(s.bones)};s.m=Model(s.bones,{k:list(v) for k,v in s.J.items()})
    def W(s,P,**k):
        o=np.zeros((len(P),len(s.bones)));
        for b,v in k.items(): o[:,s.ix[b]]+=v
        t=o.sum(1,keepdims=True);o[:,0]+=(t[:,0]<1e-6);return o/np.maximum(o.sum(1,keepdims=True),1e-9)
    def r(s,b): return lambda P:s.W(P,**{b:1.})
    def b(s,a,c,p,q): # a until p, c after q, along p->q
        p=A3(*p);q=A3(*q);d=q-p;L=d@d
        return lambda P:(lambda t:s.W(P,**{a:1-t,c:t}))(ss(0,1,((P-p)@d)/L))
    def chain(s,bs,pts,soft=.35): # bones along a path
        pts=[A3(*p) for p in pts]
        def f(P):
            d=np.stack([np.linalg.norm(P-(pts[i]+pts[i+1])/2,axis=1)/(np.linalg.norm(pts[i+1]-pts[i])+1e-6) for i in range(len(bs))],1);w=np.exp(-d**2/soft);w/=w.sum(1,keepdims=True)+1e-9;o=np.zeros((len(P),len(s.bones)))
            for i,b in enumerate(bs): o[:,s.ix[b]]+=w[:,i]
            return o
        return f
    def add(s,fn,paint,w,**k): s.m.add(fn,paint,w,**k);return s
    def eye(s,c,r,look,iris=0xf0c020,bone='head',glow=0.,slit=.22,white=0xfff8e0):
        c=A3(*c);n=A3(*look);n/=np.linalg.norm(n);u=np.cross(n,A3(0,1,0));u/=np.linalg.norm(u)
        def pt(x): q=(x['P']-c)/r;d=np.hypot(q@u,q[:,1]);f=(q@n)>0;o=fill(len(d),white);o=mix(o,iris,(d<.78)&f);o=mix(o,0x120a10,(np.hypot((q@u)/slit,q[:,1]/.62)<1)&f);o=mix(o,0xffffff,(np.hypot(q@u+.28,q[:,1]-.34)<.18)&f);return o,np.where((d<.80)&f,glow,0)
        s.m.add(Prims().ell(c,(r,r,r),k=0),pt,s.r(bone),soft=False,name='eye');return s
def pelt(col,belly=None,y0=.35,dark=None,streak=.10,back=None,yb=9,spots=None,scale=8,glow=0):
    keep=[None]
    def f(x):
        P=x['P'];o=cloth(col)(x);n=np.sin(P[:,2]*38+4*np.sin(P[:,1]*13)+3*np.sin(P[:,0]*17));o=mix(o,mul(col,.72) if dark is None else dark,(n>.86)*streak*5)
        if belly is not None: o=mix(o,belly,ss(.02,-.02,P[:,1]-y0-.03*np.sin(P[:,2]*30))*(x['N'][:,1]<.35))
        if back is not None: o=mix(o,back,ss(-.02,.02,P[:,1]-yb-.02*np.sin(P[:,2]*24)))
        g=np.zeros(len(P))
        if spots is not None:
            if keep[0] is None: keep[0]=cKDTree(np.random.RandomState(3).rand(5200,3)*4-2)
            d,i=keep[0].query(P*scale/8.);h=hsh(i);q=d*8.;ring=(np.abs(q-.62-.2*h)<.17)&(h>.25);o=mix(o,spots,ring);g=ring*glow
        return (o,g) if glow else o
    return f
def quad(kind,h=.62,l=.42,sp=.17,hd=(0,.92,-.62),tl=(0,.70,.48)):
    return Beast(kind,dict(root=(None,(0,0,0)),body=('root',(0,h,.12)),chest=('body',(0,h+.03,-.18)),head=('chest',hd),jaw=('head',(0,hd[1]-.05,hd[2]-.08)),tail0=('body',tl),tail1=('tail0',(0,tl[1]+.12,tl[2]+.30)),**{k:(p,(x,h-.06,z)) for k,p,x,z in(('FR','chest',sp,-l+.02),('FL','chest',-sp,-l+.02),('BR','body',sp,l-.02),('BL','body',-sp,l-.02))},**{k+'2':(k,(x,h*.45,z)) for k,x,z in(('FR',sp,-l),('FL',-sp,-l),('BR',sp,l+.05),('BL',-sp,l+.05))}))
def legs(s,paint,h=.62,l=.42,sp=.17,r=(.095,.060,.050),paw=(.075,.045,.105),claw=0xe8dcc0,hind=1.25):
    for k,x,z in(('FR',sp,-l),('FL',-sp,-l),('BR',sp,l),('BL',-sp,l)):
        B=k[0]=='B';q=1 if x>0 else -1;kz=z+(.075 if B else -.0);g=Prims().ell((x*.86,h-.06,z),r3((r[0]*1.05,r[0]*(1.75 if B else 1.5),r[0]*(hind if B else 1.05))),k=0).cone((x,h*.62,z-.01),(x,h*.42,kz),r[0]*.80,r[1],k=.05).cone((x,h*.42,kz),(x,.09,z-(.02 if B else 0)),r[1],r[2],k=.03).ell((x,paw[1]*.9,z-.045),paw,k=.03)
        s.add(g,paint,(lambda k=k,z=z,x=x,kz=kz,B=B:(lambda P:(lambda t,u:s.W(P,**{k+'2':t,k:(1-t)*u,('body' if B else 'chest'):(1-t)*(1-u)}))(ss(h*.52,h*.34,P[:,1]),ss(h+.05,h-.12,P[:,1])))) (),name='leg'+k)
        if claw is not None:
            T=Tubes()
            for i in(-1,0,1): T.add([(x+i*.040,.050,z-.13),(x+i*.044,.030,z-.175),(x+i*.044,.004,z-.19)],[.017,.012,.004],4)
            T.done();s.add(T,flat(claw),s.r(k+'2'),name='claw')
def wing(s,sg,col,rows,root,elbow,tip,names,w0=.045):
    """three feathers rows along a bent arm; painted root->tip"""
    root,elbow,tip=[A3(p[0]*sg,p[1],p[2]) for p in(root,elbow,tip)];L=Leaves();row=[];c=curve([root,elbow,tip],30)
    for k,(n,l0,l1,w,sweep,up) in enumerate(rows):
        for i in range(n): t=(i+.5)/n;p=c[int(t*30)];a=lerp(.10,1.25,t**1.4)*sweep;d=A3(math.sin(a)*sg,-.05,math.cos(a));l=lerp(l0,l1,t);L.add(p+A3(0,up,-.02),p+d*l+A3(0,up*.5,0),w*(1+.25*t),.011,n=(0,1,.1));row.append(k)
    L.done();row=np.array(row)
    def pt(x):
        d1,d2,i,uv=L.full(x['P']);v=uv[:,1];r_=row[np.clip(i,0,len(row)-1)];a=np.array([C(q[0]) for q in col])[r_];b=np.array([C(q[1]) for q in col])[r_];t=ss(-.3,.8,v)[:,None];o=a*(1-t)+b*t;o=mix(o,o*.55,np.abs(uv[:,0])<.09);o=mix(o,o*.78,(tri(v*5-np.abs(uv[:,0]))<.16)*.7);return mix(o,INK,np.clip(1-(d2-d1)/.006,0,1)*.85)
    A_=Prims().cone(root,elbow,.050,.036,k=0).cone(elbow,tip,.036,.014,k=.03);W=s.chain([names[0],names[1]],[root,elbow,tip],.30);s.add(L,pt,W,name='wing');s.add(A_,flat(col[-1][0]),W,name='arm')
def bird(kind,span=1.05): return Beast(kind,dict(root=(None,(0,0,0)),body=('root',(0,0,0)),head=('body',(0,.10,-.34)),jaw=('head',(0,.10,-.48)),tail0=('body',(0,.0,.34)),legs=('body',(0,-.12,.10)),WR=('body',(.10,.06,-.10)),WR2=('WR',(span*.45,.10,-.16)),WL=('body',(-.10,.06,-.10)),WL2=('WL',(-span*.45,.10,-.16))))
def swim(kind,L=.9): return Beast(kind,dict(root=(None,(0,0,0)),body=('root',(0,0,0)),head=('body',(0,0,-.34)),jaw=('head',(0,-.06,-.42)),tail0=('body',(0,0,.30)),tail1=('tail0',(0,0,.30+L*.35)),tail2=('tail1',(0,0,.30+L*.70)),FR=('body',(.22,-.03,-.12)),FR2=('FR',(.60,-.05,-.02)),FL=('body',(-.22,-.03,-.12)),FL2=('FL',(-.60,-.05,-.02))))
def biped(kind,h=.62,sh=.36,y=1.12): return Beast(kind,dict(root=(None,(0,0,0)),body=('root',(0,h,0)),head=('body',(0,y+.12,-.05)),jaw=('head',(0,y+.10,-.14)),AR=('body',(sh,y,0)),AR2=('AR',(sh+.16,y-.36,-.02)),AL=('body',(-sh,y,0)),AL2=('AL',(-sh-.16,y-.36,-.02)),LR=('root',(.17,h,0)),LL=('root',(-.17,h,0))))
def tubes(L,n=8):
    T=Tubes()
    for p,r in L: T.add(p,r,n)
    return T.done()
def rocks(T,rs,c,r,n,s=1.):
    for i in range(n): a=i*2.4;y=1-2*(i+.5)/n;q=math.sqrt(1-y*y);T.ell(A3(*c)+A3(math.cos(a)*q,y,math.sin(a)*q)*r3(r),r3(r)*(.42+.25*rs.rand())*s,rot(rs.rand()*3,rs.rand()*3,0),k=.012)
# ------------------------------------------------------------------ the twenty-four
def lion():
    s=quad('lion',h=.66,hd=(0,1.0,-.60));fur_=pelt(0xe8dcb0,0xfffbe8,.50,dark=0xc8b070)
    s.add(Prims().ell((0,.72,-.24),(.215,.225,.27),k=0).ell((0,.70,.12),(.175,.185,.32),k=.12).ell((0,.70,.38),(.185,.195,.20),k=.10).cone((0,.80,-.36),(0,.95,-.52),.17,.14,k=.10),fur_,s.b('body','chest',(0,.6,.12),(0,.6,-.20)),name='trunk');legs(s,fur_,h=.66,r=(.105,.068,.058),paw=(.086,.050,.115))
    s.add(Prims().ell((0,1.02,-.66),(.128,.128,.135),k=0).ell((0,.975,-.79),(.078,.062,.085),k=.05).ell((0,1.075,-.72),(.10,.04,.07),k=.04).ell((.115,1.13,-.60),(.042,.055,.026),k=.02).ell((-.115,1.13,-.60),(.042,.055,.026),k=.02),lambda x:mix(mix(fur_(x),0x4a2a20,(np.hypot(x['P'][:,0]/.034,(x['P'][:,1]-1.008)/.026)<1)&(x['P'][:,2]<-.82)),0xfffbe8,(x['P'][:,1]<.955)),s.r('head'),name='head');s.add(Prims().ell((0,.925,-.76),(.060,.034,.080),k=0),flat(0xf4e8c8),s.r('jaw'),name='jaw')
    s.add(tubes([([(q*.03,.955,-.845),(q*.032,.90,-.85)],[.012,.003]) for q in(-1,1)],3),flat(0xffffff),s.r('head'))
    for q in(-1,1): s.eye((q*.062,1.045,-.770),.027,(q*.25,.0,-1),0x2ad8a0,glow=.9)
    M=Tubes();rs=np.random.RandomState(2)
    for i in range(96):
        a=i*2.4;ring=i%4;c=A3(0,1.02,-.60+.075*ring);d=A3(math.cos(a),math.sin(a)*.95+.10,0);p=c+d*(.115+.012*ring);l=.24+.10*rs.rand()+.03*ring;w=A3(0,.02,.75);e=d+w*(.6+.2*ring);e/=np.linalg.norm(e);sw=np.cross(e,A3(0,0,1))*.35;M.add([p,p+e*l*.45,p+(e+sw*.5)*l*.8+w*.03,p+(e+sw*1.2)*l+w*.08],[.034,.036,.024,.004],9)
    M.done();s.add(M,tubepaint(M,0x4ad8a8,stripe=None,tip=0xeafff4),s.b('chest','head',(0,.9,-.30),(0,.95,-.52)),name='mane')
    T=tubes([([(0,.76,.52),(0,.72,.72),(0,.84,.92),(0,1.0,1.0)],[.032,.028,.024,.022])]);s.add(T,fur_,s.chain(['tail0','tail1'],[(0,.76,.52),(0,.74,.78),(0,1.0,1.0)]));Q=tubes([([(0,.98,1.0),(math.cos(a)*.07,1.10,1.02+math.sin(a)*.07),(math.cos(a+.8)*.05,1.24,1.02)],[.030,.040,.004]) for a in np.arange(7)*.9]);s.add(Q,tubepaint(Q,0x4ad8a8,stripe=None,tip=0xeafff4),s.r('tail1'));return s
def jaguar():
    s=quad('jaguar',h=.58,hd=(0,.84,-.64));f=pelt(0x33203c,0x5a3a5e,.40,spots=0xff9a1f,glow=1.,streak=.05)
    s.add(Prims().ell((0,.63,-.24),(.175,.185,.25),k=0).ell((0,.61,.12),(.150,.155,.32),k=.12).ell((0,.62,.38),(.165,.175,.19),k=.10).cone((0,.68,-.36),(0,.80,-.56),.135,.105,k=.10),f,s.b('body','chest',(0,.6,.12),(0,.6,-.20)));legs(s,f,h=.58,r=(.092,.060,.052),paw=(.080,.046,.110),claw=0xffb030)
    s.add(Prims().ell((0,.865,-.68),(.110,.105,.120),k=0).ell((0,.825,-.79),(.070,.052,.070),k=.05).ell((0,.915,-.73),(.090,.030,.06),k=.04).ell((.085,.965,-.63),(.036,.052,.022),k=.02).ell((-.085,.965,-.63),(.036,.052,.022),k=.02),lambda x:(lambda o:(mix(o[0],0xff9a1f,(np.abs(np.abs(x['P'][:,0])-.035-.4*np.maximum(0,.90-x['P'][:,1]))<.008)&(x['P'][:,2]<-.72)),np.maximum(o[1],((np.abs(np.abs(x['P'][:,0])-.035-.4*np.maximum(0,.90-x['P'][:,1]))<.008)&(x['P'][:,2]<-.72))*1.)))(f(x)),s.r('head'));s.add(Prims().ell((0,.782,-.765),(.054,.028,.066),k=0),flat(0x4a2f52),s.r('jaw'))
    s.add(tubes([([(q*.028,.81,-.84),(q*.030,.755,-.845)],[.011,.003]) for q in(-1,1)],3),flat(0xfff4d8),s.r('head'))
    for q in(-1,1): s.eye((q*.054,.888,-.775),.025,(q*.25,.0,-1),0xffd23a,glow=1.,white=0xffe890)
    T=tubes([([(0,.66,.52),(0,.56,.74),(0,.66,.96),(0,.86,1.08)],[.036,.032,.030,.022])]);s.add(T,f,s.chain(['tail0','tail1'],[(0,.66,.52),(0,.60,.80),(0,.86,1.08)]));Q=tubes([([(0,.84,1.07),(math.cos(a)*.06,.96,1.08+math.sin(a)*.06),(math.cos(a+1)*.03,1.12,1.10)],[.030,.034,.003]) for a in np.arange(6)*1.05]);s.add(Q,lambda x:(mix(fill(len(x['P']),0xff7a1f),0xffe070,x['P'][:,1]>.98),np.full(len(x['P']),1.)),s.r('tail1'));return s
def bull():
    s=quad('bull',h=.68,l=.40,sp=.19,hd=(0,.88,-.62));st=lambda x:mix(pelt(0x5a5f70,streak=.06)(x),0x3a3e4c,(tri(x['P'][:,2]*4.2+.15*x['P'][:,1])<.045)|(tri(x['P'][:,1]*4.6)<.05))
    s.add(Prims().ell((0,.80,-.22),(.255,.270,.30),k=0).ell((0,.72,.14),(.205,.205,.32),k=.12).ell((0,.72,.38),(.200,.205,.19),k=.10).ell((0,1.0,-.24),(.13,.10,.18),k=.10),st,s.b('body','chest',(0,.6,.12),(0,.6,-.20)));legs(s,st,h=.68,sp=.19,r=(.115,.070,.062),paw=(.082,.060,.090),claw=None)
    s.add(Prims().ell((0,.90,-.62),(.135,.150,.155),k=0).ell((0,.80,-.77),(.085,.085,.095),k=.06).ell((0,.98,-.60),(.15,.06,.08),k=.05).cone((.12,.94,-.56),(.24,.93,-.52),.04,.016,k=.03).cone((-.12,.94,-.56),(-.24,.93,-.52),.04,.016,k=.03),lambda x:mix(st(x),0xff8a2a,(np.hypot(np.abs(x['P'][:,0])-.036,(x['P'][:,1]-.80)*.9)<.017)&(x['P'][:,2]<-.82)),s.r('head'));s.add(Prims().ell((0,.725,-.735),(.060,.030,.075),k=0),flat(0x4a4e5c),s.r('jaw'))
    s.add(tubes([([(q*.11,1.0,-.62),(q*.30,1.04,-.62),(q*.40,1.14,-.74),(q*.36,1.22,-.92)],[.055,.048,.034,.005]) for q in(-1,1)],10),lambda x:mix(fill(len(x['P']),0xc8ccd8),0xffb060,ss(1.12,1.2,x['P'][:,1])),s.r('head'),name='horn')
    s.add(Prims().ell((0,1.02,-.70),(.085,.10,.035),k=0),lambda x:crest(fill(len(x['P']),0x9aa0b0),x,'butterfly',0xffb060,(0,1.02),.07,back=False),s.r('head'),soft=False)
    for q in(-1,1): s.eye((q*.092,.935,-.735),.024,(q*.45,.0,-1),0xffa030,glow=1.,white=0xffd890)
    for z,y,w in((-.40,.98,.24),(-.18,1.04,.27),(.06,.95,.23),(.28,.93,.21)): s.add(boxsdf((0,y,z),(w,.030,.105),rot(-.10,0,0),.02),lambda x,z=z:mix(fill(len(x['P']),0x9aa0b0),0xf0c22c,(np.abs(np.abs(x['P'][:,2]-z)-.082)<.012)),s.r('chest' if z<0 else 'body'),soft=False,name='plate')
    s.add(tubes([([(q*.0,.86,.55),(0,.66,.68),(0,.44,.70)],[.026,.018,.014]) for q in(1,)]),st,s.chain(['tail0','tail1'],[(0,.86,.55),(0,.62,.68),(0,.40,.70)]));Q=tubes([([(0,.46,.70),(math.cos(a)*.04,.36,.70+math.sin(a)*.04),(0,.24,.70)],[.018,.026,.004]) for a in np.arange(6)*1.05]);s.add(Q,lambda x:(mix(fill(len(x['P']),0xff7a1f),0xffe070,x['P'][:,1]<.32),np.full(len(x['P']),.9)),s.r('tail1'));return s
def hound():
    s=quad('hound',h=.64,hd=(0,.98,-.62));f=pelt(0x3a2a58,0x5a4488,.46,streak=.08)
    s.add(Prims().ell((0,.70,-.24),(.165,.205,.24),k=0).ell((0,.68,.12),(.120,.135,.32),k=.12).ell((0,.68,.38),(.145,.165,.17),k=.10).cone((0,.78,-.34),(0,.94,-.54),.125,.095,k=.10),f,s.b('body','chest',(0,.6,.12),(0,.6,-.20)));legs(s,f,h=.64,r=(.082,.050,.042),paw=(.062,.042,.095))
    s.add(Prims().ell((0,1.0,-.66),(.100,.095,.120),k=0).cone((0,.965,-.74),(0,.945,-.90),.062,.040,k=.04).ell((0,1.045,-.71),(.080,.030,.06),k=.04).cone((.066,1.06,-.62),(.105,1.24,-.56),.045,.008,k=.02).cone((-.066,1.06,-.62),(-.105,1.24,-.56),.045,.008,k=.02),lambda x:mix(f(x),0x140c18,(np.hypot(x['P'][:,0]/.028,(x['P'][:,1]-.965)/.022)<1)&(x['P'][:,2]<-.90)),s.r('head'));s.add(Prims().cone((0,.905,-.72),(0,.895,-.88),.040,.024,k=0),flat(0x4a3570),s.r('jaw'))
    s.add(tubes([([(q*.028,.93,-.86-.03*i),(q*.028,.89,-.865-.03*i)],[.009,.002]) for q in(-1,1) for i in(-2,0)],3),flat(0xffffff),s.r('head'))
    for q in(-1,1): s.eye((q*.052,1.015,-.755),.022,(q*.3,.0,-1),0xe8c8ff,glow=1.,white=0xf4e8ff)
    G=lambda x:(mix(fill(len(x['P']),0x8a4ae0),0xe8d0ff,np.sin(x['P'][:,1]*40+x['P'][:,2]*30)>.4),np.full(len(x['P']),.9))
    M=Tubes();rs=np.random.RandomState(5)
    for i in range(34): t=i/33;z=lerp(-.58,.50,t);y=lerp(1.06,.80,min(1,t*2.2));l=lerp(.24,.10,t)*(.8+.5*rs.rand());x0=rs.normal(0,.035);M.add([(x0,y-.02,z),(x0*1.6,y+l*.55,z+l*.5),(x0*1.2,y+l*.95,z+l*1.25)],[.036,.030,.003],6)
    M.done();s.add(M,G,s.b('body','chest',(0,.6,.12),(0,.6,-.20)),name='flame')
    T=tubes([([(0,.72,.50),(0,.78,.70),(0,.98,.86),(0,1.2,.84)],[.040,.060,.052,.004]),([(0,.72,.50),(.05,.74,.72),(.08,.88,.92),(.05,1.05,.98)],[.030,.045,.040,.003])]);s.add(T,G,s.chain(['tail0','tail1'],[(0,.72,.50),(0,.80,.74),(0,1.2,.88)]))
    c=curve([(math.sin(a)*.15,.86-.05*math.cos(a),-.44-math.cos(a)*.10) for a in np.linspace(0,2*math.pi,14)],40);C_=Tubes()
    for i in range(0,40,2): C_.add([c[i],c[(i+1)%40]],.020,1)
    C_.done();s.add(C_,flat(0xa8acb8),s.r('chest'),name='chain');return s
def raccoon():
    s=quad('raccoon',h=.50,l=.32,sp=.15,hd=(0,.80,-.46),tl=(0,.55,.40));f=pelt(0x7a7078,0xd8ccb8,.36,dark=0x4a434c)
    s.add(Prims().ell((0,.54,-.16),(.180,.185,.22),k=0).ell((0,.54,.16),(.200,.200,.26),k=.12).cone((0,.62,-.26),(0,.74,-.40),.14,.12,k=.10),f,s.b('body','chest',(0,.6,.12),(0,.6,-.16)));legs(s,lambda x:mix(f(x),0x35303a,x['P'][:,1]<.22),h=.50,l=.30,sp=.14,r=(.085,.055,.046),paw=(.066,.040,.092),claw=0x2a2428)
    def hp(x):
        P=x['P'];o=mix(f(x),0xf0e6d4,(P[:,1]<.765)|(np.abs(P[:,1]-.875-.25*np.abs(P[:,0]))<.016));m=(np.hypot((np.abs(P[:,0])-.066)/.070,(P[:,1]-.822+.30*(np.abs(P[:,0])-.06))/.036)<1)&(P[:,2]<-.42);o=mix(o,0x241c22,m);return mix(o,0x140c10,(np.hypot(P[:,0]/.026,(P[:,1]-.778)/.020)<1)&(P[:,2]<-.65))
    s.add(Prims().ell((0,.83,-.50),(.150,.125,.130),k=0).cone((0,.785,-.58),(0,.772,-.67),.060,.030,k=.05).ell((.10,.945,-.46),(.046,.055,.025),k=.02).ell((-.10,.945,-.46),(.046,.055,.025),k=.02),hp,s.r('head'));s.add(Prims().ell((0,.735,-.60),(.040,.020,.055),k=0),flat(0xe8dcc8),s.r('jaw'))
    for q in(-1,1): s.eye((q*.062,.826,-.612),.024,(q*.3,.0,-1),0xffb030,glow=.7)
    K=Prims().ell((0,.68,-.33),(.165,.075,.145),k=0).cone((.05,.66,-.45),(.03,.50,-.50),.05,.012,k=.03).cone((-.02,.66,-.45),(-.05,.52,-.50),.05,.012,k=.03);s.add(K,lambda x:mix(cloth(0xb8242e)(x),0xfff0d0,np.sin(x['P'][:,0]*60)*np.sin(x['P'][:,1]*60)>.7),s.r('chest'),name='bandana')
    T=tubes([([(0,.55,.36),(0,.56,.58),(0,.74,.80),(0,1.02,.86),(0,1.16,.78)],[.050,.090,.115,.095,.012])],12);s.add(T,lambda x:(lambda t:mix(fill(len(t),0x8a7e86),0x2c262e,((t*7)%1<.45)))(T.full(x['P'])[3]),s.chain(['tail0','tail1'],[(0,.55,.36),(0,.68,.72),(0,1.16,.86)]));return s
def iguana():
    s=quad('iguana',h=.36,l=.36,sp=.24,hd=(0,.50,-.62),tl=(0,.36,.46));sc=cells((0x4a9a34,0x3f8a2e,0x62b040,0x357a2a),0x24501c,26,.10,3)
    f=lambda x:mix(sc(x),0xd8e08a,ss(.30,.24,x['P'][:,1])*(x['N'][:,1]<.1));s.add(Prims().ell((0,.38,-.20),(.175,.135,.25),k=0).ell((0,.36,.14),(.200,.145,.32),k=.12).ell((0,.36,.40),(.130,.115,.16),k=.10).cone((0,.42,-.38),(0,.48,-.54),.120,.100,k=.08),f,s.b('body','chest',(0,.6,.12),(0,.6,-.20)))
    legs(s,f,h=.36,l=.34,sp=.25,r=(.072,.052,.042),paw=(.066,.030,.095),claw=0x2a2a1a)
    s.add(Prims().ell((0,.515,-.64),(.105,.085,.125),k=0).ell((0,.485,-.77),(.066,.048,.075),k=.05).ell((.065,.565,-.66),(.034,.026,.045),k=.03).ell((-.065,.565,-.66),(.034,.026,.045),k=.03),f,s.r('head'));s.add(Prims().ell((0,.435,-.72),(.062,.024,.110),k=0),flat(0xb8d060),s.r('jaw'));s.add(Prims().ell((0,.36,-.62),(.022,.125,.095),k=0),lambda x:mix(fill(len(x['P']),0xf0b82a),0xd8622a,tri(x['P'][:,1]*14)<.3),s.r('head'),name='dewlap')
    for q in(-1,1): s.eye((q*.088,.552,-.690),.024,(q*1.,.1,-.5),0xf0a020,glow=.4)
    L=Leaves()
    for i in range(19): t=i/18;z=lerp(-.60,.62,t);y=.52-.10*ss(0,.25,t)-.03*ss(.6,1,t)+.01;h_=lerp(.10,.17,math.sin(min(1,t*1.6)*math.pi))*(1-.5*t);L.add((0,y-.03,z),(0,y+h_,z+.07),.030,.010,n=(1,0,0))
    L.done();s.add(L,leafpaint(L,[0xf0c83a,0xe89a2a]),s.b('body','chest',(0,.6,.12),(0,.6,-.20)),name='crest')
    T=tubes([([(0,.36,.40),(.02,.28,.68),(-.06,.16,1.0),(.06,.08,1.32),(.02,.07,1.55)],[.105,.080,.055,.030,.005])],14);s.add(T,lambda x:mix(f(x),0x2a5a20,tri(T.full(x['P'])[3]*8)<.22),s.chain(['tail0','tail1'],[(0,.36,.40),(0,.22,.80),(0,.07,1.5)]))
    Q=Leaves();rs=np.random.RandomState(4)
    for i in range(26): a=rs.uniform(-1.1,1.1);z=rs.uniform(-.30,.34);p=A3(math.sin(a)*.17,.37+math.cos(a)*.13,z);d=A3(math.sin(a)+rs.normal(0,.5),.9,rs.normal(.3,.5));d/=np.linalg.norm(d);Q.add(p,p+d*(.11+.05*rs.rand()),.028,.007,n=(rs.normal(),0,1))
    Q.done();s.add(Q,leafpaint(Q,[0x76b83a,0x4a8a24,0x9ad84a]),s.b('body','chest',(0,.6,.12),(0,.6,-.20)),name='garden');return s
def caiman():
    s=quad('caiman',h=.30,l=.40,sp=.26,hd=(0,.36,-.56),tl=(0,.30,.52));sc=cells((0x2f5a4a,0x274d40,0x3a6a56,0x20443a),0x12261f,22,.12,5)
    f=lambda x:mix(sc(x),0xb8c8a0,ss(.22,.17,x['P'][:,1])*(x['N'][:,1]<.1));s.add(Prims().ell((0,.31,-.20),(.215,.130,.28),k=0).ell((0,.30,.16),(.235,.135,.36),k=.12).ell((0,.30,.46),(.140,.110,.18),k=.10).cone((0,.32,-.40),(0,.34,-.56),.155,.125,k=.08),f,s.b('body','chest',(0,.6,.12),(0,.6,-.20)));legs(s,f,h=.30,l=.38,sp=.28,r=(.070,.052,.044),paw=(.070,.030,.095),claw=0xc8ffe4)
    s.add(Prims().ell((0,.375,-.62),(.140,.080,.135),k=0).cone((0,.350,-.70),(0,.335,-1.02),.095,.060,k=.05).ell((.078,.440,-.62),(.040,.034,.052),k=.03).ell((-.078,.440,-.62),(.040,.034,.052),k=.03).ell((0,.375,-1.03),(.046,.028,.034),k=.03),f,s.r('head'));s.add(Prims().cone((0,.275,-.62),(0,.272,-1.00),.085,.048,k=0),lambda x:mix(f(x),0xc8d0a8,x['P'][:,1]<.27),s.r('jaw'))
    s.add(tubes([([(q*lerp(.075,.050,i/6),.305,-.72-.045*i),(q*lerp(.078,.052,i/6),.262,-.72-.045*i)],[.012,.002]) for q in(-1,1) for i in range(7)],3),flat(0xffffff),s.r('head'),name='teeth')
    for q in(-1,1): s.eye((q*.092,.452,-.655),.022,(q*.8,.15,-.8),0x7affc0,glow=1.)
    L=Leaves();rs=np.random.RandomState(9)
    for i in range(46): t=rs.rand();z=lerp(-.42,.60,t);x0=rs.normal(0,.075);h_=(.16+.16*rs.rand())*(1-1.8*abs(x0))*(1-.45*t);L.add((x0,.38,z),(x0*2.1,.42+h_,z+.10+.10*rs.rand()),.032,.026,n=(rs.normal(),0,1))
    L.done()
    def cr(x): d1,d2,i,uv=L.full(x['P']);t=ss(-.6,.9,uv[:,1])[:,None];o=C(0x1fa870)*(1-t)+C(0xb8ffe0)*t;o=mix(o,0xf0fff8,np.abs(uv[:,0]+.25)<.10);return mix(o,INK,np.clip(1-(d2-d1)/.005,0,1)*.7),np.full(len(o),.45)
    s.add(L,cr,s.b('body','chest',(0,.6,.12),(0,.6,-.20)),name='crystal');T=tubes([([(0,.30,.50),(.02,.26,.80),(-.05,.18,1.14),(.03,.12,1.50)],[.110,.086,.056,.008])],14);W=s.chain(['tail0','tail1'],[(0,.30,.50),(0,.24,.92),(0,.12,1.5)]);s.add(T,f,W);Q=Leaves()
    for i in range(12): z=.62+i*.075;y=lerp(.38,.14,i/11);Q.add((0,y-.02,z),(0,y+lerp(.15,.06,i/11),z+.08),.028,.018,n=(1,0,0))
    Q.done();s.add(Q,lambda x:(mix(fill(len(x['P']),0x2fc890),0xc8ffe4,np.sin(x['P'][:,1]*70)>.4),np.full(len(x['P']),.4)),W);return s
def frog():
    s=quad('frog',h=.40,l=.30,sp=.24,hd=(0,.62,-.34),tl=(0,.30,.40));G=pelt(0x4aa83a,0xe8f0a8,.34,dark=0x2f7a2a,back=0x2f8a34,yb=.70)
    s.add(Prims().ell((0,.44,.06),(.30,.27,.36),k=0).ell((0,.52,-.18),(.27,.24,.24),k=.14),lambda x:crest(G(x),x,'spiral',0xf0e060,(0,.52),.15),s.b('body','chest',(0,.6,.12),(0,.6,-.20)))
    s.add(Prims().ell((0,.62,-.36),(.275,.150,.200),k=0).ell((.165,.77,-.36),(.085,.085,.085),k=.05).ell((-.165,.77,-.36),(.085,.085,.085),k=.05),lambda x:mix(G(x),0x1f4a1c,(np.abs(x['P'][:,1]-.575-.10*np.abs(x['P'][:,0]))<.006)&(x['P'][:,2]<-.30)),s.r('head'));s.add(Prims().ell((0,.52,-.36),(.250,.075,.185),k=0),flat(0xe8f0a8),s.r('jaw'))
    for q in(-1,1): s.eye((q*.180,.785,-.395),.068,(q*.55,.12,-1),0xf6c81e,slit=.55,glow=.25)
    for q,n in((1,'R'),(-1,'L')):
        s.add(Prims().ell((q*.27,.30,.26),(.115,.165,.235),rot(.5,0,0),k=0).cone((q*.30,.20,.36),(q*.36,.10,.10),.085,.050,k=.05),G,s.b('body','B'+n,(q*.1,.3,.2),(q*.26,.3,.2)));s.add(tubes([([(q*.36,.09,.12),(q*.40,.04,-.06),(q*(.40+.08*j),.025,-.24+.03*abs(j))],[.050,.034,.030]) for j in(-1,0,1)]+[([(q*(.40+.08*j),.025,-.24+.03*abs(j)),(q*(.40+.08*j),.025,-.26+.03*abs(j))],[.042,.042]) for j in(-1,0,1)]),G,s.r('B'+n+'2'))
        s.add(Prims().cone((q*.20,.42,-.28),(q*.27,.22,-.30),.075,.050,k=0).cone((q*.27,.22,-.30),(q*.27,.05,-.38),.050,.040,k=.02),G,s.b('chest','F'+n,(q*.18,.45,-.28),(q*.22,.34,-.28)));s.add(tubes([([(q*.27,.045,-.38),(q*(.27+.07*j),.025,-.50+.02*abs(j)),(q*(.27+.07*j),.025,-.52+.02*abs(j))],[.032,.026,.040]) for j in(-1,0,1)]),G,s.r('F'+n+'2'))
    return s
def ibis():
    s=bird('ibis',1.15);R0=0xe0301e
    s.add(Prims().ell((0,0,.02),(.115,.125,.30),k=0).cone((0,.03,-.20),(0,.20,-.36),.075,.042,k=.08).cone((0,.20,-.36),(0,.22,-.46),.042,.052,k=.03),pelt(R0,0xff8a3a,-.04,dark=0xa81a1a),s.b('body','head',(0,.05,-.20),(0,.15,-.34)));s.add(tubes([([(0,.225,-.48),(0,.22,-.62),(0,.13,-.78),(0,.02,-.84)],[.026,.020,.014,.004])],10),lambda x:mix(fill(len(x['P']),0x3a2028),0xe88a5a,x['P'][:,2]>-.60),s.r('head'))
    for q in(-1,1): s.eye((q*.040,.240,-.485),.016,(q*1,.0,-.6),0xffe060,glow=.8);wing(s,q,[(0x1a1420,0x5a1420),(0xc8202a,0xff6a2a),(0xff5a2a,0xffc83a)],[(13,.42,.62,.050,1.,-.004),(11,.28,.40,.050,1.,.012),(9,.15,.22,.046,1.,.026)],(.06,.05,-.10),(.52,.12,-.20),(1.02,.07,-.02),('WR','WR2') if q>0 else ('WL','WL2'))
    L=Leaves();[L.add((x*.02,.0,.24),(x*.085,-.03,.62-abs(x)*.02),.040,.010,n=(0,1,0)) for x in range(-3,4)];L.done();s.add(L,leafpaint(L,[0xc8202a,0xff6a2a]),s.r('tail0'));s.add(tubes([([(q*.05,-.10,.08),(q*.05,-.14,.34),(q*.05,-.12,.66)],[.018,.012,.009]) for q in(-1,1)]),flat(0xe88a6a),s.r('legs'));return s
def frigate(kind='raptor',cols=((0x14162c,0x2a3a8a),(0x232a55,0xffd23a),(0x3a4680,0xfff0a0)),body=0x1c2140,belly=0xf4f0e0,throat=0xffd23a,beak=0xd8dce8,glow=.0):
    s=bird(kind,1.25);s.add(Prims().ell((0,0,.02),(.130,.130,.32),k=0).cone((0,.04,-.22),(0,.12,-.38),.095,.075,k=.08).ell((0,.13,-.42),(.075,.070,.090),k=.04),pelt(body,belly,-.05,streak=.05),s.b('body','head',(0,.05,-.20),(0,.12,-.34)));s.add(Prims().ell((0,.035,-.36),(.060,.075,.085),k=0),lambda x:(fill(len(x['P']),throat),np.full(len(x['P']),glow)),s.r('head'));s.add(tubes([([(0,.135,-.48),(0,.130,-.64),(0,.115,-.70),(0,.065,-.71)],[.030,.018,.016,.003])],8),flat(beak),s.r('head'))
    for q in(-1,1): s.eye((q*.056,.158,-.455),.018,(q*1,.0,-.6),0xffe060,glow=1.);wing(s,q,cols,[(15,.30,.66,.046,1.05,-.004),(12,.20,.36,.046,1.,.012),(9,.12,.20,.042,1.,.026)],(.07,.06,-.10),(.58,.16,-.26),(1.25,.06,-.02),('WR','WR2') if q>0 else ('WL','WL2'))
    L=Leaves()
    for x in(-1,1): [L.add((x*.02,.0,.26),(x*(.10+.05*i),-.02,.92-.13*i),.040,.010,n=(0,1,0)) for i in range(3)]
    L.done();s.add(L,leafpaint(L,[cols[0][0],cols[1][1] if glow else cols[0][1]]),s.r('tail0'));return s
def raptor(): return frigate(glow=.8)
def goldbird(): return frigate('goldbird',((0xa8701a,0xffd860),(0xe8a82a,0xfff0b0),(0xffd050,0xfffbe8)),0xf4ead0,0xfffdf4,0xe0342a,0xe8b040,.0)
def hummingbird():
    s=bird('hummingbird',.95);G=pelt(0x2f9a5a,0xf0f8e8,-.05,dark=0x1f6a4a)
    s.add(Prims().ell((0,0,.02),(.125,.130,.27),k=0).ell((0,.13,-.28),(.100,.095,.105),k=.08),G,s.b('body','head',(0,.05,-.14),(0,.12,-.26)));s.add(Prims().ell((0,.055,-.30),(.082,.062,.075),k=0),lambda x:(mix(fill(len(x['P']),0xe02a8a),0xff9ad0,np.sin(x['P'][:,0]*110)*np.sin(x['P'][:,1]*110)>.2),np.full(len(x['P']),.25)),s.r('head'));s.add(tubes([([(0,.135,-.36),(0,.125,-.60),(0,.10,-.80)],[.018,.011,.003])],6),flat(0x241c28),s.r('head'))
    for q in(-1,1): s.eye((q*.074,.155,-.330),.022,(q*1,.0,-.6),0x2a1a10,white=0x2a1a10,slit=.9);wing(s,q,[(0x5a2a9a,0x2fd8c0),(0x7a4ac8,0x8aecd0),(0x3aa85a,0xb8f06a)],[(12,.24,.52,.046,1.1,-.004),(10,.16,.30,.044,1.,.012),(7,.10,.16,.040,1.,.024)],(.07,.05,-.06),(.38,.16,-.16),(.80,.14,.0),('WR','WR2') if q>0 else ('WL','WL2'))
    L=Leaves();[L.add((x*.02,-.01,.20),(x*.075,-.06,.66-abs(x)*.05),.040,.010,n=(0,1,0)) for x in range(-3,4)];L.done();s.add(L,leafpaint(L,[0x5a2a9a,0x2fc8b0,0x3aa85a]),s.r('tail0'));return s
def rooster():
    s=bird('rooster',.70);s.add(Prims().ell((0,0,.02),(.165,.175,.27),k=0).cone((0,.08,-.16),(0,.34,-.30),.120,.070,k=.08).ell((0,.38,-.33),(.075,.080,.085),k=.04),lambda x:mix(pelt(0xa8401a,0x2a1a20,-.04,dark=0x6a2010)(x),0xf0a828,ss(.10,.22,x['P'][:,1])),s.b('body','head',(0,.15,-.16),(0,.30,-.28)));s.add(tubes([([(0,.385,-.40),(0,.375,-.48),(0,.335,-.50)],[.032,.020,.003])],5),flat(0xf0c040),s.r('head'))
    L=Leaves();[L.add((0,.42,-.40+.055*i),(0,.56-.035*abs(i-2),-.39+.060*i),.034,.014,n=(1,0,0)) for i in range(5)];L.add((0,.33,-.40),(0,.20,-.41),.032,.016,n=(1,0,0));L.done();s.add(L,flat(0xe0202a),s.r('head'),name='comb')
    for q in(-1,1): s.eye((q*.058,.405,-.375),.018,(q*1,.0,-.6),0xffb020,glow=.8);wing(s,q,[(0x1f5a4a,0x3fb88a),(0xc85a1a,0xf0b030)],[(9,.26,.40,.050,.8,-.004),(8,.16,.24,.050,.8,.012)],(.12,.08,-.08),(.36,.12,-.08),(.66,.06,.04),('WR','WR2') if q>0 else ('WL','WL2'))
    T=Leaves();rs=np.random.RandomState(2)
    for i in range(15): a=lerp(-.55,.55,i/14);h_=.62+.16*rs.rand()-.3*abs(a);T.add((a*.10,.06,.22),(a*.5,.06+h_*.8,.30+h_*.62),.046,.010,n=(1 if a>0 else -1,.2,.3))
    T.done();s.add(T,leafpaint(T,[0x1f6a5a,0x2a4a8a,0x3a9a5a]),s.r('tail0'));N=tubes([([(math.cos(a)*.08,.32,-.28+math.sin(a)*.07),(math.cos(a)*.13,.16,-.20+math.sin(a)*.12)],[.026,.004]) for a in np.arange(16)*.4],4);s.add(N,tubepaint(N,0xf0a020,stripe=None,tip=0xffe070),s.r('head'));s.add(tubes([([(q*.07,-.14,.04),(q*.08,-.26,.08),(q*.08,-.40,.02)],[.045,.020,.018]) for q in(-1,1)]+[([(q*.08,-.40,.02),(q*(.08+j*.05),-.42,-.10)],[.016,.008]) for q in(-1,1) for j in(-1,0,1)]),flat(0xe8a830),s.r('legs'));return s
def moth():
    s=bird('moth',1.0);s.add(Prims().ell((0,.02,-.12),(.110,.110,.130),k=0).ell((0,-.02,.10),(.090,.085,.20),k=.08).ell((0,.05,-.27),(.075,.070,.070),k=.05),lambda x:mix(pelt(0xe8e4f4,streak=.10)(x),0x6a4aa8,tri(x['P'][:,2]*9)<.20),s.b('body','head',(0,.05,-.14),(0,.05,-.24)));F_=tubes([([(math.cos(a)*.07,.03+math.sin(a)*.07,-.16),(math.cos(a)*.15,.05+math.sin(a)*.14,-.12)],[.026,.004]) for a in np.arange(22)*.286],3);s.add(F_,tubepaint(F_,0xf4f0ff,stripe=None,tip=0xc8b8f0),s.r('body'))
    for q in(-1,1):
        s.eye((q*.055,.07,-.315),.030,(q*.7,.0,-1),0xb890ff,glow=1.,white=0x9a6ae0,slit=.1);s.add(tubes([([(q*.03,.11,-.30),(q*.12,.24,-.38),(q*.26,.30,-.36)],[.012,.010,.005])]+[([(q*lerp(.08,.25,i/6),lerp(.19,.30,i/6),-.37),(q*lerp(.08,.25,i/6)+q*.02,lerp(.19,.30,i/6)+.06,-.40)],[.007,.003]) for i in range(7)],5),flat(0xf4f0ff),s.r('head'))
        n=('WR','WR2') if q>0 else ('WL','WL2');a=lambda *p:A3(p[0]*q,p[1],p[2])
        def sheet(o,P,q=q):
            x=P[:,0]*q;z=P[:,2];up=(np.hypot((x-.58)/.56,(z+.18+.30*(x-.3)*-.4)/.32)-1)*.30;lo=(np.hypot((x-.40)/.36,(z-.26)/.34)-1)*.30;return np.minimum(up,lo)+.012*np.sin(np.arctan2(z,x-.4)*16)
        def fn(P,q=q,sheet=sheet): d=sheet(None,P);x=P[:,0]*q;return np.maximum(np.maximum(d*.8,np.abs(P[:,1]-.03-.10*x*x)-.011),.04-x)
        def pt(x_,q=q,sheet=sheet): P=x_['P'];d=sheet(None,P);x=P[:,0]*q;z=P[:,2];o=fill(len(P),0xdcd6f4);o=mix(o,0xb8a8ec,ss(.35,.9,x));o=mix(o,0x4a3a98,(d>-.045));o=mix(o,0xf4eaff,(np.abs(d+.055)<.010));e=np.hypot(x-.66,z+.20);o=mix(o,0x4a3a98,(e<.120));m=(e<.098)&(np.hypot(x-.70,z+.20)>.082);o=mix(o,0xfff4c8,m);e2=np.hypot(x-.42,z-.32);o=mix(o,0x6a4ac0,e2<.075);o=mix(o,0xfff4c8,e2<.038);o=mix(o,0x9a88d8,(tri(np.arctan2(z,x)*3.2)<.05)&(x>.12)&(e>.13)&(e2>.09));return o,(m|(e2<.038))*1.
        s.add(fn,pt,s.chain(n,[a(.05,0,0),a(.45,0,0),a(1.1,0,0)],.3),lo=np.minimum(a(.0,-.04,-.62),a(1.2,-.04,-.62)),hi=np.maximum(a(.0,.24,.66),a(1.2,.24,.66)),name='wing')
    return s
def turtle():
    s=swim('turtle',.3);sk=cells((0x2f8a98,0x2a7a8a,0x3f9aa8),0xc8e8d8,17,.10,4)
    def shell(x):
        P=x['P'];u=P[:,0]/.40;v=(P[:,2]-.04)/.50;q=cells((0x4a7a3a,0x3f6e34,0x5a8a44),0xe0cc90,5.4,.12,12)(dict(x,P=np.stack([P[:,0],P[:,1]*0,P[:,2]],1)));rim=np.hypot(u,v);o=mix(q,0x6a8a4a,rim>.86);o=mix(o,0xe0cc90,(np.abs(rim-.86)<.020)|((rim>.86)&(tri(np.arctan2(u,v)*3.5)<.12)));return mix(o,0xf0e2b8,P[:,1]<.0)
    s.add(Prims().ell((0,.05,.04),(.42,.20,.52),k=0).ell((0,.02,.04),(.46,.05,.56),k=.05),shell,s.r('body'),name='shell');s.add(Prims().ell((0,-.05,.02),(.36,.10,.46),k=0),flat(0xf0e2b8),s.r('body'))
    s.add(Prims().cone((0,.02,-.42),(0,.07,-.60),.095,.085,k=0).ell((0,.095,-.68),(.095,.088,.115),k=.05).cone((0,.075,-.76),(0,.045,-.81),.035,.012,k=.03),sk,s.b('body','head',(0,0,-.40),(0,0,-.52)))
    for q in(-1,1):
        s.eye((q*.072,.115,-.735),.024,(q*1,.0,-.7),0x1a2a30,slit=.7,glow=.0);n=('FR','FR2') if q>0 else ('FL','FL2');s.add(Prims().cone((q*.32,-.01,-.28),(q*.62,-.03,-.26),.075,.075,k=0).ell((q*.80,-.05,-.08),(.12,.024,.30),rot(0,q*.62,0),k=.06),sk,s.chain(n,[(q*.3,0,-.28),(q*.6,0,-.26),(q*.95,0,0)]));s.add(Prims().ell((q*.36,-.03,.50),(.10,.024,.20),rot(0,-q*.6,0),k=0),sk,s.r('tail0'))
    s.add(Prims().cone((0,.0,.52),(0,-.02,.70),.040,.008,k=0),sk,s.r('tail0'));cv=Tubes();rs=np.random.RandomState(3)
    for c in((.16,.20,.20),(-.20,.18,-.06),(.08,.22,-.20)):
        for i in range(5): d=A3(rs.normal(0,.5),1,rs.normal(0,.5));d/=np.linalg.norm(d);cv.add([A3(*c),A3(*c)+d*.07,A3(*c)+d*.15+A3(rs.normal(0,.03),0,rs.normal(0,.03))],[.022,.016,.010],4)
    cv.done();s.add(cv,flat(0xf0583a),s.r('body'),name='coral');return s
def manta():
    s=swim('manta',1.1)
    def d2(P): x=np.abs(P[:,0]);z=P[:,2];w=np.interp(x,[0,.18,.5,.85,1.1,1.25],[.46,.46,.34,.17,.07,.0]);c=np.interp(x,[0,.5,1.25],[.0,.02,.22]);return (np.abs(z-c)-w)*.7
    def fn(P): x=np.abs(P[:,0]);e=d2(P);t=np.interp(x,[0,.2,.5,1.2],[.135,.105,.045,.012])*np.sqrt(np.clip(-e/.20,0,1));return np.where(e>0,np.hypot(e,np.abs(P[:,1])),np.abs(P[:,1])-t)*.8
    def pt(x_):
        P=x_['P'];x=np.abs(P[:,0]);z=P[:,2];o=fill(len(P),0x24386a);o=mix(o,0x1a2850,ss(.1,1.,x));top=x_['N'][:,1]>-.1;g=np.zeros(len(P))
        L1=np.abs(np.hypot(x-.34,z-.02)-.15)<.012;L2=np.abs(z-.02-.10*np.sin(x*9)-.10*x)<.010;L3=(np.hypot((x*6)%1-.5,((z+.5)*6)%1-.5)<.10)&(x>.5);sp=np.abs(((np.hypot(x-.34,z-.02)*12-np.arctan2(z-.02,x-.34)/6.283))%1-.5)<.13;m=((L1|(L2&(x>.52))|L3|(sp&(np.hypot(x-.34,z-.02)<.12))))&top;o=mix(o,0x7af0ff,m);g=m*1.;o=mix(o,0xe8f4ff,~top);o=mix(o,0x6a7aa0,(~top)&(x<.16)&(tri(z*14)<.25)&(z<.0)&(z>-.30));return o,g
    s.add(fn,pt,lambda P:(lambda t,u:s.W(P,body=1-t,FR=t*(1-u)*(P[:,0]>0),FR2=t*u*(P[:,0]>0),FL=t*(1-u)*(P[:,0]<=0),FL2=t*u*(P[:,0]<=0)))(ss(.14,.34,np.abs(P[:,0])),ss(.48,.76,np.abs(P[:,0]))),lo=A3(-1.28,-.17,-.50),hi=A3(1.28,.17,.60),name='wings')
    for q in(-1,1): s.add(Prims().cone((q*.17,.0,-.42),(q*.13,-.02,-.66),.052,.024,k=0),lambda x:mix(fill(len(x['P']),0x24386a),0xe8f4ff,x['P'][:,1]<-.01),s.r('head'));s.eye((q*.215,.02,-.40),.030,(q*1,.0,-.4),0x7af0ff,glow=1.)
    s.add(tubes([([(0,.02,.40),(0,.02,.75),(.03,.05,1.10),(0,.06,1.50)],[.040,.022,.014,.004])],12),lambda x:mix(fill(len(x['P']),0x24386a),0x7af0ff,tri(x['P'][:,2]*8)<.2),s.chain(['tail0','tail1','tail2'],[(0,0,.40),(0,0,.76),(0,0,1.12),(0,0,1.5)]));return s
def fish():
    s=swim('fish',.55)
    def bd(x): P=x['P'];o=cells((0x3a6ae0,0x3058c8,0x5a8af0),0x1c2f80,20,.10,6)(x);o=mix(o,0xe8f2ff,ss(.0,-.05,P[:,1]));return mix(o,0xffd84a,np.abs(P[:,1]-.03-.03*np.sin(P[:,2]*8))<.014)
    s.add(Prims().ell((0,0,-.10),(.115,.140,.34),k=0).cone((0,0,.10),(0,.01,.58),.105,.030,k=.10).ell((0,-.01,-.38),(.075,.085,.10),k=.06),bd,s.chain(['head','body','tail0','tail1'],[(0,0,-.55),(0,0,-.30),(0,0,.20),(0,0,.42),(0,0,.66)],.5))
    for q in(-1,1):
        s.eye((q*.076,.030,-.385),.034,(q*1,.0,-.4),0xffd84a,glow=.6,slit=.5);n=('FR','FR2') if q>0 else ('FL','FL2');L=Leaves();[L.add((q*.08,.03,-.16+i*.012),(q*lerp(1.0,.30,i/9),.09+.02*i,lerp(-.06,.62,i/9)),.060,.009,n=(0,1,0)) for i in range(10)];L.done()
        def pt(x,L=L): d1,d2,i,uv=L.full(x['P']);t=ss(-.5,.9,uv[:,1])[:,None];o=C(0x4a8af0)*(1-t)+C(0xc8f0ff)*t;o=mix(o,0xffd84a,uv[:,1]>.72);return mix(o,INK,np.clip(1-(d2-d1)/.006,0,1)*.8)
        s.add(L,pt,s.chain(n,[(q*.08,0,0),(q*.45,0,0),(q*1.0,0,0)]),name='fin')
    L=Leaves()
    for y in(-1,1): [L.add((0,.01,.52),(0,y*(.10+.09*i),.92-.06*i),.046,.010,n=(1,0,0)) for i in range(3)]
    [L.add((0,.09,-.12+i*.07),(0,.27-.025*i,.02+i*.08),.036,.009,n=(1,0,0)) for i in range(5)];L.done();s.add(L,leafpaint(L,[0x3a6ae0,0x7ab8ff]),s.chain(['body','tail1','tail2'],[(0,.1,-.3),(0,0,.40),(0,0,.60),(0,0,.95)],.4));return s
def whale():
    s=swim('whale',.9)
    def bd(x):
        P=x['P'];o=pelt(0x2f5ab0,streak=.04)(x);b=ss(-.02,-.07,P[:,1]-.10*np.maximum(0,P[:,2]-.1));o=mix(o,0xeaf4ff,b);o=mix(o,0x8ab0d8,b*(tri(P[:,0]*22)<.22)*(P[:,2]<.15));o=crest(o,dict(x,N=np.stack([P[:,0]*0,P[:,0]*0,x['N'][:,1]],1),P=np.stack([P[:,0],P[:,2],P[:,1]],1)),'hibiscus',0xeaf4ff,(0,.05),.16);return mix(o,0x7ae0ff,(np.abs(np.hypot(P[:,0]*1.,P[:,2]+.45)-.16)<.010)&(P[:,1]>.10))
    s.add(Prims().ell((0,0,-.22),(.255,.225,.42),k=0).ell((0,-.02,-.50),(.195,.150,.20),k=.10).cone((0,0,.10),(0,.05,.95),.215,.050,k=.16),bd,s.chain(['head','body','tail0','tail1'],[(0,0,-.75),(0,0,-.42),(0,0,.24),(0,0,.62),(0,0,1.0)],.5))
    for q in(-1,1): s.eye((q*.195,-.01,-.52),.026,(q*1,.0,-.3),0x1a2030,slit=.8,white=0xeaf4ff);n=('FR','FR2') if q>0 else ('FL','FL2');s.add(Prims().ell((q*.46,-.12,-.02),(.32,.028,.095),rot(0,-q*.55,-q*.18),k=0),lambda x:mix(fill(len(x['P']),0x2f5ab0),0xeaf4ff,(x['P'][:,1]<-.12)|(np.abs(x['P'][:,0])>.66)),s.chain(n,[(q*.2,-.05,-.2),(q*.45,-.1,0),(q*.8,-.15,.2)]));s.add(Prims().ell((q*.20,.055,1.05),(.235,.024,.105),rot(0,-q*.42,q*.08),k=0),lambda x:mix(fill(len(x['P']),0x2f5ab0),0xeaf4ff,x['P'][:,1]<.05),s.r('tail2'))
    s.add(Prims().ell((0,.17,.36),(.022,.080,.10),rot(-.5,0,0),k=0),flat(0x2f5ab0),s.r('tail0'));return s
def dragon():
    s=Beast('dragon',dict(root=(None,(0,0,0)),body=('root',(0,0,0)),head=('body',(0,.30,-.72)),jaw=('head',(0,.26,-.80)),**{f'tail{i}':('body' if i==0 else f'tail{i-1}',(0,0,.18+i*.40)) for i in range(5)}))
    P0=[(0,.32,-.72),(0,.22,-.48),(0,-.02,-.20),(0,-.02,.18),(0,.0,.58),(0,.0,.98),(0,.0,1.38),(0,.0,1.78),(0,.0,2.1)];B=tubes([(P0,[.110,.125,.150,.160,.150,.130,.100,.060,.010])],34);sc=cells((0x1f9a92,0x1a8a86,0x3ab0a4),0x0f4a50,19,.10,7);W=s.chain(['head','body','tail0','tail1','tail2','tail3','tail4'],[(0,.32,-.80),(0,.24,-.52),(0,-.02,.0),(0,0,.40),(0,0,.80),(0,0,1.2),(0,0,1.6),(0,0,2.1)],.45)
    s.add(B,lambda x:mix(sc(x),0xfff0c8,(x['N'][:,1]<-.25)*(1.)*np.where(tri(x['P'][:,2]*9)<.18,.55,1)),W);s.add(Prims().ell((0,.34,-.80),(.135,.105,.155),k=0).cone((0,.325,-.90),(0,.315,-1.12),.088,.058,k=.06).ell((0,.36,-1.13),(.055,.035,.040),k=.03).ell((0,.42,-.88),(.115,.030,.07),k=.04),sc,s.r('head'));s.add(Prims().cone((0,.245,-.80),(0,.240,-1.08),.075,.042,k=0),flat(0xfff0c8),s.r('jaw'))
    s.add(tubes([([(q*lerp(.075,.045,i/4),.285,-.92-.05*i),(q*lerp(.078,.047,i/4),.235,-.925-.05*i)],[.013,.002]) for q in(-1,1) for i in range(5)],3),flat(0xffffff),s.r('head'));s.add(tubes([([(q*.07,.42,-.76),(q*.14,.60,-.62),(q*.12,.74,-.44)],[.032,.022,.004]) for q in(-1,1)]+[([(q*.12,.56,-.66),(q*.21,.64,-.62)],[.018,.004]) for q in(-1,1)]+[([(q*.05,.33,-1.14),(q*.22,.28,-1.10),(q*.34,.36,-.86)],[.014,.010,.003]) for q in(-1,1)],8),flat(0xf0b838),s.r('head'),name='horn')
    for q in(-1,1): s.eye((q*.094,.385,-.905),.028,(q*.6,.0,-1),0xffe060,glow=1.)
    L=Leaves()
    for i in range(30): t=i/29;z=lerp(-.66,1.85,t);p=curve(P0,60);y=np.interp(z,p[:,2],p[:,1])+np.interp(z,[-.7,.2,1.,2.],[.10,.15,.12,.02]);h_=.20*(1-.55*t);L.add((0,y-.03,z),(0,y+h_,z+.13),.040,.010,n=(1,0,0))
    for q in(-1,1): [L.add((q*.10,.32,-.70),(q*(.24+.04*i),.42-.12*i,-.42+.02*i),.050,.010,n=(0,1,0)) for i in range(4)]
    L.done();s.add(L,leafpaint(L,[0x2f58c0,0xf0b838]),W,name='fins');return s
def golem():
    s=biped('golem',h=.52,sh=.44,y=1.0);rs=np.random.RandomState(3);lv=lava(0x40343a,s=9,w=.10);T=Prims();rocks(T,rs,(0,.86,0),(.30,.26,.22),16);T.ell((0,.60,0),(.20,.16,.17),k=.05);s.add(T,lv,s.r('body'));H=Prims().ell((0,1.20,-.08),(.150,.125,.145),k=0).ell((0,1.255,-.17),(.135,.040,.07),k=.03);s.add(H,flat(0x40343a),s.r('head'));s.add(Prims().ell((0,1.12,-.13),(.120,.050,.105),k=0),flat(0x35292f),s.r('jaw'))
    for q,n in((1,'R'),(-1,'L')):
        s.eye((q*.060,1.205,-.205),.026,(q*.1,.0,-1),0xffd040,glow=1.,white=0xff9a20,slit=.01);t=Prims();rocks(t,rs,(q*.46,1.0,0),(.15,.14,.14),8);t.cone((q*.50,.92,0),(q*.60,.66,-.02),.080,.090,k=.03);s.add(t,flat(0x45383e),s.b('body','A'+n,(q*.30,1,0),(q*.42,1,0)));t=Prims();rocks(t,rs,(q*.62,.46,-.03),(.15,.21,.15),13);t.ell((q*.63,.24,-.05),(.155,.115,.150),k=.03);s.add(t,lv,s.r('A'+n+'2'));t=Prims().cone((q*.17,.52,0),(q*.21,.20,0),.110,.120,k=0).ell((q*.21,.09,-.04),(.135,.085,.175),k=.05);s.add(t,flat(0x3a2f35),s.r('L'+n))
    c=Tubes()
    for i in range(7): a=i*.9;c.add([(math.cos(a)*.10,1.28,.02+math.sin(a)*.08),(math.cos(a)*.13,1.38,.02+math.sin(a)*.10),(math.cos(a)*.09,1.50+.05*(i%3),.02+math.sin(a)*.07)],[.034,.028,.004],5)
    c.done();s.add(c,lambda x:(mix(fill(len(x['P']),0xff7a18),0xffe070,x['P'][:,1]>1.38),np.full(len(x['P']),1.)),s.r('head'),name='flame');s.add(tubes([([(-.20,1.05,.20),(-.10,1.30,.24),(-.13,1.42,.24)],[.075,.045,.006]),([(.18,1.05,.20),(.14,1.22,.24),(.17,1.34,.25)],[.070,.040,.006])],6),lambda x:mix(fill(len(x['P']),0x3f7a3a),0x6a5a50,x['P'][:,1]>1.22),s.r('body'),name='pitons');return s
def pan():
    s=biped('pan',h=.50,sh=.42,y=.98);st=lambda x:mix(fill(len(x['P']),0xb4bac6),0x7a808e,(tri(x['P'][:,1]*11)<.10));bdy=lambda P:np.maximum(np.hypot(P[:,0],P[:,2])-.30,np.abs(P[:,1]-.78)-.27)-.02
    s.add(bdy,lambda x:(lambda P,a:mix(mix(mix(fill(len(P),0xb8202a),0x17161a,np.abs(P[:,1]-.78)<.105),0xf4eee4,np.abs(np.abs(P[:,1]-.78)-.105)<.014),0xf0c030,(np.abs(np.abs(P[:,1]-.78)-.24)<.022)|((np.abs(P[:,1]-.78)<.075)&(tri(a*3)*.5+np.abs(P[:,1]-.78)*3<.22))))(x['P'],np.arctan2(x['P'][:,0],x['P'][:,2])),s.r('body'),lo=A3(-.34,.46,-.34),hi=A3(.34,1.10,.34),soft=False)
    def dish(c,r,R): return lambda P:(lambda q:np.maximum(np.hypot(q[:,0],q[:,2])-r,np.maximum(np.abs(q[:,1])-.075,.045-q[:,1]-.0-.55*np.maximum(0,.0)-np.hypot(q[:,0],q[:,2])*.0-(.09-.42*np.hypot(q[:,0],q[:,2])**2)*-1 if False else q[:,1]-.075+.0*q[:,0]-0*q[:,1])))((P-A3(*c))@R)
    def dp(c,r,R):
        def f(x): q=(x['P']-A3(*c))@R;d=np.hypot(q[:,0],q[:,2])/r;a=np.arctan2(q[:,2],q[:,0]);o=fill(len(d),0xc4cad6);o=mix(o,0x8a90a0,(np.hypot(d-.58,((a*5/6.283)%1-.5)*1.3)<.19)&(q[:,1]>.05));o=mix(o,0x9aa0ae,(d<.20)&(q[:,1]>.05));return mix(o,0xf0c030,(np.abs(q[:,1])<.022)&(d>.9))
        return f
    R=rot(H_:=-1.25,0,0);c=(0,1.30,-.02);s.add(dish(c,.24,R),dp(c,.24,R),s.r('head'),lo=A3(-.27,1.03,-.28),hi=A3(.27,1.58,.22),soft=False)
    for q,n in((1,'R'),(-1,'L')):
        s.eye((q*.085,1.345,-.115),.036,(q*.1,.1,-1),0xffc030,glow=1.,slit=.4);s.add(Prims().ell((q*.42,1.0,0),(.125,.115,.125),k=0),st,s.r('A'+n));s.add(Prims().cone((q*.44,.94,0),(q*.56,.66,-.02),.056,.050,k=0),st,s.r('A'+n));s.add(Prims().cone((q*.57,.64,-.02),(q*.62,.44,-.06),.050,.075,k=0).ell((q*.62,.40,-.07),(.090,.085,.090),k=.02),st,s.r('A'+n+'2'));s.add(Prims().cone((q*.62,.40,.05),(q*.62,.42,-.50),.022,.020,k=0),flat(0xb88a50),s.r('A'+n+'2'));s.add(Prims().ell((q*.62,.42,-.55),(.085,.085,.085),k=0),flat(0xd8242e),s.r('A'+n+'2'),name='ball');s.add(Prims().cone((q*.17,.50,0),(q*.20,.16,0),.075,.085,k=0).ell((q*.20,.07,-.05),(.120,.070,.170),k=.04),st,s.r('L'+n))
    s.add(lambda P:(lambda t:np.maximum(np.abs(np.abs(P[:,0])*0+np.hypot(P[:,0],(P[:,1]-1.215)*1.6)-.10)-.012,np.maximum(P[:,1]-1.215,np.abs(P[:,2]+.13)-.05)))(0),flat(0x2a1a20),s.r('head'),lo=A3(-.13,1.12,-.20),hi=A3(.13,1.23,-.06),soft=False,name='smile');return s
def mask():
    s=Beast('mask',dict(root=(None,(0,0,0)),body=('root',(0,1.0,0)),head=('body',(0,1.25,0)),jaw=('head',(0,1.0,-.05)),cloth=('body',(0,.85,.10)),AR=('body',(.45,1.0,-.1)),AL=('body',(-.45,1.0,-.1))));M=Prims().ell((0,1.28,-.06),(.34,.44,.16),k=0).ell((0,1.45,-.16),(.26,.05,.08),k=.06).cone((0,1.42,-.21),(0,1.18,-.30),.034,.060,k=.05).ell((.18,1.20,-.17),(.085,.075,.05),k=.05).ell((-.18,1.20,-.17),(.085,.075,.05),k=.05)
    def mp(x):
        P=x['P'];u=P[:,0]/.34;v=(P[:,1]-1.28)/.44;b=np.abs(u);o=fill(len(u),0xb07838);o=mix(o,0x86562a,(tri(v*3+b*2.2+.2*np.sin(u*6))<.16));f=P[:,2]<-.02;e=(np.hypot((b-.44)/.24,(v-.25-.25*(b-.4))/.105)<1)&f;k=(np.hypot((b-.44)/.32,(v-.25-.25*(b-.4))/.19)<1)&f;o=mix(o,0x1c1210,k);o=mix(o,0xb8fff0,e);t=(np.hypot(u/.52,(v+.50)/.15)<1)&f;o=mix(o,0x1c1210,t);o=mix(o,0xf4ead0,t&(np.abs(np.abs(v+.50)-.075)<.055)&(tri(u*4.4)>.12));o=mix(o,0x4fe8d0,((np.abs(np.hypot(b-.60,v+.18)-.17)<.026)|(np.abs(np.hypot(u,v-.66)-.15)<.028)|((np.abs(b-.10)<.022)&(v>.45)&(v<.9)))&f);return o,(e|((np.abs(np.hypot(b-.60,v+.18)-.17)<.026)&f))*1.
    s.add(lambda P:np.maximum(M(P),P[:,2]-.02),mp,s.r('head'),lo=M.box()[0],hi=M.box()[1],soft=False);L=Leaves()
    for i in range(15): a=lerp(-1.45,1.45,i/14);L.add((math.sin(a)*.28,1.30+math.cos(a)*.34,.0),(math.sin(a)*.62,1.34+math.cos(a)*.82,.10),.070,.014,n=(0,0,-1))
    L.done();s.add(L,leafpaint(L,[0x35345a,0x2fa89a,0xe0b040]),s.r('head'),name='plume')
    def cl(P): a=np.arctan2(P[:,0],-P[:,2]);y=P[:,1];r=np.interp(y,[-.1,.3,.8,1.15],[.52,.44,.34,.20])+.040*sharp(np.sin(a*8+y*3));return np.maximum(np.maximum(np.abs(np.hypot(P[:,0],P[:,2]*1.25-.05)-r)-.014,y-1.18),(.12+.24*(tri(a*2.4)+.4*tri(a*6.1))-y)*.7)*.8
    s.add(cl,lambda x:mix(mix(cloth(0x35345a)(x),0x4a4a7a,np.sin(x['P'][:,0]*22+x['P'][:,1]*9)>.7),0x3fd8c0,ss(.42,.18,x['P'][:,1])*.8),s.b('body','cloth',(0,1.05,0),(0,.60,0)),lo=A3(-.62,.02,-.52),hi=A3(.62,1.2,.62),name='cloak')
    for q,n in((1,'R'),(-1,'L')): h=tubes([([(q*.52,1.0,-.10),(q*.58,.92,-.22),(q*.56,.86,-.36)],[.050,.085,.080])]+[([(q*(.56+.05*j),.86+.02*abs(j),-.38),(q*(.57+.075*j),.90,-.52),(q*(.56+.080*j),.82,-.62)],[.038,.032,.010]) for j in(-1.5,-.5,.5,1.5)],8);s.add(h,lambda x:(mix(fill(len(x['P']),0x2fc8b8),0xc8fff4,np.sin(x['P'][:,1]*50+x['P'][:,2]*40)>.4),np.full(len(x['P']),.85)),s.r('A'+n),name='hand')
    return s
def spirit():
    s=Beast('spirit',dict(root=(None,(0,0,0)),body=('root',(0,.9,0)),head=('body',(0,1.42,0)),jaw=('head',(0,1.4,-.05)),cloth=('body',(0,.75,.05)),AR=('body',(.17,1.30,0)),AR2=('AR',(.36,1.08,-.14)),AL=('body',(-.17,1.30,0)),AL2=('AL',(-.36,1.08,-.14))));mn=lambda x:(mix(fill(len(x['P']),0x9ab8f4),0xe8f2ff,np.sin(x['P'][:,1]*24+3*np.sin(x['P'][:,0]*9))>.55),np.full(len(x['P']),.30))
    s.add(Prims().ell((0,1.20,0),(.135,.17,.095),k=0).ell((0,.98,0),(.105,.14,.085),k=.08).cone((0,1.32,0),(0,1.46,0),.050,.045,k=.05),mn,s.r('body'))
    def dr(P): a=np.arctan2(P[:,0],-P[:,2]);y=P[:,1];r=np.interp(y,[.0,.4,.8,1.0],[.50,.36,.19,.11])+.030*sharp(np.sin(a*9+y*2));return np.maximum(np.maximum(np.abs(np.hypot(P[:,0],P[:,2])-r)-.013,y-1.02),(.04+.14*tri(a*3.4)-y)*.7)*.8
    s.add(dr,lambda x:(lambda P:mix(mix(cloth(0x4a4ab8)(x),0xd8e6ff,ss(.55,.12,P[:,1])),0xf4f8ff,(np.abs(np.sin(np.arctan2(P[:,0],-P[:,2])*7)*.05+.22-P[:,1])<.010)))(x['P']),s.b('body','cloth',(0,.95,0),(0,.50,0)),lo=A3(-.58,-.02,-.58),hi=A3(.58,1.05,.58),name='dress')
    # the face is a mirror
    s.add(Prims().ell((0,1.60,-.02),(.115,.150,.085),k=0),lambda x:(lambda u,v:(mix(mix(mix(fill(len(u),0x5a86e8),0xb8d8ff,np.hypot(u,v)<.72),0xffffff,np.abs(u+v*.5+.2)<.10),0xd8b860,np.hypot(u,v)>.90),np.where(np.hypot(u,v)<.9,.6,0)))((x['P'][:,0])/.115,(x['P'][:,1]-1.60)/.150),s.r('head'),soft=False,name='face')
    H_=tubes([([(math.sin(a)*.08,1.72,.02+math.cos(a)*.06),(math.sin(a)*.17,1.60,.05+math.cos(a)*.10),(math.sin(a)*.20,1.25,.12+max(0,math.cos(a))*.12),(math.sin(a)*.26,.90,.22+max(0,math.cos(a))*.12)],[.034,.040,.032,.004]) for a in np.linspace(-2.1,2.1,19)],12);s.add(H_,tubepaint(H_,0x3a2f7e,stripe=None,tip=0xa8b8f4),s.b('body','head',(0,1.30,0),(0,1.52,0)),name='hair')
    for q,n in((1,'R'),(-1,'L')): s.add(Prims().cone((q*.15,1.31,0),(q*.36,1.08,-.14),.045,.034,k=0),mn,s.r('A'+n));s.add(Prims().cone((q*.36,1.08,-.14),(q*.44,1.16,-.42),.034,.026,k=0).ell((q*.445,1.17,-.45),(.030,.040,.045),k=.02),mn,s.r('A'+n+'2'));m=(q*.47,1.30,-.52);s.add(Prims().ell(m,(.120,.165,.022),k=0),lambda x,m=m:(lambda u,v:(mix(mix(fill(len(u),0x86b4ff),0xffffff,np.abs(u+v*.6)<.12),0x4a4a58,np.hypot(u,v)>.80),np.where(np.hypot(u,v)<.8,.8,0)))((x['P'][:,0]-m[0])/.120,(x['P'][:,1]-m[1])/.165),s.r('A'+n+'2'),soft=False,name='glass')
    return s
def crab():
    s=Beast('crab',dict(root=(None,(0,0,0)),body=('root',(0,.34,-.10)),head=('body',(0,.42,-.34)),jaw=('head',(0,.36,-.40)),shell=('body',(0,.50,.10)),AR=('body',(.24,.34,-.34)),AR2=('AR',(.46,.36,-.58)),AL=('body',(-.24,.34,-.34)),AL2=('AL',(-.44,.32,-.54)),**{f'L{i}':('body',(q*.22,.30,z)) for i,(q,z) in enumerate([(1,-.20),(1,-.02),(1,.16),(-1,-.20),(-1,-.02),(-1,.16)])}));R0=0xe04a2a;f=lambda x:mix(pelt(R0,0xffc89a,.24,dark=0xa82a1a)(x),0xffb08a,np.sin(x['P'][:,0]*60)*np.sin(x['P'][:,2]*60)*np.sin(x['P'][:,1]*60)>.55)
    s.add(Prims().ell((0,.33,-.14),(.27,.150,.26),k=0),f,s.r('body'));T=Prims();c=A3(0,.56,.16)
    for i in range(30): a=i*.42;r=.36*math.exp(-i*.085);p=c+A3(-.02+i*.012,math.sin(a)*r*.62+.0,math.cos(a)*r*.62);T.ell(p,(r*.66+.02,r*.56+.012,r*.56+.012),k=.020)
    def sh(x): P=x['P']-c;a=np.arctan2(P[:,1],P[:,2]);d=np.hypot(P[:,1],P[:,2]);sp=(np.log(np.maximum(d,.02)/.36)/-.085*.42-a)/(2*np.pi)%1;o=mix(fill(len(d),0x3a9a9e),0xf0dcb8,sp<.40);o=mix(o,0xe88a5a,np.abs(sp-.40)<.05);o=mix(o,0x2a7680,(tri(a*5)<.14)&(sp>.45));return mix(o,0xf0dcb8,(np.sin(P[:,0]*50+a*6)>.88))
    s.add(T,sh,s.r('shell'),name='shell');cv=Tubes();rs=np.random.RandomState(4)
    for b in((.16,.84,.10),(-.18,.80,.22),(.02,.88,.28)):
        for i in range(6): d=A3(rs.normal(0,.6),1,rs.normal(0,.6));d/=np.linalg.norm(d);b_=A3(*b);cv.add([b_-A3(0,.06,0),b_+d*.09,b_+d*.20+A3(rs.normal(0,.04),0,rs.normal(0,.04))],[.028,.021,.012],5)
    cv.done();s.add(cv,flat(0xff6a4a),s.r('shell'),name='coral')
    for q in(-1,1): s.add(Prims().cone((q*.085,.40,-.34),(q*.10,.56,-.42),.022,.020,k=0),f,s.r('head'));s.eye((q*.10,.60,-.43),.048,(q*.15,.05,-1),0xffd030,glow=.4,slit=.4);s.add(tubes([([(q*.05,.40,-.38),(q*.16,.52,-.62),(q*.30,.50,-.78)],[.010,.007,.002])],8),flat(0xffa07a),s.r('head'))
    for q,n,k in((1,'R',1.35),(-1,'L',1.)): s.add(Prims().cone((q*.22,.32,-.32),(q*.46,.34,-.54),.065,.060,k=0),f,s.b('body','A'+n,(q*.20,.3,-.3),(q*.30,.3,-.4)));s.add(Prims().ell((q*.46,.36,-.68),r3((.115,.095,.160))*k,rot(0,q*.15,0),k=0).cone((q*(.46+.06*k),.37,-.78-.05*k),(q*(.46-.01*k),.37,-.80-.24*k),.060*k,.010,k=.03),f,s.r('A'+n+'2'),name='claw');s.add(Prims().cone((q*(.46-.07*k),.34,-.74-.02*k),(q*(.46-.045*k),.35,-.80-.20*k),.044*k,.008,k=0),lambda x:mix(f(x),0xffe0c0,x['P'][:,2]<-.92),s.r('A'+n+'2'),name='pinch')
    for i,(q,z) in enumerate([(1,-.20),(1,-.02),(1,.16),(-1,-.20),(-1,-.02),(-1,.16)]): s.add(Prims().cone((q*.20,.30,z),(q*.46,.42,z*1.5),.042,.034,k=0).cone((q*.46,.42,z*1.5),(q*.62,.02,z*2.1),.034,.008,k=.01),lambda x:mix(f(x),0xffd0a8,x['P'][:,1]<.10),s.r(f'L{i}'),name='leg')
    return s
CAST={f.__name__:f for f in(lion,jaguar,bull,hound,raccoon,iguana,caiman,frog,ibis,raptor,goldbird,hummingbird,rooster,moth,turtle,manta,fish,whale,dragon,golem,pan,mask,spirit,crab)}
# ------------------------------------------------------------------ build
def one(n):
    import os,time;os.environ['NUMBA_NUM_THREADS']='1';t=time.time();S=os.path.join(os.environ.get('FORGE_WORK','work'),'art','');s=CAST[n]()
    m=bake(s.m,size=768,body=.0125,tris=(7600,0));lo,hi=m['v'].min(0),m['v'].max(0);c=(lo+hi)/2;sp=max(hi-lo)*1.12
    shots(m,S+f'b_{n}.jpg',yaws=(.55,-1.2,3.5),W=360,H=360,span=sp,cy=c[1],pitch=float(os.environ.get('PITCH','-.28')))
    k=pack(m,s.m,S+f'spirit_{n}.js',n,extra=dict(par=s.par),q=80,scope='KarukeraSpirits');return f'{n} v{len(m["v"])} t{len(m["f"])} {k//1024}KB {time.time()-t:.0f}s size {np.round(hi-lo,2)}'
if __name__=='__main__':
    with __import__('concurrent.futures').futures.ProcessPoolExecutor(4) as e:
        J=[(n,e.submit(one,n)) for n in(sys.argv[1:] or CAST)]
        for n,j in J:
            try: print(j.result(),flush=True)
            except Exception as x: import traceback;print(n,'FAIL',type(x).__name__,str(x)[:200],[f'{q.filename.split("/")[-1]}:{q.lineno}' for q in traceback.extract_tb(x.__traceback__)][-3:],str(getattr(x,'__cause__',''))[-420:],flush=True)
