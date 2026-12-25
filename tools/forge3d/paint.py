"""Fabrics, flags, faces. A paint takes ctx (P points, N normals) and returns colours, or (colours, glow)."""
from kit import *
ART=os.path.join(os.environ.get('FORGE_ART',os.path.join(os.environ.get('FORGE_WORK','work'),'art')))
def C(h): return rgb(h) if isinstance(h,int) else np.array(h,float)
def fill(n,c): return np.repeat(C(c)[None],n,0)
def mix(a,b,t):
    t=np.asarray(t,float);return a*(1-t[:,None])+(b if np.ndim(b)==2 else C(b)[None])*t[:,None]
def flat(c): return lambda x:fill(len(x['P']),c)
def hsh(i,s=0): return np.abs(np.sin(np.asarray(i,float)*127.1+s*311.7)*43758.5453)%1
def aa(d,w=.0025): return np.clip(.5-d/w,0,1)  # 1 inside
def tri(x): return np.abs((x%1)-.5)*2
def grime(P,s=9,a=.08):
    n=np.sin(P[:,0]*s*7+3*np.sin(P[:,1]*s*3))*np.sin(P[:,1]*s*5+2*np.sin(P[:,2]*s*4));return 1-a*(n>.55)
def cloth(c,trim=None): return lambda x:fill(len(x['P']),c)*grime(x['P'],5,.06)[:,None]
def uvp(fuv,paint): # paint that works on local coordinates
    def f(x):
        u=fuv(x['P']);return paint(u[:,0],u[:,1],x)
    return f
# ---- woven and printed cloth in local coordinates (u,v in -1..1, v up)
def kente(u,v,x=None,a=0xd9a12a,b=0xb8322a,c=0x2f6b4a,d=0x24201f,k=3.2):
    y=v*k;row=np.floor(y).astype(int);f=y-np.floor(y);z=tri(u*1.5+f*.5*np.where(row%2,1,-1));o=fill(len(u),d);pal=[C(a),C(b),C(c),C(0x2a4a8a)]
    for i in range(4): o=mix(o,pal[(i)%4],((z*4).astype(int)==i).astype(float))
    o=mix(o,a,(np.abs(f-.5)>.42));return mix(o,d,(np.abs(f-.5)>.475))
def fringe(col,n=16): return lambda u,v,x:mix(fill(len(u),col),mul(col,.6),(tri(u*n/2)>.62))
def mul(c,k): return np.clip(C(c)*k,0,1)
def zig(base,line,ku=3,kv=2.,w=.2):
    def f(u,v,x=None):
        z=tri(v*kv+tri(u*ku)*.5);o=mix(fill(len(u),base),line,(z<w));dia=(np.abs(((u*ku)%1)-.5)+np.abs(((v*kv+.5)%1)-.5)<.17);return mix(o,line,dia)
    return f
def madras(a=0x6a3a8a,b=0xe8c060,c=0xf4ead0,d=0x9a4ab0):
    def f(u,v,x=None):
        o=fill(len(u),a);
        for q,k in ((u*2.2,1),(v*3.4,1)):
            z=q%1;o=mix(o,d,(np.abs(z-.25)<.13)*.7);o=mix(o,b,(np.abs(z-.62)<.045)*.8);o=mix(o,c,((np.abs(z-.75)<.02)|(np.abs(z-.12)<.018))*.85)
        return o
    return f
def camo(cols,s=9):
    def f(x):
        P=x['P'];o=fill(len(P),cols[0]);
        for i,c in enumerate(cols[1:]): o=mix(o,c,(np.sin(P[:,0]*s*(1.3+i*.4)+i*2+2.2*np.sin(P[:,1]*s*.9+i))+np.sin(P[:,1]*s*1.7+i*4+1.7*np.sin(P[:,2]*s))>.75))
        return o
    return f
def stars(P,s,seed=0): # scattered lattice: cell offset and id for stamped motifs
    q=np.floor(P*s);return (P*s-q-.5),hsh(q[:,0]*17+q[:,1]*57,seed)
def hibiscus(du,dv,r): # signed mask of a five petal flower, plus its heart
    a=np.arctan2(dv,du);d=np.hypot(du,dv);pet=.62+.38*np.abs(np.cos(a*2.5));return aa(d-r*pet,r*.12),aa(d-r*.22,r*.12),aa(np.abs((a*5/(2*np.pi))%1-.5)*2*d*.5-r*.02,r*.05)*(d<r*.55)
def stamp(o,u,v,pts,col,heart,r):
    for (a,b) in pts:
        p,h,l=hibiscus(u-a,v-b,r);o=mix(o,col,p);o=mix(o,heart,np.maximum(h,l*.7))
    return o
def trimmed(base,edge,w=.12,also=None): # border along the sides and the hem
    def f(u,v,x):
        o=base(u,v,x) if callable(base) else fill(len(u),base);m=(np.abs(u)>1-w)|(v<-1+w*.8);o=mix(o,edge,m)
        return o
    return f
# ---- flags on hanging cloth: u across, v up, both -1..1
def star(u,v,cx,cy,r,n=5,k=.45,a0=np.pi/2):
    a=np.arctan2(v-cy,u-cx)-a0;d=np.hypot(u-cx,v-cy);z=np.abs((a*n/(2*np.pi)+.5)%1-.5)*2;return d<r*(1-(1-k)*z)
def flag(n):
    def f(u,v,x=None):
        N=len(u);W=lambda c:fill(N,c);w=lambda o,c,m:mix(o,c,m)
        if n=='jamaica': o=W(0x1d7a3c);o=w(o,0x1c1a1c,np.abs(u)>np.abs(v));return w(o,0xf6c828,np.abs(np.abs(u)-np.abs(v))<.26)
        if n=='trinidad': q=u*.8+v;o=W(0xd2202c);o=w(o,0xf6f0e6,np.abs(q)<.62);return w(o,0x1c1a1e,np.abs(q)<.42)
        if n=='stlucia':
            o=W(0x5aa2e0);t=lambda s,b:(v>-.72+b)&(np.abs(u)<(s-v)*.5);o=w(o,0xf6f2ea,(v>-.75)&(np.abs(u)*1.9<(.72-v)));o=w(o,0x1d1a1e,(v>-.75)&(np.abs(u)*2.2<(.45-v)));return w(o,0xf6c828,(v>-.75)&(np.abs(u)*1.9<(-.05-v)))
        if n=='dominicana':
            o=w(W(0x1f3f94),0xce2030,(u*v)<0);o=w(o,0xf6f2ea,(np.abs(u)<.2)|(np.abs(v)<.14));return w(o,0x2f7a4a,(np.hypot(u,v*1.3)<.17))
        if n=='puertorico':
            o=w(W(0xd3242f),0xf6f2ea,(np.floor((u+1)*2.5)%2==1));t=(np.abs(u)<(v+.25)*.9)&(v<1);o=w(o,0x2a5fc0,(v>-.1)&(np.abs(u)<(v+.1)*1.05));return w(o,0xffffff,star(u,v,0,.62,.3))
        if n=='guyana':
            o=W(0x1b8a4a);a=np.abs(u);y=(1-v)/2;o=w(o,0xf6f2ea,a<(1-y)*1.02);o=w(o,0xf6cc28,a<(1-y)*.92);o=w(o,0x1c1a1c,a<(1-y*2)*1.02);return w(o,0xd2202c,a<(1-y*2)*.88)
        if n=='barbados':
            o=w(W(0x1d3f8c),0xf6c022,np.abs(u)<.58);b=((np.abs(u)<.035)&(v>-.42)&(v<.42))|((np.abs(np.hypot(u,(v-.32)*.9)-.27)<.05)&(v<.32))|((np.abs(np.abs(u)-.27)<.04)&(v>.28)&(v<.52))|((np.abs(u)<.09)&(np.abs(v-.40)<.06));return w(o,0x1a171c,b)
        if n=='cuba':
            o=w(W(0x20489c),0xf6f2ea,(np.floor((v+1)*2.5)%2==1));o=w(o,0xce2030,(u+1)<(1-np.abs(v))*1.1);return w(o,0xffffff,star(u,v,-.62,0,.24))
        if n=='antigua':
            o=W(0xc8202c);m=np.abs(u)<(v+1)*.5;o=w(o,0x1c1a1e,m);y=v;o=w(o,0xf6c828,m&(star(u,v,0,.12,.5,16,.62)));o=w(o,0x2a5fc0,m&(v<.12));return w(o,0xf6f2ea,m&(v<-.22))
        if n=='grenada':
            o=w(W(0x1f8a4a),0xf6c828,np.abs(v)>np.abs(u));o=w(o,0xc8202c,(np.abs(u)>.76)|(np.abs(v)>.76));o=w(o,0xc8202c,np.hypot(u,v)<.26);o=w(o,0xf6c828,star(u,v,0,0,.22))
            for a in (-.55,0,.55):
                for s in (-1,1): o=w(o,0xf6c828,star(u,v,a,s*.88,.1))
            return o
        if n=='bvi':
            o=W(0x35509c)
            for i,y in enumerate((.35,.12,-.11)): o=w(o,0xf2f0ea,np.abs(v-y-.06*np.sin(u*9))<.05)
            t=np.hypot(u*.9,(v+.55)*1.2)<.2;o=w(o,0xe8e4d8,t|(np.hypot(np.abs(u)-.2,(np.abs(v+.55)-.12))<.09)|(np.hypot(u,v+.33)<.08));return w(o,0x35509c,t&(np.abs(tri(u*5)-.5)<.12))
        if n=='haiti':
            o=W(0xefe9dc);o=w(o,0x34307e,(np.abs(u)<.045)&(v>-.1)&(v<.45));
            for k in range(7):
                a=np.pi*(k/6)*1.15-.23;c,s=np.cos(a),np.sin(a);t=(u*c+(v-.45)*s);q=np.abs(-(u)*s+(v-.45)*c+t*t*.5);o=w(o,0x34307e,(t>0)&(t<.6)&(q<.075*(1-t*1.3)))
            o=w(o,0x34307e,(np.abs(u)<.55)&(v>-.55)&(v<-.12+.12*(np.floor(u*6)%2)));o=w(o,0xefe9dc,(np.abs(u)<.13)&(v>-.55)&(v<-.3));o=w(o,0xc8303a,(np.abs(u)>.8)|(v<-.84)|(v>.86));return w(o,0xefe9dc,((np.abs(u)>.8)|(v<-.84))&(tri(v*5+u*3)<.35))
        if n=='usvi':
            o=W(0xeae0cc);im=cv2.imread(ART+'/defense_c.png')[548:624,1070:1156][:,:,::-1]/255.;yy=np.clip((.5-v*.9)*75,0,75);xx=np.clip((.5+u*.52)*85,0,85);s=np.stack([nd.map_coordinates(im[...,c],[yy,xx],order=1) for c in range(3)],1);m=(np.abs(v)<.5);d=np.abs(s-C(0xe8dcc6)).sum(1);return mix(o,s,(m&(d>.28)))
        return W(0xffffff)
    return f
def waves(base,line,y0=-.55,k=3.):
    def f(u,v,x=None):
        o=fill(len(u),base);a=(u*k)%1-.5;b=(v-y0)*2.2;r=np.hypot(a,b);o=mix(o,line,((np.abs(r-.36)<.07)|(np.abs(r-.18)<.05))&(b>-.02));return mix(o,line,(np.abs(v-y0+.16+.03*np.sin(u*k*6.28))<.05))
    return f
# ---- the butterfly plate worn by every shinobi of the islands
def plate(u,v,x=None,metal=0xb9bcc4):
    o=fill(len(u),metal);o=mix(o,mul(metal,1.18),(np.abs(u*.7+v*.7+.35)<.16));o=mix(o,mul(metal,.62),(np.maximum(np.abs(u),np.abs(v))>.90));q=np.hypot(np.abs(u)-.78,np.abs(v)-.7)<.075;o=mix(o,0x3a3640,q)
    a=np.abs(u)*1.35;b=v*1.1;up=(np.hypot((a-.40)/.40,(b-.22)/.34)<1)&(b>-.06);lo=(np.hypot((a-.30)/.27,(b+.28)/.30)<1);bd=np.hypot(a/.07,b/.42)<1;eye=np.hypot(a-.46,b-.28)<.10;return mix(o,0x2a242c,(((up|lo)&~eye)|bd))
def crest(o,x,kind,col,c=(0,1.52),r=.10,back=True,a=1.):
    """a large mark on the back (or chest) of a garment: what the player looks at most of the time"""
    P=x['P'];u=(P[:,0]-c[0])/r;v=(P[:,1]-c[1])/r;w=(x['N'][:,2]>.15) if back else (x['N'][:,2]<-.15);b=np.abs(u);d=np.hypot(u,v);t=np.arctan2(v,u)
    if kind=='butterfly': m=((np.hypot((b-.56)/.50,(v-.34)/.42)<1)&(v>-.05)|(np.hypot((b-.42)/.34,(v+.40)/.40)<1))&~(np.hypot(b-.62,v-.40)<.15)&~(np.hypot(b-.44,v+.46)<.10)|(np.hypot(u/.075,v/.62)<1)
    elif kind=='spiral': m=(np.abs(((d*2.6-t/(2*np.pi)))%1-.5)<.24)&(d<1.)|(np.abs(d-1.1)<.05)
    elif kind=='sun': m=(np.abs(d-.42)<.07)|(d<.22)|((d>.55)&(d<1.05)&(np.abs((t*8/np.pi)%1-.5)*2<(1.05-d)*1.5))
    elif kind=='turtle': m=((np.hypot(u/.58,v/.72)<1)&~((np.abs(tri(u*1.7+.5)-.0)<.12)|(tri(v*1.5+.5)<.12)))|(np.hypot(u,v-.90)<.20)|(np.hypot((b-.66)/.32,(v-.42)/.15)<1)|(np.hypot((b-.55)/.24,(v+.56)/.14)<1)
    elif kind=='wave': m=(np.abs(np.hypot((u%.8)-.4,v)-.30)<.07)&(v>-.05)|(np.abs(v+.22+.06*np.sin(u*8))<.06);m&=b<1.2
    elif kind=='hibiscus': p,h,l=hibiscus(u,v,1.);return mix(mix(o,col,p*w*a),mul(col,.45),np.maximum(h,l*.6)*w*a)
    elif kind=='trident': m=((b<.08)&(v>-1)&(v<.8))|((np.abs(np.hypot(u,(v-.45)*.9)-.55)<.09)&(v<.45))|((np.abs(b-.55)<.08)&(v>.4)&(v<.85))|((b<.18)&(np.abs(v-.85)<.12))
    elif kind=='piton': m=((v<.85-b*2.3)|(v<.35-np.abs(b-.55)*2.0))&(v>-.6)&~((v<.62-b*2.8)&(v>.25+.1*np.sin(u*30)))|(np.abs(v+.78)<.07)&(b<1)
    elif kind=='eye': m=(np.abs(np.hypot(u/1.,v/.52)-.9)<.12)|(np.hypot(u,v)<.26)|((d>1.05)&(d<1.35)&(np.abs((t*6/np.pi)%1-.5)<.2)&(v>0))
    elif kind=='moon': m=(d<.95)&(np.hypot(u-.36,v-.12)>.78)|(star(u,v,.45,.1,.24))
    else: m=d<.5
    return mix(o,col,m*w*a)
# ---- faces: drawn flat at high resolution, then laid on the front of the head
def face_art(o,S=768):
    """o: skin, iris, brow colour, eye shape... ; canvas spans x,y in -1..1 face units (1 unit = .105 * head size)"""
    im=np.zeros((S,S,4),np.float32);k=S/2;A=16
    def pt(p): return (np.array([[k+x*k,k-y*k] for x,y in p])*A).round().astype(np.int32)
    def poly(p,c,a=1.):
        m=np.zeros((S,S),np.uint8);cv2.fillPoly(m,[pt(p)],255,cv2.LINE_AA,4);put(m/255.*a,c)
    def put(m,c): im[...,:3]=im[...,:3]*(1-m[...,None])+C(c)*m[...,None];im[...,3]=np.maximum(im[...,3],m)
    def line(p,w,c,a=1.,taper=True,n=40):
        q=curve(p,n);m=np.zeros((S,S),np.uint8)
        for i in range(n):
            t=(i+.5)/n;ww=w*(math.sin(math.pi*min(1,max(0,t)))**.6 if taper else 1);cv2.line(m,tuple(int(z) for z in pt([q[i]])[0]),tuple(int(z) for z in pt([q[i+1]])[0]),255,max(1,int(ww*k)),cv2.LINE_AA,4)
        put(m/255.*a,c)
    sk=C(o['skin']);dk=np.clip(sk*[.60,.50,.55],0,1);fem=o.get('fem');I=C(o.get('iris',0x3a2418));lash=INK*.8;gl=o.get('glow')
    ey,ex=o.get('ey',.13),o.get('ex',.415);w,h=o.get('ew',.250 if fem else .245),o.get('eh',.165 if fem else .108);tilt=o.get('tilt',.055 if fem else .045)
    # cheek and nose planes
    poly([(-.06,-.02),(-.10,-.27),(-.02,-.31),(.0,-.29),(-.03,-.1)],dk,.55);line([(-.10,-.28),(-.03,-.335),(.0,-.325),(.03,-.335),(.10,-.28)],.030,mul(sk,.38),.9)
    for s in (-1,1):
        E=lambda x,y:(s*(ex+x*w),ey+y*h+x*tilt)
        top=curve([E(-1.0,-.28),E(-.55,.62),E(.1,1.0),E(.72,.72),E(1.08,.12)],22);bot=curve([E(1.08,.12),E(.55,-.72),E(-.1,-.92),E(-.7,-.72),E(-1.0,-.28)],22)
        poly([E(-1.2,.3),E(-.5,1.5),E(.6,1.55),E(1.35,.3),E(.6,-.2),E(-.6,-.2)],dk,.40)
        if gl: poly(np.vstack([top,bot]),gl)
        else:
            sc=np.zeros((S,S),np.uint8);cv2.fillPoly(sc,[pt(np.vstack([top,bot]))],255,cv2.LINE_AA,4);sc=sc/255.;put(sc,0xf6f2ec)
            r=.128 if fem else .096;cx,cy=s*(ex-.012),ey+(.012 if fem else .02)
            for rr,c,oy in ((r,I*.42,0),(r*.82,I,-.012),(r*.46,INK,0)):
                m=np.zeros((S,S),np.uint8);cv2.ellipse(m,tuple(int(z) for z in pt([(cx,cy+oy)])[0]),(int(rr*k*A*.86),int(rr*k*A*1.12)),0,0,360,255,-1,cv2.LINE_AA,4);put(m/255.*sc,c)
            m=np.zeros((S,S),np.uint8);cv2.circle(m,tuple(int(z) for z in pt([(cx-.035,cy+.055)])[0]),int(.027*k*A),255,-1,cv2.LINE_AA,4);put(m/255.*sc,0xffffff)
            sh=np.zeros((S,S),np.uint8);cv2.fillPoly(sh,[pt(np.vstack([top,top[::-1]-[0,h*.42]]))],255,cv2.LINE_AA,4);put(sh/255.*sc*.42,0x4a3a5a)
        line(top,.060 if fem else .056,lash,1,False);line([E(.72,.72),E(1.08,.14),E(1.42 if fem else 1.2,.55 if fem else .0)],.052,lash)
        line(bot[6:],.020,mul(sk,.32),.85)
        if fem: line([E(-.8,.95),E(0,1.62),E(1.1,.95)],.018,mul(sk,.42),.9)
        if o.get('shadow'): poly([E(-.9,.4),E(-.2,1.5),E(1.2,1.1),E(1.6,.75),E(1.05,.2),E(.3,1.0)],o['shadow'],.65)
        a=o.get('brow',.6);by=ey+h*1.05+.105;bw=.062 if fem else .090
        line([(s*(ex-w*1.12),by-.085*a),(s*(ex-w*.3),by-.005*a+.01),(s*(ex+w*.7),by+.075*a),(s*(ex+w*1.38),by+.01*a)],bw,o.get('browc',0x1a1214))
        if o.get('fierce'): line([(s*.075,ey+.17),(s*.045,ey+.05)],.020,mul(sk,.40),.9)
    # mouth
    my=-.55;mo=o.get('mouth','flat');lip=C(o['lip']) if 'lip' in o else None
    if lip is not None: poly(curve([(-.20,my),(-.08,my+.055),(0,my+.035),(.08,my+.055),(.20,my)],16).tolist()+curve([(.20,my),(.08,my-.085),(0,my-.095),(-.08,my-.085),(-.20,my)],16).tolist(),lip);line([(-.06,my-.05),(.03,my-.05)],.018,np.clip(lip*1.5,0,1),.6)
    if mo=='grin':
        t=curve([(-.33,my+.09),(-.12,my+.02),(.12,my+.02),(.36,my+.13)],16);b=curve([(.36,my+.13),(.2,my-.10),(0,my-.155),(-.18,my-.11),(-.33,my+.09)],16);poly(np.vstack([t,b]),0xf8f4ee);line([(-.27,my+.0),(0,my-.055),(.29,my+.02)],.012,0x9a8a8a);line(t,.030,lash,1,False);line(b,.030,lash,1,False)
    elif mo=='smirk': line([(-.20,my-.01),(0,my-.02),(.16,my+.015),(.27,my+.085)],.032,lash)
    elif mo=='frown': line([(-.22,my-.045),(-.07,my+.012),(.07,my+.012),(.22,my-.045)],.034,lash)
    else: line([(-.21,my-.012),(-.05,my+.008),(.05,my+.008),(.21,my-.012)],.032,lash)
    line([(-.08,my-.155),(0,my-.17),(.08,my-.155)],.020,dk,.8)
    bc=o.get('beardc',0x1a1214);b=o.get('beard')
    if b in('goatee','full'):
        poly([(-.20,my-.17),(-.10,my-.12),(.10,my-.12),(.20,my-.17),(.17,-.95),(.0,-1.05),(-.17,-.95)],bc,.95);
        for s in (-1,1): line([(s*.02,my+.13),(s*.13,my+.115),(s*.27,my+.03),(s*.29,my-.14),(s*.20,my-.3)],.050 if b=='goatee' else .085,bc,.95,False)
    if b=='chin': poly([(-.10,my-.20),(.10,my-.20),(.085,-1.0),(-.085,-1.0)],bc,.95);[line([(s*.03,my+.12),(s*.13,my+.10),(s*.22,my+.05)],.036,bc) for s in (-1,1)]
    if b=='full':
        for s in (-1,1): poly([(s*.26,my-.02),(s*.62,-.18),(s*.86,.02),(s*.9,-.4),(s*.62,-.85),(s*.1,-1.08),(s*.12,my-.17)],bc,.97)
    for q in o.get('marks',[]):
        kind,c=q[0],q[1]
        if kind=='claw': [line([(q[2]*(.50+i*.11),-.10-i*.05),(q[2]*(.36+i*.10),-.20-i*.05)],.045,c) for i in range(3)]
        if kind=='war': [line([(s*(.36),-.13-i*.10),(s*(.72),-.05-i*.10)],.046,c) for i in range(2) for s in (-1,1)]
        if kind=='dots': [cv2.circle(im,(int(k+s*(.40+i*.10)*k),int(k-(-.13-.02*(i%2))*k)),int(.022*k),(*C(c),1.),-1,cv2.LINE_AA) for i in range(4) for s in (-1,1)]
        if kind=='freckles': [cv2.circle(im,(int(k+s*(.22+i*.09)*k),int(k-(-.14+.05*(i%2))*k)),int(.012*k),(*mul(sk,.55),1.),-1,cv2.LINE_AA) for i in range(4) for s in (-1,1)]
        if kind=='scar': line([(.52,-.02),(.60,-.16),(.50,-.30)],.026,c)
        if kind=='line': [line([(s*.42,-.12),(s*.52,-.24),(s*.44,-.36)],.028,c) for s in (-1,1)]
    return im
