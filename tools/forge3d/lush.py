"""KARUKERA's inked surfaces: column rock, brushed grass, paving, mossy bark, walls, roof tiles, riveted plates, leaf masses, ferns.
   Pen lines sit on painted planes, the way a background artist finishes a cel.
   python3 lush.py <out_dir> [--pack]    writes <name>.png; --pack also writes dist/art/textures-lush.js (loaded by KARUKERA only)"""
import sys,base64,math,cv2,numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.')
import ground as G
from ground import noise,warp,hexc,tones,mix,step,cells,bevel,N
rngs=lambda s:np.random.default_rng(s)
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)
def isoline(f,levels,w):
    """thin pen lines along the levels of a smooth field, w = half width in pixels"""
    p=np.pad(f,8,mode='wrap');gx=cv2.Sobel(p,cv2.CV_64F,1,0,ksize=5)[8:-8,8:-8]/48;gy=cv2.Sobel(p,cv2.CV_64F,0,1,ksize=5)[8:-8,8:-8]/48;g=np.hypot(gx,gy)+1e-5;o=np.zeros_like(f)
    for l in levels:o=np.maximum(o,np.clip(1.4-np.abs(f-l)/g/np.maximum(w,.01),0,1))
    return np.clip(o,0,1)
def pen(n,seed,length,width,angle,spread=.25,wob=.12,branch=.0,taper=True,dens=None,step_=6):
    """n pen strokes that swell and thin out, wrapped at the borders"""
    r=rngs(seed);c=np.zeros((N*3//2,N*3//2),np.uint8);S=N//4
    def walk(x,y,a,l,w):
        k=max(2,int(l/step_))
        for i in range(k):
            t=i/k;ww=w*(math.sin(math.pi*min(1,t*.96+.04))**.6 if taper else 1);nx,ny=x+math.cos(a)*step_,y+math.sin(a)*step_
            for ox in(-N,0,N):
                for oy in(-N,0,N):
                    X,Y=x+ox+S,y+oy+S
                    if -40<X<N*1.5+40 and -40<Y<N*1.5+40:cv2.line(c,(int(X*8),int(Y*8)),(int((nx+ox+S)*8),int((ny+oy+S)*8)),255,max(1,int(round(ww))),cv2.LINE_AA,3)
            x,y=nx,ny;a+=r.normal()*wob
            if branch and r.random()<branch and l>40:walk(x,y,a+r.choice([-1,1])*r.uniform(.4,1.1),l*(1-t)*.5,w*.7)
    m=0
    while m<n:
        x,y=r.random(2)*N
        if dens is not None and r.random()>dens[int(y),int(x)]:m+=.12;continue
        walk(x,y,angle+r.normal()*spread,length*r.uniform(.45,1.4),width*r.uniform(.6,1.3));m+=1
    return c[S:S+N,S:S+N].astype(np.float32)/255
shade=lambda b,k:b*k[...,None]
INKB=0x1c1210
def columns(cols,ink,moss,seed,gx=8,gy=3,lichen=True):
    """tall fluted stone. Each column is one tone with a lit left flank and a shaded right one, clefts are drawn with the pen"""
    X=xx/N+(noise(90,170,seed=seed)-.5)*.085+(noise(30,54,seed=seed+1)-.5)*.026+(noise(9,16,seed=seed+30)-.5)*.006;Y=yy/N+(noise(110,50,seed=seed+2)-.5)*.13+(noise(24,18,seed=seed+31)-.5)*.02
    r=rngs(seed+3);w=r.uniform(.6,1.5,gx);w/=w.sum();ed=np.concatenate([[0],np.cumsum(w)]);u=X%1;ci=np.clip(np.searchsorted(ed,u.ravel(),side='right')-1,0,gx-1).reshape(u.shape);lo=ed[ci];ww=w[ci];s=(u-lo)/ww
    off=r.random(gx);rows=[np.sort(np.concatenate([r.random(gy-1)*.75+.12,[1.0]])) for _ in range(gx)];v=(Y+off[ci])%1;ri=np.zeros_like(ci);bd=np.full(u.shape,9.)
    for k in range(gy):
        cut=np.array([rows[c][k] for c in range(gx)])[ci];ri+=(v>cut).astype(int);bd=np.minimum(bd,np.minimum(np.abs(v-cut),np.abs(v-cut+1)))
    tone=r.random((gx,gy+1))[ci,np.minimum(ri,gy)]
    e=np.minimum(s,1-s)*ww                                             # distance to a cleft, in texture widths
    round_=np.sin(np.clip(s,0,1)*math.pi)**.55;flank=np.clip(.62-s,-.6,.6)
    g=warp(noise(30,170,seed=seed+4),40,80,seed+5);b=tones(np.clip(tone*.46+g*.34+.20*round_,0,1),cols,.10)
    b=shade(b,1+.24*flank*(1-.35*round_)-.10*(1-round_));b=shade(b,.955+.09*step(noise(7,44,seed=seed+6),.3,.8))
    # ledges: a lit lip above each break, a shadow below it
    sg=(np.stack([(v-np.array([rows[c][k] for c in range(gx)])[ci]) for k in range(gy)]));near=np.take_along_axis(sg,np.abs(sg).argmin(0)[None],0)[0]
    b=shade(b,1+.16*np.exp(-((near+.016)/.012)**2)-.20*np.exp(-((near-.020)/.018)**2))
    t=noise(60,40,seed=seed+7);cleft=1-step(e,.0022+.0058*t,.0058+.0095*t);brk=(1-step(bd,.0010+.0040*noise(44,20,seed=seed+8),.0030+.0062*noise(44,20,seed=seed+8)))*step(noise(80,30,seed=seed+9),.22,.34)
    b=mix(b,ink,np.maximum(cleft*.88,brk*.74))
    field=warp(noise(70,120,seed=seed+10),60,70,seed+11);on=step(noise(46,60,seed=seed+12),.52,.66);b=shade(b,1-.10*step(field,.5,.52)*(1-step(field,.60,.75))+.07*step(field,.44,.49)*(1-step(field,.49,.50)));b=mix(b,ink,isoline(field,(.50,),.8+1.0*noise(26,40,seed=seed+13))*on*.55)
    b=mix(b,ink,pen(46,seed+14,56,2.4,1.45,.5,.24,.11)*.70);dark=np.clip((s-.62)*3,0,1);b=mix(b,ink,pen(560,seed+15,15,1.5,2.2,.12,.04,dens=dark*.9)*.42)
    b=mix(b,0xfff4dc,pen(110,seed+16,46,2.2,1.55,.12,.05,dens=np.clip((.4-s)*3,0,1))*.42)
    if moss:
        f=noise(100,150,seed=seed+17)*.62+noise(22,34,seed=seed+18)*.26+noise(6,9,seed=seed+19)*.12;m=step(f,moss,moss+.012);rim=step(f,moss-.016,moss-.004)*(1-m);b=mix(b,ink,rim*.7);mg=tones(noise(20,14,seed=seed+20),[0x3e6b2c,0x4d7f34,0x639a3f,0x80b44c],.16);b=b*(1-m[...,None])+mg*m[...,None]
    return b
def rock():return columns([0xa07a62,0xb48c70,0xc79f80,0xd8b392,0xe8caa8],0x34211c,.86,101,6,3)
def rock_grey():return columns([0x77707a,0x8c848a,0xa39a99,0xbab0a9,0xd0c6ba],0x1d1822,.86,161,7,3)
def grass():
    a=warp(noise(120,90,seed=1),60,120,2)*.6+noise(30,18,seed=3)*.4;b=tones(a,[0x2f7a34,0x3f9138,0x55a63f,0x72ba48],.09);d=np.clip((a-.25)*1.6,0,1)
    b=mix(b,0x1f5a2c,pen(1500,31,17,2.6,-1.62,.42,.10,dens=1-d*.75)*.55);b=mix(b,0x9bd45a,pen(1700,32,16,2.4,-1.52,.42,.10,dens=d)*.60);return mix(b,0xc6ec7c,pen(240,33,15,2.4,-1.5,.5,.1,dens=d)*.6)
def dirt():
    a=warp(noise(170,90,seed=11),50,120,12)*.7+noise(36,18,seed=13)*.3;b=tones(a,[0xa87c50,0xbb8e5e,0xcda06e,0xdeb684],.08)
    b=mix(b,0x6a4527,pen(60,14,90,2.6,.1,.5,.22,.08)*.55);b=mix(b,0x7d5433,pen(520,15,13,2.,.1,.2)*.4);b=mix(b,0xf2d6a6,pen(420,16,16,2.2,.05,.2)*.5)
    d,e,v,t,i=cells(44,17,1.3,.9,1.);on=(v>.92);R=.12+.24*np.clip(t+.5,0,1);b=mix(b,0x5e4028,step(R+.06-d,.0,.04)*on*.55);return mix(b,0xd9b98c,step(R-d,.0,.04)*on*.85)
def stone():
    """courtyard slabs, cut by hand: courses of different length, corners worn, pen cracks"""
    r=rngs(41);rows=8;Y=yy/N+(noise(240,60,seed=42)-.5)*.010;X=xx/N+(noise(60,240,seed=43)-.5)*.010;ro=np.floor((Y%1)*rows).astype(int)%rows;v=((Y%1)*rows)%1;b=np.zeros((N,N));e=np.minimum(v,1-v)/rows;val=np.zeros((N,N));cut=[]
    for k in range(rows):
        n=r.integers(4,7);w=r.uniform(.7,1.35,n);w/=w.sum();c=np.concatenate([[0],np.cumsum(w)]);o=r.random();m=ro==k;u=(X[m]+o)%1;i=np.clip(np.searchsorted(c,u,side='right')-1,0,n-1);e[m]=np.minimum(e[m],np.minimum(u-c[i],c[i+1]-u));val[m]=r.random(n)[i]
    b=tones(np.clip(val*.58+warp(noise(110,70,seed=44),40,90,45)*.42,0,1),[0x9d9488,0xaea595,0xbfb6a3,0xd0c7b2],.14);b=shade(b,1+.10*bevel(np.minimum(e*rows,.5),.0,.10));b=shade(b,.96+.08*noise(18,9,seed=46))
    j=1-step(e,.0012+.0020*noise(40,seed=47),.0034+.0030*noise(40,seed=47));b=mix(b,0x241c1c,j*.90);b=mix(b,0x2b2222,pen(20,48,90,2.2,.6,1.2,.24,.10)*.7);b=mix(b,0x6c6258,pen(420,49,16,1.7,.75,.12,.03)*.42);b=mix(b,0xf0e8d4,pen(150,50,30,2.,.03,.06,.02)*.5)
    m=step((1-step(e,.002,.013))*.5+noise(60,seed=51)*.6,.86,.89);return mix(b,0x6a9048,m*.8)
def bark():
    """pale silk-cotton bark under torn sheets of moss"""
    g=warp(noise(22,260,seed=61),50,130,62);b=tones(g,[0x8f8c84,0xa7a498,0xbfbcae,0xd6d3c4],.10);b=shade(b,1+.16*bevel(g,.15,.85));b=mix(b,0x2b2a2c,isoline(g,(.3,.52,.74),1.1+1.1*noise(20,80,seed=63))*.72);b=mix(b,0x35332f,pen(150,64,56,2.2,1.57,.12,.10)*.6);b=mix(b,0x8a867a,pen(50,65,40,2.4,.02,.1)*.6)
    f=warp(noise(120,250,seed=66),70,110,67)*.70+noise(18,34,seed=68)*.20+noise(5,11,seed=69)*.10;m=step(f,.54,.552);rim=step(f,.522,.53)*(1-m);b=mix(b,0x14221a,rim*.85);mg=tones(warp(noise(26,44,seed=70),30,60,71),[0x1f5a30,0x2c7238,0x3c8a40,0x58a548],.10);mg=mix(mg,0x123a20,pen(420,72,18,2.2,1.57,.4)*.55);mg=mix(mg,0x8ccb5c,pen(280,73,14,2.2,1.57,.4)*.55);return b*(1-m[...,None])+mg*m[...,None]
def plaster():
    a=warp(noise(200,130,seed=81),60,140,82)*.7+noise(26,60,seed=83)*.3;b=tones(a,[0xd3cbbb,0xe2dbcb,0xefe9da,0xf8f3e6],.12);b=mix(b,0x8f8576,pen(130,84,120,3.,1.57,.03,.02)*.28);b=mix(b,0x6a6156,pen(300,85,15,1.6,.8,.1,.03,dens=step(noise(140,seed=86),.55,.8))*.45);b=mix(b,0x38302a,pen(16,87,170,2.8,1.2,.9,.22,.12)*.75);return mix(b,0xffffff,pen(70,88,44,2.6,.02,.05,.02)*.5)
def tiles():
    """rounded roof tiles in white, to be tinted; the run of the roof is down the picture"""
    n,m=12,10;v=yy/N*m;row=np.floor(v).astype(int);u=xx/N*n+.5*(row%2);col=np.floor(u).astype(int)%n;fu=u%1;fv=v%1;lip=.80-.0*fu;arc=fv-(.56+.40*np.sqrt(np.clip(1-((fu-.5)*2)**2,0,1)));val=rngs(91).random((m,n))[row%m,col];k=.80+.20*val;b=np.ones((N,N,3))*np.array([.94,.95,.96]);b=shade(b,k*(.80+.26*np.clip(1-np.abs(fu-.36)*1.7,0,1)));b=shade(b,1-.30*step(arc,0,.02)-.22*step(.16-fv,0,.16))
    b=mix(b,0x161216,(1-step(np.abs(arc),.030,.075))*.92);side=(1-step(np.minimum(fu,1-fu),.012,.05))*(arc<0);b=mix(b,0x161216,side*.75);return mix(b,0x241c20,pen(26,92,60,2.4,1.4,.6,.2,.1)*.6)
def plates_():
    """riveted sheet iron, stained"""
    n,m=4,5;r=rngs(95);v=yy/N*m;row=np.floor(v).astype(int);u=xx/N*n+.5*(row%2);col=np.floor(u).astype(int)%n;fu,fv=u%1,v%1;val=r.random((m,n))[row%m,col];a=warp(noise(120,160,seed=96),40,90,97);b=tones(np.clip(val*.45+a*.55,0,1),[0x8d8c96,0xa3a2aa,0xb9b8bc,0xd0cfd0],.12);e=np.minimum(np.minimum(fu,1-fu)/n,np.minimum(fv,1-fv)/m)
    b=shade(b,1+.10*bevel(np.minimum(e*8,.5),0,.12));b=mix(b,0x16131a,(1-step(e,.0020,.0046))*.92);gx=(fu*7)%1-.5;gy=(fv-.09)*14;rv=np.minimum(np.hypot(gx,gy*.72),np.hypot(gx,(fv-.91)*14*.72));b=mix(b,0x1c181e,(1-step(rv,.17,.24))*.9);b=mix(b,0xe9e8ea,(1-step(rv,.09,.14))*.9)
    ru=step(noise(90,190,seed=98)*.7+noise(18,60,seed=99)*.3,.70,.76);b=mix(b,0x9a5a34,ru*.62);b=mix(b,0x5a2e1c,pen(120,100,110,3.4,1.57,.03,.02,dens=ru)*.6);return mix(b,0x241f28,pen(240,101,18,1.7,.9,.1,.03)*.45)
def planks():
    n=7;c=np.floor(xx/N*n).astype(int);r=rngs(111);off=r.random(n)[c];s=np.floor((yy/N*2+off)%2).astype(int);k=r.random((n,2))[c,s];u=(xx/N*n)%1;v=(yy/N*2+off)%1;g=warp(noise(9,260,seed=112),22,90,113);b=tones(np.clip(k*.5+g*.5,0,1),[0x8a5a36,0xa06c42,0xb58050,0xca9662],.14)
    b=mix(b,0x2e1a10,isoline(g,(.35,.62),.9+.6*noise(20,120,seed=114))*step(noise(40,160,seed=115),.4,.55)*.6);b=mix(b,0x23130c,(1-step(np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)*3.4),.018,.05))*.92);b=mix(b,0xe8bd88,(1-step(np.abs(u-.10),.012,.03))*.5);nail=np.minimum(np.hypot((u-.24),(v-.05)*3.4),np.hypot((u-.76),(v-.05)*3.4));return mix(b,0x1a0f0a,(1-step(nail,.03,.05))*.9)
# ---- cut-outs, drawn big and shrunk
def rgba(col,a):return np.dstack([np.clip(col,0,1),np.clip(a,0,1)])
def mass(name,cols,ink,seed,S=1024,flower=None):
    """a rounded mass of leaves: scalloped silhouette with a pen outline, bunches of lit leaf marks, a dark belly"""
    r=rngs(seed);a=np.zeros((S,S),np.uint8);C=S/2;bl=[]
    for i in range(15):
        t=i/15*2*math.pi;R=S*(.262+.03*r.random());bl.append((C+math.cos(t)*R*1.08,C+math.sin(t)*R*.92,S*r.uniform(.105,.145)))
    for q in range(12):bl.append((C+r.normal()*S*.13,C+r.normal()*S*.12,S*r.uniform(.13,.17)))
    bl=[(min(max(x,q*1.13+14),S-14-q*1.13),min(max(y,q*1.13+14),S-14-q*1.13),q) for x,y,q in bl]
    for x,y,q in bl:
        P=[]
        for k in range(44):
            t=k/44*2*math.pi;P.append((x+math.cos(t)*q*(1+.085*abs(math.sin(t*5.5+x))+.03*r.random()),y+math.sin(t)*q*(1+.085*abs(math.sin(t*5.5+x))+.03*r.random())))
        cv2.fillPoly(a,[np.array(P,np.int32)],255,cv2.LINE_AA)
    al=a.astype(np.float32)/255;img=np.zeros((S,S,3))+hexc(cols[0]);Y,X=np.mgrid[0:S,0:S]/S
    order=sorted(bl,key=lambda b:-(b[1]))
    for x,y,q in order:                                             # each bunch: shade, body, light from the upper left, its own pen contour below
        d=np.hypot(X*S-x,(Y*S-y))/q;m=step(1.02-d,0,.05)*al;l=np.clip(.5-((X*S-x)*.42+(Y*S-y)*.85)/q*.55,0,1)*np.clip(1.25-Y,.35,1);w=noise(26,20,seed=seed+3,n=N)[:S,:S] if S<=N else l
        t=tones(np.clip(l*.85+(w-.5)*.35,0,1),cols[1:],.06);img=img*(1-m[...,None])+t*m[...,None];rim=step(d,.93,.975)*(1-step(d,1.0,1.04))*al*np.clip(((X*S-x)*.35+(Y*S-y))/q+.25,0,1);img=img*(1-rim[...,None]*.8)+hexc(ink)*rim[...,None]*.8
    def leafs(n,col,lit,sz,al_):
        c=np.zeros((S,S),np.uint8)
        for _ in range(n):
            x,y,q=bl[r.integers(len(bl))];t=r.random()*6.28;k=r.random()**.5*q*.95;px,py=x+math.cos(t)*k,y+math.sin(t)*k;up=(px-x)*.42+(py-y)*.85
            if (up<q*.1)!=lit:continue
            an=r.normal()*.7+(-.9 if px>x else 3.9);L=sz*r.uniform(.7,1.3);p=[(px,py),(px+math.cos(an-.5)*L*.5,py+math.sin(an-.5)*L*.5),(px+math.cos(an)*L,py+math.sin(an)*L),(px+math.cos(an+.5)*L*.5,py+math.sin(an+.5)*L*.5)];cv2.fillPoly(c,[np.array(np.array(p)*8,np.int32)],255,cv2.LINE_AA,3)
        return c.astype(np.float32)/255*al*al_
    for n,col,lit,sz,q in((950,cols[-1],True,20,.85),(620,cols[0],False,22,.75),(240,ink,False,20,.6),(260,flower or 0xe4f59a,True,15,.9)):
        m=leafs(n,col,lit,sz,q);img=img*(1-m[...,None])+hexc(col)*m[...,None]
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19));out=cv2.dilate(a,k).astype(np.float32)/255;out=cv2.GaussianBlur(out,(0,0),1.2);img=img*al[...,None]+hexc(ink)*(1-al[...,None]);return rgba(img,out)
def fern(S=1024):
    """one frond, stem at the bottom: the plant is seven of them bent outwards"""
    r=rngs(77);im=np.zeros((S,S,3),np.float32)+hexc(0x123a22);a=np.zeros((S,S),np.float32)
    def poly(p,col,line=None):
        for q,c in((line,0x0f2f1e),(0,col)):
            if q is None:continue
            m=np.zeros((S,S),np.uint8);P=np.round(np.array(p,np.float32)*16).astype(np.int32)
            if q:cv2.polylines(m,[P],True,255,q,cv2.LINE_AA,4)
            cv2.fillPoly(m,[P],255,cv2.LINE_AA,4);k=m.astype(np.float32)/255;im[:]=im*(1-k[...,None])+hexc(c)*k[...,None];a[:]=np.maximum(a,k)
    n=15;stem=lambda t:(S*.5+math.sin(t*2.2)*S*.02,S*(.985-.93*t))
    for k in range(n,-1,-1):
        t=.05+k/n*.92;x,y=stem(t);w=S*.44*math.sin(math.pi*min(1,(t*.86+.16)))**.8*(1-.25*t)+S*.03
        for sd in(-1,1):
            an=-math.pi/2+sd*(1.12-.55*t);dx,dy=math.cos(an),math.sin(an);px,py=-dy,dx;h=w*.17+S*.008;tip=(x+dx*w,y+dy*w-w*.03)
            up=[(x+dx*w*u+px*h*math.sin(math.pi*min(1,u*1.02+.08))*q,y+dy*w*u+py*h*math.sin(math.pi*min(1,u*1.02+.08))*q) for q in(1,) for u in np.linspace(0,1,9)];dn=[(x+dx*w*u-px*h*math.sin(math.pi*min(1,u*1.02+.08)),y+dy*w*u-py*h*math.sin(math.pi*min(1,u*1.02+.08))) for u in np.linspace(1,0,9)]
            poly(up+dn,[0x3f9a3e,0x4fae48,0x61bd50][int(r.integers(3))],9);mid=[(x+dx*w*u,y+dy*w*u) for u in np.linspace(.04,.96,8)];lo=dn if sd>0 else up[::-1];poly(mid+[lo[i] for i in range(9)],0x2c7a38)
    st=[stem(t) for t in np.linspace(0,.97,20)];poly([(x-S*.010*(1.3-i/20),y) for i,(x,y) in enumerate(st)]+[(x+S*.010*(1.3-i/20),y) for i,(x,y) in list(enumerate(st))[::-1]],0xa8cf5a,6)
    return rgba(im,a)

def blades(S=512):
    r=rngs(9);img=np.zeros((S,S,3))+hexc(0x1d5a2c);a=np.zeros((S,S),np.float32)
    for i in range(26):
        x=S*(.12+.76*r.random());h=S*r.uniform(.42,.97)*(1-.45*abs(x/S-.5)*1.4);ln=(x/S-.5)*S*.55+r.normal()*S*.07;w=S*r.uniform(.026,.040);L=[];R=[]
        for j in range(9):
            t=j/8;cx=x+ln*t**1.7;y=S-h*t;q=w*(1-t)**.75+.6;L.append((cx-q,y));R.append((cx+q,y))
        P=np.array(np.array(L+R[::-1])*8,np.int32);m=np.zeros((S,S),np.uint8);cv2.fillPoly(m,[P],255,cv2.LINE_AA,3);cv2.polylines(m,[P],True,255,9,cv2.LINE_AA,3);m=m/255.;img=img*(1-m[...,None])+hexc(0x17462a)*m[...,None];a=np.maximum(a,m);m=np.zeros((S,S),np.uint8);cv2.fillPoly(m,[P],255,cv2.LINE_AA,3);m=m/255.;t=np.clip((S-np.mgrid[0:S,0:S][0])/h,0,1);k=r.random()*.25;c=hexc(0x2f8038)*(1-t[...,None])+hexc([0x8fd455,0xa8e060,0x74c44c][i%3])*t[...,None];img=img*(1-m[...,None])+c*m[...,None]
    return rgba(img,a)
def facade(S=2048):
    """what is nailed on a Creole front: windows, doors, rails, lace, a shop shutter. 4 x 4 cells"""
    c=S//4;img=np.zeros((S,S,3),np.float32)+.08;a=np.zeros((S,S),np.float32);r=rngs(5)
    def poly(p,col,k=1.,al=True):
        q=np.array(p,np.float32);x0,y0=np.maximum(0,q.min(0)-3).astype(int);x1,y1=np.minimum(S,q.max(0)+4).astype(int)
        if x1<=x0 or y1<=y0:return
        m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[np.round((q-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4);m=m.astype(np.float32)/255*k;s_=(slice(y0,y1),slice(x0,x1));img[s_]=img[s_]*(1-m[...,None])+hexc(col)*m[...,None]
        if al:a[s_]=np.maximum(a[s_],m)
    R=lambda x,y,w,h,col,k=1.:poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],col,k);dark=0x17121a
    def ink(x,y,w,h,t=7):
        for q in((x-t/2,y-t/2,w+t,t),(x-t/2,y+h-t/2,w+t,t),(x-t/2,y-t/2,t,h+t),(x+w-t/2,y-t/2,t,h+t)):R(*q,dark)
    def glass(x,y,w,h):
        R(x,y,w,h,0x1f3f7c);poly([(x,y),(x+w,y),(x+w,y+h*.42),(x,y+h*.75)],0x3f74c0);poly([(x+w*.1,y+h*.62),(x+w*.55,y),(x+w*.8,y),(x+w*.1,y+h*.98)],0x86b8ec,.8);R(x,y,w,h*.12,0x122a58,.8)
    def louvre(x,y,w,h,col,lit,low):
        R(x,y,w,h,col);n=int(h/21);m=16
        for i in range(n):
            yy_=y+m+i*(h-2*m)/n;q=(h-2*m)/n;R(x+m,yy_,w-2*m,q*.55,lit);R(x+m,yy_+q*.55,w-2*m,q*.45,low)
        ink(x,y,w,h);R(x+3,y+3,5,h-6,0xffffff,.35)
    def window(X,Y,cols,arch=False):
        x,y=X*c+18,Y*c+26;w,h=c-36,c-66;R(x+w*.24-14,y-14,w*.52+28,h+28,0xf4ecdc);ink(x+w*.24-14,y-14,w*.52+28,h+28);glass(x+w*.24,y,w*.52,h);R(x+w*.5-6,y,12,h,0xf4ecdc);R(x+w*.24,y+h*.46,w*.52,11,0xf4ecdc);ink(x+w*.24,y,w*.52,h,6)
        louvre(x,y-4,w*.25,h+8,*cols);louvre(x+w*.75,y-4,w*.25,h+8,*cols);R(x+w*.18,y+h+12,w*.64,16,0xe6dcc8);ink(x+w*.18,y+h+12,w*.64,16,6);poly([(x+w*.2,y+h+30),(x+w*.8,y+h+30),(x+w*.78,y+h+40),(x+w*.22,y+h+40)],dark,.35)
    window(0,0,(0x2f8a5c,0x58b880,0x1c5c40));window(1,0,(0xc83f32,0xec6a52,0x86241f));window(2,0,(0x2f62b8,0x5b92e0,0x1c3f7e));window(3,0,(0xe0a030,0xf8cc60,0x9a6418))
    for X,cols in((0,(0x2a8f94,0x56c0be,0x186064)),(1,(0xf0e6d0,0xffffff,0xbcae94))):   # round-headed
        x,y=X*c+24,c+22;w,h=c-48,c-44;cx=x+w/2;rr_=w*.40;arc=lambda q,o=0:[(cx+math.cos(t)*q,y+w*.42+math.sin(t)*q) for t in np.linspace(math.pi,2*math.pi,26)];poly([(cx-rr_-22,y+h)]+arc(rr_+22)+[(cx+rr_+22,y+h)],dark);poly([(cx-rr_-15,y+h-6)]+arc(rr_+15)+[(cx+rr_+15,y+h-6)],0xf4ecdc);poly([(cx-rr_+1,y+h-16)]+arc(rr_)+[(cx+rr_-1,y+h-16)],dark);poly([(cx-rr_+8,y+h-22)]+arc(rr_-7)+[(cx+rr_-8,y+h-22)],0x3466ae);poly([(cx-rr_*.7,y+h*.7),(cx,y+w*.1),(cx+rr_*.5,y+w*.12),(cx-rr_*.7,y+h*.94)],0x86b8ec,.75)
        for t in(-60,-90,-120):poly([(cx+math.cos(math.radians(t-2))*8,y+w*.42+math.sin(math.radians(t-2))*8),(cx+math.cos(math.radians(t-2.6))*rr_,y+w*.42+math.sin(math.radians(t-2.6))*rr_),(cx+math.cos(math.radians(t+2.6))*rr_,y+w*.42+math.sin(math.radians(t+2.6))*rr_),(cx+math.cos(math.radians(t+2))*8,y+w*.42+math.sin(math.radians(t+2))*8)],0xf4ecdc)
        louvre(cx-rr_-4,y+w*.42,rr_*.62,h-w*.42-14,*cols);louvre(cx+rr_*.38+4,y+w*.42,rr_*.62,h-w*.42-14,*cols)
    X,Y=2.5*c,1.5*c;circ=lambda q:[(X+math.cos(t)*q,Y+math.sin(t)*q) for t in np.linspace(0,2*math.pi,48)]     # oculus
    poly(circ(c*.43),dark);poly(circ(c*.40),0xf4ecdc);poly(circ(c*.32),dark);poly(circ(c*.30),0x3466ae);poly([(X-c*.2,Y+c*.12),(X+c*.02,Y-c*.28),(X+c*.16,Y-c*.24),(X-c*.16,Y+c*.22)],0x9cc8f2,.8);R(X-7,Y-c*.31,14,c*.62,0xf4ecdc);R(X-c*.31,Y-7,c*.62,14,0xf4ecdc)
    x,y=3*c+14,c+20;w,h=c-28,c-40;R(x,y,w,h,0xffb63e);poly([(x,y+h),(x,y+h*.5),(x+w,y+h*.2),(x+w,y+h)],0xffd97a,.7);R(x,y,w,h*.1,0xc06a1c);[R(x+w*q-6,y,12,h,0x3a2a20) for q in(.33,.67)];R(x,y+h*.5-6,w,12,0x3a2a20);ink(x,y,w,h,16)    # lit window
    for X,(d,l,k) in enumerate(((0x8a3a26,0xb65a3a,0x5a2216),(0x256a6e,0x3f9a98,0x15464a))):   # doors, two cells high
        x,y=X*c+36,2*c+30;w,h=c-72,2*c-34;R(x-16,y-16,w+32,h+18,0xf4ecdc);ink(x-16,y-16,w+32,h+18);R(x,y,w,h,d)
        for i in(0,1):
            xx_=x+i*w/2;R(xx_+12,y+18,w/2-24,h*.40,k);[R(xx_+18,y+26+j*22,w/2-36,12,l) for j in range(int(h*.40/22)-1)];R(xx_+12,y+h*.49,w/2-24,h*.42,k);R(xx_+20,y+h*.51,w/2-40,h*.38,l);R(xx_+26,y+h*.525,w/2-52,h*.35,d);ink(xx_,y,w/2,h,7)
        poly([(x+w*.5+14+math.cos(t)*9,y+h*.5+math.sin(t)*9) for t in np.linspace(0,6.28,16)],0xffd04a);R(x-16,y+h-8,w+32,10,dark)
    x0,y0,w,h=2*c,2*c,2*c,c//2;R(x0,y0+4,w,20,0xfff8e8);R(x0,y0+h-26,w,20,0xe6dcc8);[R(x0,y0+q,w,5,dark) for q in(1,24,h-29,h-7)]        # rail of a balcony
    for i in range(12):
        X=x0+(i+.5)*w/12;Q=[(X+s*(5+9*abs(math.sin(t*math.pi*2))),y0+24+t*(h-50)) for s in(1,) for t in np.linspace(0,1,22)]+[(X-(5+9*abs(math.sin(t*math.pi*2))),y0+24+t*(h-50)) for t in np.linspace(1,0,22)];poly([(p[0]+(4 if p[0]>X else -4),p[1]) for p in Q],dark);poly(Q,0xfff8e8)
    y0=2*c+c//2;R(x0,y0,w,26,0xfff8e8);R(x0,y0+24,w,6,dark)                                                         # gingerbread lace
    for i in range(8):
        X=x0+(i+.5)*w/8;q=w/16;poly([(X-q,y0+26)]+[(X+math.cos(t)*q,y0+28+math.sin(t)*q*1.05) for t in np.linspace(math.pi,0,24)]+[(X+q,y0+26)],dark);poly([(X-q+6,y0+26)]+[(X+math.cos(t)*(q-7),y0+28+math.sin(t)*(q*1.05-7)) for t in np.linspace(math.pi,0,24)]+[(X+q-6,y0+26)],0xfff8e8);poly([(X+math.cos(t)*q*.34,y0+28+q*.42+math.sin(t)*q*.34) for t in np.linspace(0,6.28,22)],dark)
    x,y,w,h=2*c+16,3*c+16,2*c-32,c-20;R(x,y,w,h,0x2a1a1c);[R(x+16+j*(w-32)/9,y+h*.30,(w-32)/9-7,h*.62,[0x4a2c28,0x5a3630][j%2]) for j in range(9)];n=10            # shop front with its awning
    for j in range(n):X=x+j*w/n;poly([(X,y),(X+w/n,y),(X+w/n,y+h*.30)]+[(X+w/n/2+math.cos(t)*w/n/2,y+h*.30+math.sin(t)*w/n/2) for t in np.linspace(0,math.pi,14)]+[(X,y+h*.30)],[0xd8432f,0xfff0d0][j%2]);poly([(X+w/n-3,y),(X+w/n+3,y),(X+w/n+3,y+h*.31),(X+w/n-3,y+h*.31)],dark)
    ink(x,y,w,h,9);return rgba(img,a)
def net(S=512):
    """fishing net: knotted diamonds, a few torn"""
    r=rngs(3);a=np.zeros((S,S),np.uint8);n=9
    for i in range(-n,n*2):
        for s in(-1,1):
            P=[];
            for k in range(41):
                t=k/40;P.append((i*S/n+s*t*S+math.sin(t*n*math.pi)*0,t*S))
            cv2.polylines(a,[np.round(np.array(P)*16).astype(np.int32)],False,255,6,cv2.LINE_AA,4)
    for i in range(n*2+1):
        for j in range(n*2+1):
            if (i+j)%2==0:cv2.circle(a,(int(i*S/n/2),int(j*S/n/2)),5,255,-1,cv2.LINE_AA)
    al=a.astype(np.float32)/255;return rgba(np.zeros((S,S,3))+hexc(0x5a4a34),al)
def wall():
    """the round wall of the arena: 16 m by 13 m of old lime concrete, cast in panels. Rain streaks, pen cracks, tie holes, damp moss at the foot. Row 0 is the top."""
    r=rngs(301);b=np.zeros((N,N));X=xx/N;Y=yy/N;e=np.full((N,N),9.);val=np.zeros((N,N));rows=[0,.30,.64,1.]
    wx=X+(noise(70,90,seed=302)-.5)*.004;wy=Y+(noise(90,70,seed=303)-.5)*.004
    for k in range(3):
        n=4;c=np.linspace(0,1,n+1);o=(.125 if k%2 else 0.);m=(Y>=rows[k])&(Y<=rows[k+1]);u=(wx[m]+o)%1;i=np.minimum((u*n).astype(int),n-1);ex=np.minimum(u-c[i],c[i+1]-u);ey=np.minimum(np.abs(wy[m]-rows[k]),np.abs(rows[k+1]-wy[m]));ey=np.where((k==0)&(wy[m]<.12),9,ey) if k==0 else ey;e[m]=np.minimum(ex,ey);val[m]=r.random((3,n))[k][i]
    f=warp(noise(190,140,seed=304),90,160,305)*.55+noise(60,44,seed=306)*.28+noise(20,16,seed=307)*.17
    b=tones(np.clip(f*.72+val*.30,0,1),[0x877f78,0x989086,0xaaa194,0xbab09f,0xc9beaa],.07)
    rain=noise(16,330,seed=308)*.7+noise(46,260,seed=309)*.3;b=shade(b,1-.24*step(rain,.54,.64)*step(noise(150,120,seed=310),.38,.62)*(1-.35*Y));b=shade(b,1-.16*step(rain,.66,.69)*(1-Y))
    b=mix(b,0x9c6a4c,step(noise(20,360,seed=311),.66,.80)*step(noise(130,90,seed=312),.48,.72)*.26)
    lip=np.clip(1-(e/.012),0,1);b=shade(b,1+.12*step(e,.004,.006)*(1-step(e,.009,.014)));j=1-step(e,.0016+.0014*noise(30,seed=313),.0034+.0022*noise(30,seed=313));b=mix(b,0x241d20,j*.86)
    for y in(.10,.20,.40,.54,.74,.90):
        for q in range(8):
            cx=(q+.5)/8;d=np.hypot((np.abs(X-cx+.5)%1-.5),Y-y);b=mix(b,0x2c2426,(1-step(d,.0042,.0056))*.85);b=mix(b,0x5a4e4a,(1-step(np.abs(X-cx),.001,.004))*step(Y,y,y+.004)*(1-step(Y,y+.02,y+.07))*.5)
    b=mix(b,0x241c1e,pen(15,314,210,2.7,1.3,.75,.20,.20)*.86);b=mix(b,0x241c1e,pen(26,315,70,2.0,.4,1.3,.26,.14)*.70);b=mix(b,0x5e544e,pen(330,316,17,1.7,.75,.14,.04)*.40);b=mix(b,0xefe6d2,pen(90,317,36,2.2,.02,.05,.02)*.42)
    k=noise(26,20,seed=318)*.5+noise(110,80,seed=319)*.5;chip=step(k,.735,.745);b=mix(b,0x786a60,chip*.75);b=mix(b,0x241c1e,isoline(k,(.74,),.7)*.75)
    q=(Y-.86)*2.4+noise(60,34,seed=320)*.44+noise(12,10,seed=321)*.14-.40;m=step(q,.10,.112);b=mix(b,0x1e2416,step(q,.080,.095)*(1-m)*.75);g=tones(noise(24,18,seed=322),[0x3c5a2c,0x4a6d34,0x5f8640,0x7a9f4e],.14);return b*(1-m[...,None]*.92)+g*m[...,None]*.92
F=dict(facade=(facade,1024,86),net=(net,256,82),rock=(rock,1024,82),rock_grey=(rock_grey,1024,82),grass=(grass,1024,80),dirt=(dirt,1024,80),stone=(stone,1024,82),bark=(bark,1024,82),plaster=(plaster,768,80),tiles=(tiles,512,84),plates=(plates_,768,82),planks=(planks,768,82),wall=(wall,1024,82),
 leaf_green=(lambda:mass('g',[0x174a26,0x22682f,0x2f8238,0x46a042,0x6cc04c,0x9bdc58],0x0e2216,21),512,84),leaf_deep=(lambda:mass('d',[0x10372a,0x17513a,0x1f6a42,0x2f8550,0x4aa35c,0x74c46c],0x0a1c18,22),512,84),leaf_flame=(lambda:mass('f',[0x7a1a10,0xa52a14,0xcc3f1a,0xea5a22,0xff8232,0xffb14a],0x2a0a08,23,flower=0xffe07a),512,84),fern=(fern,512,84),blades=(blades,256,86))
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')];out=a[0];only=a[1:]
    for k,(f,size,q) in F.items():
        if only and k not in only:continue
        im=np.clip(f(),0,1);
        if im.shape[2]==4:
            p=im.copy();p[...,:3]*=p[...,3:];p=cv2.resize(p,(size,size),interpolation=cv2.INTER_AREA);p[...,:3]/=np.maximum(p[...,3:],.02);im=p
        elif size!=im.shape[0]:im=cv2.resize(im,(size,size),interpolation=cv2.INTER_AREA)
        c=(np.clip(im,0,1)*255).astype(np.uint8);c=c[...,[2,1,0,3]] if c.shape[2]==4 else c[...,::-1];cv2.imwrite(f'{out}/l_{k}.png',c);print(k,flush=True)
    if '--pack' in sys.argv:
        P=__file__.rsplit('/',3)[0]+'/dist/art/textures-lush.js';L=[]
        for k,(f,size,q) in F.items():
            b=cv2.imencode('.webp',cv2.imread(f'{out}/l_{k}.png',-1),[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes();L.append(f'"{k}":"data:image/webp;base64,{base64.b64encode(b).decode()}"')
        open(P,'w').write('/* Inked surfaces of KARUKERA, painted by tools/forge3d/lush.py (original procedural art). They take the place of the plainer set. */\nwindow.KarukeraTextures=Object.assign(window.KarukeraTextures||{},{\n'+',\n'.join(L)+'\n});\n');print('packed',sum(map(len,L)))
