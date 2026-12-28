"""The look of the twenty: what the character sheets have in common. Warm muted colours, gold hoops, knee-long harem trousers over white shin wraps,
deep sandals, leather pouches, and large plain emblems."""
from suit import *
CRM=0xead2ba;GLD=0xe2a642;LEA=0x4e3f41;LEB=0x6b4a38;DK=0x2b2427;WRAP=0xe8d2be;BRN=0x733a1c
GOLD=GLD
gold=lambda bw=.003,c=GLD,**k:steel(c,0xffe2a0,bw,wear=0,streak=.4,**k)
iron=lambda c=0x8d8e98,bw=.008,**k:steel(c,mul(c,1.35),bw,wear=.35,streak=.5,**k)
legang=lambda P:np.arctan2(np.abs(P[:,0])-I2(P[:,1],[.12,.6,1.12],[.15,.128,.092]),-P[:,2])       # angle around the nearer leg, 0 in front, 1.57 outside; both legs give the same answer where they overlap at the seat
wrapglove=lambda col,k=.62:(lambda q:dict(rgb=mix(fill(len(q['v']),col),mul(col,k),tri(q['t']*24+.35*np.sin(q['u']*6.28))<.13)))
def man(skin,hair=0x1d171c,iris=BRN,beard=(),vis=None,face=None,**fig): return Suit(skin,hair=hair,iris=iris,browc=fig.pop('browc',0x1d1619),vis=vis,face=dict(face or {},beard=beard),**dict(dict(sw=.232,bulk=1.02,arm=1.18,head=1.09),**fig))
def lady(skin,hair=0x1d171c,iris=BRN,vis=None,face=None,**fig): return Suit(skin,hair=hair,iris=iris,browc=fig.pop('browc',0x1d1619),vis=vis,face=face,fem=True,**dict(dict(head=1.0,leg=1.03),**fig))
# ------------------------------------------------------------------ emblems, in metres: x to the right, y up, r the size
sp2=lambda x,y,pts,r,n=0:poly_sd(x/r,y/r,pts,n)*r
def spiral_(x,y,r,turns=2.2,w=.12): # one line that winds inwards, as the islanders cut it in river stone
    d=np.hypot(x,y)/r;a=np.arctan2(y,x)/(2*np.pi);k=np.abs(((d*turns-a)%1)-.5)/turns;return (np.where(d<1,k-w*.5,9.))*r
def wave_(x,y,r): # a breaking wave: a crest that rolls over
    d=np.minimum(stroke(x/r,y/r,[(-1.35,-.55),(-.75,-.50),(-.35,-.10),(-.10,.45),(.35,.70),(.75,.42),(.72,.02),(.38,-.10),(.22,.14),(.42,.30)],.20,.09,34),stroke(x/r,y/r,[(-.30,-.62),(.30,-.66),(.95,-.60),(1.30,-.15)],.17,.06,20));return d*r
def flame_(x,y,r): return sp2(x,y,[(-.10,-1.),(-.62,-.72),(-.72,-.22),(-.42,.18),(-.46,.62),(-.12,.42),(.02,1.),(.30,.52),(.24,.12),(.52,.36),(.62,-.18),(.48,-.72)],r,60)
def leaf_(x,y,r): return np.maximum(sp2(x,y,[(0,1.),(.42,.45),(.46,-.10),(.20,-.62),(0,-.80),(-.20,-.62),(-.46,-.10),(-.42,.45)],r,40),.030*r-np.abs(x))
def moon_(x,y,r): return np.maximum(np.hypot(x,y)-r,.80*r-np.hypot(x-.42*r,y-.10*r))
def sun_(x,y,r,k=8): a=np.arctan2(y,x);d=np.hypot(x,y);w=(np.abs(((a/(2*np.pi)*k)%1)-.5))*2*np.pi/k*d;return np.minimum(np.maximum(d-.50*r,.36*r-d),np.minimum(d-.24*r,np.maximum(np.maximum(.60*r-d,d-r),w-.20*r*(1.02-d/r)/.42)))
def flower_(x,y,r): # five pointed petals with air between them
    a=np.arctan2(x,y);k=2*np.pi/5;b=a-np.round(a/k)*k;d=np.hypot(x,y);u=d*np.cos(b)/r;v=np.abs(d*np.sin(b))/r;return (v-.235*np.sqrt(np.clip(np.sin(np.pi*np.clip((u-.10)/.90,0,1)**.80),0,1)))*r*.8+np.where((u<.10)|(u>1.),.01,0)
def turtle_(x,y,r):
    ax=np.abs(x);d=np.hypot(x/.62,y/.78)-r*.78;d=np.maximum(d*.7,.045*r-np.minimum(np.abs(np.abs(ax-.0)+np.abs(y)*.9-.34*r),np.maximum(np.minimum(np.abs(ax),np.abs(np.abs(y)-ax*.6-.36*r)),.30*r-ax-np.abs(y)*.9)));h=np.hypot(x,(y-.86*r)*.9)-.20*r;f1=sp2(ax,y,[(.42,.44),(.95,.72),(1.08,.40),(.62,.16)],r,20);f2=sp2(ax,y,[(.36,-.52),(.72,-.72),(.66,-.98),(.24,-.72)],r,20);return np.minimum(np.minimum(d,h),np.minimum(f1,f2))
def bird_(x,y,r): # a humming bird in the air
    b=sp2(x,y,[(-.30,.28),(-.05,.34),(.14,.10),(.10,-.30),(-.10,-.95),(-.22,-.90),(-.20,-.40),(-.38,-.02)],r,40);k=stroke(x/r,y/r,[(-.32,.24),(-.70,.44),(-1.0,.66)],.045,.012,8)*r;w=sp2(x,y,[(.02,.22),(.30,.70),(.72,1.02),(.86,.80),(.70,.36),(.38,.06),(.10,.02)],r,30);w2=sp2(x,y,[(-.12,.30),(.02,.80),(.16,1.10),(.30,.96),(.24,.52),(.06,.26)],r,24);w=np.maximum(w,.030*r-np.abs((y-.2*r)-(x)*1.05));return np.minimum(np.minimum(b,k),np.minimum(w,w2))
def on_(fn,col,x0=0.,up=.10,r=.05,line=None,flip=1): # fn drawn in colour on a hanging cloth, `up` metres above its hem
    def f(q,o): d=fn((q['x']-x0)*flip,q['Lv']-q['t']-up,r);return mix(o if line is None else mix(o,line,aaw(d-.003,q)),col,aaw(d,q))
    return f
def atP(fn,col,c,r,front=True,flip=1): # the same on the body, placed in space
    def f(q,o): P=q['P'];m=(P[:,2]<0) if front else (P[:,2]>0);return mix(o,col,aaw(fn((P[:,0]-c[0])*flip,P[:,1]-c[1],r),q)*m)
    return f
def rowof(fn,col,r,y,step,line=None): # one row of small signs along the hem
    def f(q,o): x=((q['x']/step+.5)%1-.5)*step;return mix(o,col,aaw(fn(x,q['Lv']-q['t']-y,r),q))
    return f
tri_=lambda x,y,r:np.maximum(np.abs(x)*1.0+y*.62-r*.55,-y-r*.62)
def swirls(col,sz=.085,w=.0035,seed=0): # big wind curls scattered over a cloth
    rs=np.random.RandomState(seed+3);g=np.stack(np.meshgrid(np.arange(-16,17),np.arange(-2,17)),-1).reshape(-1,2).astype(float);g[:,0]+=.5*(g[:,1]%2);g=(g+rs.uniform(-.12,.12,g.shape))*sz*1.5;t=cKDTree(g)
    def f(q,o): X=np.stack([q['x'],q['t']],1);_,i=t.query(X);d=X-g[i];r=np.hypot(d[:,0],d[:,1]);a=np.arctan2(d[:,1],d[:,0])*np.where(i%2,1,-1)/(2*np.pi);k=np.abs(((r/sz*2.6-a)%1)-.5)/2.6*sz;tl=np.where(r<sz*.62,k-w*.5,9.);return mix(o,col,aaw(tl,q))
    return f
# ------------------------------------------------------------------ clothes
class Look:
    pass
def legs(s,col,loose=1.35,y0=.425,wrap=WRAP,w0=.235,w1=.425,cuff=None,bare=False,strap=0x4a3d4a,sole=0x2b2126,trim=None,seed=2,over=None,band=None,top=1.255,**k):
    """harem trousers gathered under the knee, white shin wraps, sandals"""
    s.pants(col,y0,loose,top,seed=seed,over=over,**k);c=cuff if cuff is not None else (mul(col,.72) if not callable(col) else 0x2a2226);s.legring(fab(c,folds=.8,fs=.5),y0-.022,y0+.012,.0175,.010)
    if bare: s.calves(y0=.20,y1=y0+.03);w1=min(w1,y0-.045)
    if wrap is not None: s.legwrap(wrap,w0,w1,.0085,line=.60)
    if band is not None: s.legring(fab(band,folds=.5,fs=.5),w0-.045,w0+.004,.0120,.006)
    s.sandal(strap,sole,trim=trim);return s
def hoops(s,r=.026,t=.0052,col=0xe8b244): return s.earrings('hoop',col,r,t)
def thighbag(s,sg=1,y=.90,col=LEA,strap=None,two=False,w=.056,h=.066,d=.032,stud=GLD,a=.95):
    """a pouch strapped to the thigh; sg 1 the right, -1 the left"""
    q='A' if sg>0 else 'B';st=fab(strap or col,folds=0,mat=2,trim=mul(strap or col,1.22),tw=.004)
    for yy in ((y+.012,y-.050) if two else (y,)): s.legring(st,yy-.016,yy+.016,.0070,.008,q=q,sdf=s.Pn,nu=20,mat='leather')
    def f(): p=cast(s.Pn,s.legc(np.array([y-.02]))[0][None],V(math.sin(a),0,-math.cos(a))[None],.3,d*.9,.002)[0];s.pouch(a,0,w,h,d,col,c=p,W=s.w1(legA=1),yaw=a,stud=stud)
    s.on(q,f);return s
def tied(s,col,a=0.,y=1.225,ends=((-.030,.30,.034),(.034,.36,.036)),k=1.,out=.060,W=None,paint=None,point=.02,seed=3,flare=.05):
    """a cloth sash tied in front: a soft knot, two loops, hanging ends (offset, length, half width)"""
    pt=paint or fab(col,folds=1.1,fs=.55,seed=seed);n=V(math.sin(a),0,-math.cos(a));t=V(math.cos(a),0,math.sin(a));p=s.rim(a,y,out);W=s.hipw(y) if W is None else W
    for i,(x,l,w) in enumerate(ends): s.panel(pt,a+x/.17,w*k,y-.006,y-l*k,out-.022+.006*i,flare,point,.010,thick=.010,taper=.18,nu=6,nv=10,seed=seed+i,W=s.hangw(a,y,True))
    for sg in (1,-1): s.tube([p+t*sg*.010*k,p+t*sg*.036*k+V(0,.016*k,0)+n*.010,p+t*sg*.058*k+V(0,.004*k,0)+n*.006,p+t*sg*.034*k+V(0,-.016*k,0)+n*.004,p+t*sg*.008*k],[.010*k,.017*k,.019*k,.015*k,.008*k],pt,W,7,flat=.62,up=n,name='bow',low=2)
    s.tube([p+V(0,.026*k,0),p+V(0,.012*k,0)+n*.018*k,p-V(0,.010*k,0)+n*.020*k,p-V(0,.026*k,0)],[.012*k,.022*k,.022*k,.012*k],pt,W,8,flat=.8,up=t,name='knotcloth',low=2);return s
def ropeknot(s,col=CRM,a=0.,y=1.235,r=.0125,off=.052,turns=2,ends=((-.034,.24),(.034,.30)),k=1.25,tas=None):
    """a thick cord round the waist with a flat knot and hanging ends"""
    s.ropebelt(col,y+.012,r,off,turns,dy=r*1.75);p=s.rim(a,y-.004,off+r*1.2);n=V(math.sin(a),0,-math.cos(a));s.knot(p,n,r*.95,col,s.hipw(y),k);t=V(math.cos(a),0,math.sin(a));s.place.setdefault('cordA',('hips',p+V(0,-.02,-.01)))
    for x,l in ends:
        q=p+t*x*.5+V(0,-.020,-.004);s.rope([q,q+V(0,-l*.35,0)+n*.006+t*x*.35,q+V(0,-l*.7,0)+n*.006+t*x*.6,q+V(0,-l,0)+t*x*.7],r*.92,col,s.w1(cordA=1),16,name='cord',up=(0,0,-1));s.tassel(q+V(0,-l,0)+t*x*.7,tas or col,s.w1(cordA=1),.050,r*1.25,cap=tas or mul(col,.8))
    return s
def bracer(s,col,t0=.52,t1=.70,trim=None,cuff=None,off=.011,q='AB',tw=.006,flare=.004,mat='cloth',cw=.030):
    s.ring(col if callable(col) else fab(col,trim=trim,tw=tw,folds=.7,fs=.6,ends=True),t0,t1,off,.008,q,mat,n=5,flare=flare,name='bracer')
    if cuff is not None: s.ring(fab(cuff,folds=.3),t0-cw,t0+.004,off+.006,.009,q,name='cuffring')
    return s
def hairring(s,K,d=(0,1,0),r=.036,t=.0100,col=GLD,W=None,n=1,l=.016):
    """a band around a pony tail"""
    d=norm(np.array(d,float));e1=norm(np.cross(d,V(1,0,0)));e2=np.cross(d,e1);a=np.linspace(0,2*np.pi,17);pt=col if callable(col) else gold(.002,col)
    for i in range(n): s.tube([np.array(K,float)+d*l*(i-(n-1)/2)+e1*math.cos(x)*r+e2*math.sin(x)*r for x in a],t,pt,W or s.w1(head=1),7,'metal',name='hairring',up=d,flat=1.,low=2)
    return s
def jag(col,line,pts,q0=0.,dark=None,out=None): # a zigzag stripe down the outside of a trouser leg: (y, angle, half width in metres); out colours what lies behind it
    Y=np.array([p[0] for p in pts][::-1],float);A=np.array([p[1] for p in pts][::-1],float);W=np.array([p[2] for p in pts][::-1],float)
    def f(q):
        P=q['P'];y=P[:,1];a=legang(P);d=(a-np.interp(y,Y,A))*.115;w=np.interp(y,Y,W);o=fill(len(y),col)
        if out is not None: o=mix(o,out,aaw(-d,q)*(a>0))
        if dark is not None: o=mix(o,dark,aaw(np.abs(d)-w-.0035,q))
        return mix(o,line,aaw(np.abs(d)-w,q))
    return f
def curlback(s,lp,n=9,l=.20,r=.017,seed=1): return s
wrapcloth=lambda col,step=.024,k=.66:(lambda q:dict(rgb=mix(fill(len(q['x']),col),mul(col,k),aaw(np.abs(((q['x']*.62+q['t'])/step)%1-.5)*step-.0014,q))))
