"""TOUSSAINT, Gadyen Fò: the iron guardian. Black coat with a high collar and crimson borders, forged plates, a drum-rope belt over madras."""
from garb import *
import body as _b
SKIN=0x8a6656;HAIR=0x1f191c;COAT=0x2c2a34;UNDER=0x211f29;CRIM=0x842840;STEEL=0x8d8994;EDGE=0xd3cbc9;GOLD=0xd8a23e;LEATH=0x2a262c
VIS=dict(jaw=.0785,chin=.0255,lips=(.0014,.0024),frown=.0034,eh=(.0066,.0058),ew=.0212,tilt=.0050,inner=-.0030,peak=.46,iris=.0086,lash=.0036,brow=(.0122,.0092,.0420,.0272,.0700,.0236),browh=.0114)
SCARS=[([(.050,-.0150),(.058,-.0215)],.0013,1.35),([(.0465,-.0190),(.0485,-.0290),(.0440,-.0400)],.0011,1.30),([(-.052,-.0120),(-.060,-.0180),(-.0575,-.0290)],.0010,1.28),([(-.0265,.0470),(-.0335,.0580)],.0012,1.32),([(-.0120,.0080),(-.0040,.0130),(.0060,.0110)],.0008,1.22)]
def build():
    fig=_b.Fig(SKIN,sw=.232,bulk=1.04,muscle=1.1,head=1.10);s=Garb(fig);s.skin=SKIN;fig.K=s;J=s.J;h=fig.hs*V(s.slim,1,1);c=fig.hc
    skin=lambda q:dict(rgb=fill(len(q['P']),SKIN)*(1+.03*noise(q['P'],14))[:,None])
    # ---- head
    vis=Visage(**VIS);vis.K0=s;fp=face_paint(VIS,HAIR,beard=(goatee(),),scars=SCARS,stubble=.35);vis.build(s,lambda v,q:fp(v,q),hair=HAIR,iris=0x8a4a26)
    s.sym(s.ear,skin);s.neck(skin,1.79)
    line=[(0,.0700),(.012,.0745),(.030,.0800),(.050,.0790),(.066,.0700),(.0735,.0520),(.0790,.0250),(.0840,.0000),(.0880,-.0200),(.0925,-.0230),(.0965,.0000),(.1000,.0330),(.1160,.0400),(.1330,.0220),(.1420,-.0200),(.1600,-.0600),(.2200,-.0820),(.3142,-.0840)]
    def cp(q):
        a=q['u']*22;k=tri(a+.5);o=fill(len(k),HAIR)*(1+.35*ss(.2,.9,k)*0+.0)[:,None];o=mix(o,mul(HAIR,.42),(k<.20));o=mix(o,mul(HAIR,1.9),(tri(a*3+q['v']*2.5)<.10)&(k>.3));o=mix(o,mul(SKIN,.55),(k<.16)*ss(.30,.02,q['v'])*.8);return dict(rgb=o,spec=.42+.25*np.sin(a*np.pi*2)+.10*np.sin(q['v']*40+np.floor(a)*2),ink=.9)
    knot=(0,.118,.075);s.cap(vis,line,knot,22,cp)
    K=c+V(*knot)*h;s.place['hair2']=('head',K);s.place['hair0']=('head',K+V(.03,.02,.05));s.place['hair1']=('hair0',K+V(.09,-.06,.12));s.place['hair3']=('head',c+V(0,.05,-.05)*h)
    def lp(q): o=fill(len(q['u']),HAIR);z=tri(q['v']*q['Lv']/.026+q['u']);o=mix(o,mul(HAIR,.45),(z<.16));o=mix(o,mul(HAIR,1.85),(tri(q['u']*4+q['v']*q['Lv']/.05)<.12)&(z>.3));o=mix(o,0x4a3630,ss(.80,1,q['v'])*.6);return dict(rgb=o,spec=.40+.30*(z-.5))
    met=steel(0xa9a4aa,EDGE,.002,wear=0);gold=steel(GOLD,0xffe39a,.0015,wear=0)
    def hw(P):
        d=np.linalg.norm(P-K,axis=1);a=ss(.03,.10,d);b=ss(.16,.27,d);o=np.zeros((len(P),len(BONES)));o[:,IX['hair2']]=1-a;o[:,IX['hair0']]=a*(1-b);o[:,IX['hair1']]=a*b;return o
    # a fountain of thick locs: up out of the tie, over, and down to his right and behind him
    rs=np.random.RandomState(5);L=[]
    for ring,(n_,el,ln,off) in enumerate(((5,1.18,.215,0),(8,.80,.235,.3),(10,.40,.245,.0),(7,.08,.225,.35))):
        for i in range(n_):
            az=(i+off+.25*rs.rand())/n_*2*np.pi-np.pi;front_=abs(az)>2.3
            if front_ and ring>1: continue
            L.append((az+.35,el+rs.uniform(-.08,.08),ln*(1+.16*math.cos(az-.9)+rs.uniform(-.10,.10))*(.66 if front_ else 1)))
    cuffs={2:.55,6:.62,11:.50,16:.66,20:.58}
    for i,(az,el,ln) in enumerate(L):
        d=V(math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el));v=norm(d*.9+V(.10,.35,.12));p0=K+V(math.sin(az)*.016,.002,math.cos(az)*.016)*math.cos(el);pts=[p0-v*.014,p0+v*.010];st=ln/5
        for j in range(5):
            v=norm(v+V(.05,-.34*(j+.35)*(.62+.38*math.cos(el)),.045)+rs.normal(0,.045,3));q_=pts[-1]+v*st;e=(q_-c-V(0,.015,.012)*h)/(V(.126,.140,.142)*h);l=np.linalg.norm(e)
            if l<1: q_=c+V(0,.015,.012)*h+e/l*V(.126,.140,.142)*h
            pts.append(q_)
        r=.0176*(1+.16*rs.rand());s.lock(pts,r,lp,hw,7,8,dens=.8)
        if i in cuffs: s.cuff(pts,cuffs[i],r*1.02,met,hw,l=.022)
    a=np.linspace(0,2*np.pi,13);kn=norm(V(.12,.80,.55));e1=norm(np.cross(kn,V(1,0,0)));e2=np.cross(kn,e1);P=np.array([[K+kn*(o_+.004)+(e1*math.cos(x)+e2*math.sin(x))*r_ for x in a] for o_,r_ in ((-.012,.040),(-.010,.0445),(.010,.0425),(.012,.038))]);P[:,-1]=P[:,0];s.surf(P,met,s.w1(hair2=1),P-K,'metal',wrap=True,name='tie')
    def front(P): t=ss(.02,.22,c[1]+.05*fig.hs-P[:,1]);o=np.zeros((len(P),len(BONES)));o[:,IX['head']]=1-t;o[:,IX['hair3']]=t;return o
    for sg in (1,-1):
        pts=[c+V(sg*.046,.070,-.050)*h,c+V(sg*.070,.066,-.063)*h,c+V(sg*.084,.030,-.050)*h,c+V(sg*.093,-.030,-.038)*h,c+V(sg*.098,-.090,-.036)*h,c+V(sg*.104,-.170,-.044)*h];s.lock(pts,.0062,lp,front,6,12,dens=.8);s.cuff(pts,.90,.0066,met,front,l=.020,nu=6)
    s.both('ear','head',c+V(.098,-.034,.004)*h)
    def er(): p=c+V(.0985,-.040,.0045)*h;aa_=np.linspace(0,2*np.pi,9);s.tube([p+V(.002,-.0,0)+V(0,math.cos(t)*.0105,math.sin(t)*.0105) for t in np.linspace(-1.2,4.3,9)],.0042,gold,s.w1(earA=1),6,'metal',name='earring',up=(1,0,0),caps=(.8,.8),low=2)
    s.sym(er)
    glove=fab(LEATH,trim=0x3a343c,tw=.004,folds=.5,mat=2);s.sym(s.hands,skin,glove=glove);s.sym(s.toes,skin);s.sym(s.sole,fab(0x1d1a20,folds=0,stitch=False,mat=2))
    from outfit_toussaint import dress;dress(s,skin)
    s.meta=dict(cls='defense',look='toussaint');return s
if __name__=='__main__':
    import time;t=time.time();s=build();t1=time.time();s.paint();s.visage.finish();out=sys.argv[1] if len(sys.argv)>1 else '../../dist/art/models/toussaint.js';print(s.save(out,'toussaint'),f'{t1-t:.1f}s {time.time()-t:.1f}s')
    cv2.imwrite(S_+'/shots/atlas.jpg',(s.img[...,::-1]*255).astype(np.uint8)) if (S_:=os.environ.get('FORGE_WORK')) else 0
