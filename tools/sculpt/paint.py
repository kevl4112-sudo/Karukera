import numpy as np,cv2,sys,math
from scipy import ndimage as ni
OUT='tx/';import os;os.makedirs(OUT,exist_ok=True)
N=1024;rng=np.random.RandomState(7)
def noise(scale,oct=4,seed=0,ax=1.,ay=1.,n=N):
    """periodic fractal noise in 0..1"""
    r=np.random.RandomState(seed);fy=np.fft.fftfreq(n)[:,None]*n/max(ay,.05);fx=np.fft.fftfreq(n)[None]*n/max(ax,.05);f=np.hypot(fx,fy);o=np.zeros((n,n))
    for k in range(oct):
        c=scale*2**k;w=np.exp(-((f-c)/(c*.45+1e-6))**2);t=np.fft.ifft2(np.fft.fft2(r.randn(n,n))*w).real;o+=t/t.std()*.55**k
    o-=o.min();return o/o.max()
def eq(a):r=a.ravel().argsort().argsort().reshape(a.shape);return r/r.max()
def ramp(v,cols,soft=.012):
    """posterised colour ramp with slightly soft, painterly borders"""
    v=np.clip(v,0,1);cols=[np.array([int(c[i:i+2],16) for i in(5,3,1)],float) for c in cols];n=len(cols);o=np.ones(v.shape+(3,))*cols[0]
    for i in range(1,n):
        t=np.clip((v-(i/n))/soft+.5,0,1)[...,None];o=o*(1-t)+cols[i]*t
    return o
def over(img,mask,col,a=1.):
    c=np.array([int(col[i:i+2],16) for i in(5,3,1)],float);m=(np.clip(mask,0,1)*a)[...,None];return img*(1-m)+c*m
def wrapdraw(fn,n=N,ch=1):
    c=np.zeros((n*3,n*3),np.uint8);fn(c);o=np.zeros((n,n),np.uint8)
    for i in range(3):
        for j in range(3):o=np.maximum(o,c[i*n:(i+1)*n,j*n:(j+1)*n])
    return o/255.
def ink_walk(c,x,y,a,l,w,r,wob=.5,branch=.05,step=9):
    pts=[]
    for k in range(int(l/step)):
        t=k/(l/step);ww=max(1,w*(math.sin(math.pi*min(1,t*1.05+.03))**.7));nx,ny=x+math.cos(a)*step,y+math.sin(a)*step
        cv2.line(c,(int(x*4),int(y*4)),(int(nx*4),int(ny*4)),255,max(1,int(ww)),cv2.LINE_AA,2);x,y=nx,ny;a+=r.randn()*wob
        if r.rand()<branch and l>60:ink_walk(c,x,y,a+r.choice([-1,1])*r.uniform(.5,1.2),l*(1-t)*.5,w*.7,r,wob,branch*.5,step)
def cracks(num,length,width,seed,ang=None,wob=.5,branch=.05,n=N):
    r=np.random.RandomState(seed)
    def f(c):
        for _ in range(num):ink_walk(c,n+r.rand()*n,n+r.rand()*n,(r.rand()*6.28 if ang is None else ang+r.randn()*.15),length*r.uniform(.4,1.4),width*r.uniform(.6,1.3),r,wob,branch)
    return wrapdraw(f,n)
def strokes(num,lmin,lmax,w,ang,spread,seed,n=N):
    r=np.random.RandomState(seed)
    def f(c):
        for _ in range(num):
            x,y=n+r.rand()*n,n+r.rand()*n;a=ang+r.randn()*spread;l=r.uniform(lmin,lmax);cv2.line(c,(int(x),int(y)),(int(x+math.cos(a)*l),int(y+math.sin(a)*l)),255,int(r.choice(w)),cv2.LINE_AA)
    return wrapdraw(f,n)
def save(n,img,alpha=None,q=88,size=None):
    img=np.clip(img,0,255).astype(np.uint8)
    if alpha is not None:img=np.dstack([img,np.clip(alpha*255,0,255).astype(np.uint8)])
    if size:img=cv2.resize(img,size,interpolation=cv2.INTER_AREA)
    cv2.imwrite(OUT+n+'.webp',img,[cv2.IMWRITE_WEBP_QUALITY,q]);cv2.imwrite(OUT+n+'.png',img)
def grass():
    v=eq(noise(3,5,1))*.55+eq(noise(22,3,2))*.45
    im=ramp(eq(v),['#3f6b2e','#4b7c35','#588c3c','#659a43','#75a94c'],.05)
    im=over(im,strokes(5200,7,20,[1,2],-1.57,.45,3),'#8fbd5c',.55);im=over(im,strokes(4200,7,18,[1,2],-1.57,.5,4),'#2f5626',.5)
    im=over(im,strokes(420,12,26,[2,3],-1.57,.6,5),'#a9cf6d',.5);save('grass',im)
def dirt():
    v=eq(noise(2.5,6,11))*.6+eq(noise(9,4,12,1,2.2))*.4
    im=ramp(eq(v),['#8d6c47','#9c7a52','#ab885d','#b99669','#c7a677'],.06)
    im=over(im,strokes(700,20,90,[1,1,2],.1,.18,13),'#7a5b3b',.35);im=over(im,strokes(600,14,60,[1,2],.1,.2,14),'#dcc193',.4)
    im=over(im,cracks(9,150,5,15,None,.45,.08),'#5b4129',.55)
    r=np.random.RandomState(16);peb=wrapdraw(lambda c:[cv2.ellipse(c,(int(N+r.rand()*N),int(N+r.rand()*N)),(int(r.uniform(3,9)),int(r.uniform(2,6))),r.rand()*180,0,360,255,-1,cv2.LINE_AA) for _ in range(130)])
    im=over(im,np.roll(peb,(3,3),(0,1)),'#5b4129',.8);im=over(im,peb,'#cdb189');im=over(im,peb*np.roll(peb,(-3,-2),(0,1)),'#e4cfa8',.6);save('dirt',im)
def voronoi(k,seed,ax=1.,jit=1.,grid=None):
    r=np.random.RandomState(seed);p=r.rand(k,2) if grid is None else grid(r);P=np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)]);from scipy.spatial import cKDTree
    yy,xx=np.mgrid[0:N,0:N]/N;wx=(noise(6,3,seed+1)-.5)*.03;wy=(noise(6,3,seed+2)-.5)*.03
    q=np.stack([(yy+wy).ravel(),((xx+wx)*ax).ravel()],1);P[:,1]*=ax;d,i=cKDTree(P).query(q,k=2);return (d[:,1]-d[:,0]).reshape(N,N),(i[:,0]%k).reshape(N,N)
def stone():
    e,i=voronoi(46,21);r=np.random.RandomState(22);tone=r.rand(46)[i]
    v=tone*.45+eq(noise(5,5,23))*.55;im=ramp(v,['#6f7568','#7f8576','#8e9484','#9ea392','#adb1a0'],.05)
    hl=np.clip((np.roll(e,(-5,-4),(0,1))-e)*60,0,1)*(e>.012)*(e<.05);im=over(im,hl,'#c6c8b4',.6);sh=np.clip((np.roll(e,(6,5),(0,1))-e)*50,0,1)*(e<.05);im=over(im,sh,'#5c6258',.6)
    im=over(im,np.clip((.012-e)/.004,0,1),'#30352f',.9);im=over(im,cracks(22,110,5,24,None,.5,.1),'#3a3f38',.7)
    moss=np.clip((eq(noise(4,5,25))-.80)/.02,0,1);im=over(im,moss,'#67803f',.75);im=over(im,moss*(eq(noise(30,2,26))>.6),'#86a04f',.6);save('stone',im)
def plaster():
    v=eq(noise(2,6,31))*.7+eq(noise(3,4,32,3,.6))*.3
    im=ramp(eq(v),['#c9c4b6','#d8d3c5','#e3dfd2','#ebe8dc','#f2efe5'],.10)
    r=np.random.RandomState(33)
    drip=wrapdraw(lambda c:[cv2.line(c,(int(N+x),int(N+y)),(int(N+x+r.randn()*4),int(N+y+r.uniform(60,260))),int(r.uniform(90,255)),int(r.choice([2,4,8,14])),cv2.LINE_AA) for x,y in r.rand(46,2)*N]);im=over(im,cv2.GaussianBlur(drip,(0,0),2),'#a59f8e',.38)
    # flaked patches reveal brick
    m=eq(noise(3,5,34));hole=np.clip((m-.945)/.006,0,1);yy,xx=np.mgrid[0:N,0:N];row=(yy//32);bx=(xx+(row%2)*32)%64;br=((yy%32)<4)|(bx<4);brick=ramp(eq(noise(20,3,35)),['#9c6a4c','#ad785a','#bb876a'],.1);brick=over(brick,br*1.,'#6a4a38')
    im=im*(1-hole[...,None])+brick*hole[...,None];edge=np.clip((m-.938)/.004,0,1)*(1-hole);im=over(im,edge,'#4a4238',.8)
    im=over(im,cracks(8,240,6,36,1.4,.42,.10),'#57503f',.8);im=over(im,strokes(500,6,30,[1,1,2],.05,.2,37),'#b3ad9c',.5);save('plaster',im)
def concrete():
    v=eq(noise(2,6,41));im=ramp(eq(v*.8+eq(noise(2,4,42,4,.4))*.2),['#8b8f86','#989c92','#a5a99e','#b1b5a9','#bdc0b4'],.10)
    r=np.random.RandomState(43);d=wrapdraw(lambda c:[cv2.line(c,(int(N+x),int(N+y)),(int(N+x+r.randn()*3),int(N+y+r.uniform(120,420))),int(r.uniform(90,255)),int(r.choice([3,6,12,24])),cv2.LINE_AA) for x,y in r.rand(60,2)*N]);im=over(im,cv2.GaussianBlur(d,(0,0),3),'#6d7168',.40)
    yy,xx=np.mgrid[0:N,0:N];j=((xx%512)<5)|((yy%512)<5);im=over(im,j*1.,'#4d5149',.85);im=over(im,(((xx%512)>5)&((xx%512)<9)|((yy%512)>5)&((yy%512)<9))*1.,'#cfd2c5',.6)
    holes=wrapdraw(lambda c:[cv2.circle(c,(N+x,N+y),7,255,-1,cv2.LINE_AA) for x in range(64,N,128*2-0) for y in range(64,N,192)]);im=over(im,holes,'#565a52',.8)
    im=over(im,cracks(11,260,7,44,None,.5,.12),'#3c4039',.85);m=np.clip((eq(noise(3,5,45))-.90)/.015,0,1);im=over(im,m,'#7d8a5c',.55);save('concrete',im)
def rock():
    # tall fluted cliff: vertical slabs, ink clefts and lit ledges
    warp=noise(3,4,51)*90;yy,xx=np.mgrid[0:N,0:N];w=eq(noise(6,4,52,1,.16));lv=w
    im=ramp(lv*.75+eq(noise(4,5,53,1,.4))*.25,['#5f4632','#7b5b40','#94704f','#ab8560','#c29b73','#d2ae84'],.05)
    g=cv2.Sobel(cv2.GaussianBlur(w,(0,0),2),cv2.CV_64F,1,0);im=over(im,np.clip(-g*7-.4,0,1),'#3b2a1f',.85);im=over(im,np.clip(g*7-.5,0,1),'#e3c39a',.55)
    im=over(im,cracks(34,260,9,54,1.55,.22,.10),'#2f2119',.9);im=over(im,cracks(26,90,6,55,.1,.3,.05),'#3b2a1f',.8);im=over(im,strokes(900,14,60,[1,2],1.57,.12,56),'#5b4330',.4);save('rock',im)
def planks():
    yy,xx=np.mgrid[0:N,0:N];r=np.random.RandomState(61);b=xx//128;t=r.rand(8)[b];im=ramp(t*.4+eq(noise(9,5,62,2,.10))*.6,['#5e4028','#6e4c31','#7f5a3b','#906946','#a07852'],.08)
    im=over(im,strokes(900,40,220,[1,1,2],1.57,.02,63),'#3f2a1a',.5);im=over(im,strokes(500,30,160,[1,2],1.57,.02,64),'#b98f64',.4);x=xx%128;im=over(im,(x<5)*1.,'#24160e',.95);im=over(im,((x>=5)&(x<9))*1.,'#c39a6c',.5)
    off=(r.rand(8)*N).astype(int)[b];j=((yy+off)%512)<4;im=over(im,j*1.,'#24160e',.9);n=wrapdraw(lambda c:[cv2.circle(c,(N+k*128+dx,N+(512*q-int((r.rand()*0)+0))%N+18),5,255,-1) for k in range(8) for dx in(28,100) for q in(0,1)]);im=over(im,n,'#2a1c14',.7);save('planks',im)
def tin():
    yy,xx=np.mgrid[0:N,0:N];x=(xx%64)/64.;w=np.sin(x*6.283)*.5+.5;im=ramp(w*.75+eq(noise(3,5,71,1,.3))*.25,['#8d8d8d','#a9a9a9','#c4c4c4','#dcdcdc','#f0f0f0'],.10);im=over(im,(abs(x-.75)<.045)*1.,'#4a4a4a',.85)
    im=over(im,((yy%512)<7)*1.,'#4a4a4a',.8);im=over(im,(((yy%512)>7)&((yy%512)<13))*1.,'#ffffff',.5);m=eq(noise(3,6,72,1,.45));ru=np.clip((m-.80)/.03,0,1);im=over(im,ru,'#a8693f',.6);im=over(im,np.clip((m-.9)/.02,0,1),'#7c4526',.6);im=over(im,strokes(500,20,90,[1,2],1.57,.03,73),'#7b7b7b',.4);save('tin',im)
def bark():
    im=ramp(eq(noise(11,5,81,1,.16)),['#4a3524','#5d4530','#70553c','#84684b','#967a5a'],.05);im=over(im,cracks(46,190,8,82,1.57,.16,.08),'#2a1c12',.85);m=np.clip((eq(noise(3,5,83))-.74)/.02,0,1);im=over(im,m,'#5f7d38',.85);im=over(im,m*(eq(noise(26,2,84))>.6),'#7f9e49',.7);save('bark',im,size=(512,512))
def clump(name,cols,ink,seed,flowers=None):
    """a painted cluster of leaves, lit from the upper left"""
    n=768;r=np.random.RandomState(seed);im=np.zeros((n,n,3));al=np.zeros((n,n));C=[np.array([int(c[i:i+2],16) for i in(5,3,1)],float) for c in cols]
    L=[]
    for _ in range(430):
        a=r.rand()*6.283;d=(r.rand()**.62)*285;L.append((n/2+math.cos(a)*d,n/2+math.sin(a)*d*.92,a,d))
    L.sort(key=lambda q:-q[3]+r.randn()*45)
    for x,y,a,d in L:
        ang=a+r.randn()*.6;l=r.uniform(26,46)*(1.1 if d>200 else 1);w=l*r.uniform(.30,.40);lit=(-(x-n/2)*.5-(y-n/2))/330*.5+.5+r.randn()*.13;c=C[int(np.clip(lit*len(C),0,len(C)-1))]
        t=np.linspace(0,1,12);sx=t*l*2-l;sy=np.sin(np.pi*t**.85)*w;px=np.r_[sx,sx[::-1]];py=np.r_[sy,-sy[::-1]];P=np.stack([x+px*math.cos(ang)-py*math.sin(ang),y+px*math.sin(ang)+py*math.cos(ang)],1);Q=(P*8).astype(np.int32)
        ii=np.zeros((n,n),np.uint8);x0,y0=max(0,int(P[:,0].min())-6),max(0,int(P[:,1].min())-6);x1,y1=min(n,int(P[:,0].max())+6),min(n,int(P[:,1].max())+6);s=ii[y0:y1,x0:x1]
        QQ=((P-[x0,y0])*8).astype(np.int32);s=np.zeros((y1-y0,x1-x0),np.uint8);e=s.copy();cv2.fillPoly(s,[QQ],255,cv2.LINE_AA,3);cv2.polylines(e,[QQ],True,255,3,cv2.LINE_AA,3);mid=np.zeros_like(s);cv2.line(mid,tuple(QQ[0]),tuple(QQ[11]),255,1,cv2.LINE_AA,3)
        R=im[y0:y1,x0:x1];A=al[y0:y1,x0:x1];k=(s/255.)[...,None];R[:]=R*(1-k)+c*k;k=(e/255.)[...,None]*.85;R[:]=R*(1-k)+np.array([int(ink[i:i+2],16) for i in(5,3,1)])*k;k=(mid/255.*(s>0))[...,None]*.35;R[:]=R*(1-k)+C[-1]*k;A[:]=np.maximum(A,np.maximum(s,e)/255.)
    idx=ni.distance_transform_edt(al<.5,return_distances=False,return_indices=True);im=im[idx[0],idx[1]];save(name,im,al,86,(512,512))
def blade():
    n=512;r=np.random.RandomState(91);im=np.zeros((n,n,3));al=np.zeros((n,n))
    for k in range(26):
        x=70+k*14.5+r.randn()*8;h=r.uniform(170,430);ln=r.randn()*90;t=np.linspace(0,1,14);cxs=x+ln*t**1.8;cy=n-h*t;w=11*(1-t)**.8+.6;P=np.r_[np.stack([cxs-w,cy],1),np.stack([cxs+w,cy],1)[::-1]];Q=(P*8).astype(np.int32);s=np.zeros((n,n),np.uint8);e=s.copy();cv2.fillPoly(s,[Q],255,cv2.LINE_AA,3);cv2.polylines(e,[Q],True,255,3,cv2.LINE_AA,3)
        g=np.clip((n-np.mgrid[0:n,0:n][0])/h,0,1);c=ramp(g*.75+r.rand()*.25,['#33591f','#477430','#5f913b','#7fae4c','#a2cb66'],.05);k_=(s/255.)[...,None];im=im*(1-k_)+c*k_;im=over(im,e/255.,'#1f3a19',.8);al=np.maximum(al,np.maximum(s,e)/255.)
    idx=ni.distance_transform_edt(al<.5,return_distances=False,return_indices=True);save('blades',im[idx[0],idx[1]],al,86,(256,256))
def puffs():
    """2x2 sheet of cel-shaded smoke balls: R=tone, alpha=shape"""
    n=512;S=np.zeros((n*2,n*2));A=S.copy();r=np.random.RandomState(95);yy,xx=np.mgrid[0:n,0:n]
    for q in range(4):
        d=np.full((n,n),-1e9);lit=np.zeros((n,n));L=[(256,256,130)]+[(256+math.cos(a)*r.uniform(70,125),256+math.sin(a)*r.uniform(70,125),r.uniform(45,88)) for a in np.linspace(0,6.28,11)]
        for x,y,R in L:
            h=R*R-(xx-x)**2-(yy-y)**2;z=np.sqrt(np.maximum(h,0))+R*.2;m=(h>0)&(z>d);nl=(-(xx-x)*.45-(yy-y)*.75+np.sqrt(np.maximum(h,0))*.45)/R;d=np.where(m,z,d);lit=np.where(m,nl,lit)
        a=ni.gaussian_filter((d>-1e8)*1.,1);lit=lit+(eq(noise(8,3,96+q,n=n))-.5)*.35;t=np.where(lit>.42,1.,np.where(lit>-.02,.80,.55));t=ni.gaussian_filter(t,1.2);ed=np.clip((ni.binary_erosion(d>-1e8,iterations=6)^(d>-1e8))*1.,0,1);t=t*(1-ed*.45);oy,ox=(q//2)*n,(q%2)*n;S[oy:oy+n,ox:ox+n]=t*255;A[oy:oy+n,ox:ox+n]=a
    save('puffs',np.dstack([S]*3),A,85,(512,512))
def flames():
    n=512;S=np.zeros((n*2,n*2,3));A=np.zeros((n*2,n*2));yy,xx=np.mgrid[0:n,0:n]/n
    for q in range(4):
        w=(noise(4,4,101+q,n=n)-.5)*.42;w2=(noise(9,3,111+q,n=n)-.5)*.22;x=(xx-.5+w*(1-yy)*1.3);y=yy;body=.36*np.sin(np.pi*np.clip((y-.05)/.92,0,1)**1.7)**.8;v=1-np.abs(x)/(body+1e-4)+w2*1.6;v=np.where((y>.04)&(y<.98),v,-1)
        im=ramp(np.clip(v*.9+.12,0,1),['#d8300f','#f2561a','#ff8a22','#ffc23c','#fff0a6'],.02);a=np.clip(v/.03,0,1);oy,ox=(q//2)*n,(q%2)*n;S[oy:oy+n,ox:ox+n]=im;A[oy:oy+n,ox:ox+n]=ni.gaussian_filter(a,1)
    save('flames',S,A,85,(512,512))
def clouds():
    n=1024;h=512;yy,xx=np.mgrid[0:h,0:n];r=np.random.RandomState(120);d=np.full((h,n),-1e9);lit=np.zeros((h,n))
    L=[]
    for k in range(70):
        u=r.beta(2.2,2.2);x=90+u*844;top=(math.sin(math.pi*u)**1.3)*250+30;y=430-r.rand()*top;L.append((x,y,r.uniform(34,86)*(.55+.6*math.sin(math.pi*u))))
    for x,y,R in sorted(L,key=lambda q:q[1]):
        hh=R*R-(xx-x)**2-(yy-y)**2;m=hh>0;nl=(-(xx-x)*.5-(yy-y)*.8+np.sqrt(np.maximum(hh,0))*.3)/R;lit=np.where(m,nl+(300-y)/900,lit);d=np.where(m,1,d)
    a=(d>0)&(yy<436+8*np.sin(xx/37.)+5*np.sin(xx/13.));lit+=(noise(9,3,121)[:h]-.5)*.5;im=ramp(np.clip(lit*.55+.42,0,1),['#a9c3de','#c3d7ea','#deeaf5','#f4f9fd','#ffffff'],.05);al=ni.gaussian_filter(a*1.,1.6);save('cloud',im,al,86)
def frond():
    n=1024;h=384;im=np.zeros((h,n,3));al=np.zeros((h,n));r=np.random.RandomState(140);C=['#1f5128','#2f6d31','#46893b','#66a848','#8fc75c']
    for side in(-1,1):
        for k in range(46):
            t=k/45;x=60+t*900;l=(1-abs(t-.42)**1.6*2.0)*175*r.uniform(.86,1.08);l=max(l,36);a=side*(1.15-t*.72)+r.randn()*.06;w=11*r.uniform(.8,1.15);u=np.linspace(0,1,12);bx=x+np.cos(a)*l*u+18*u*u;by=h/2+np.sin(a)*l*u+side*-6*u*u;ww=w*np.sin(np.pi*np.clip(u*.92+.08,0,1))**.7;nx,ny=-np.sin(a),np.cos(a);P=np.r_[np.stack([bx+nx*ww,by+ny*ww],1),np.stack([bx-nx*ww,by-ny*ww],1)[::-1]];Q=(P*8).astype(np.int32)
            s=np.zeros((h,n),np.uint8);e=s.copy();m=s.copy();cv2.fillPoly(s,[Q],255,cv2.LINE_AA,3);cv2.polylines(e,[Q],True,255,3,cv2.LINE_AA,3);cv2.line(m,(int(bx[0]*8),int(by[0]*8)),(int(bx[-1]*8),int(by[-1]*8)),255,2,cv2.LINE_AA,3);c=C[int(np.clip((.55-side*.28+r.randn()*.16)*5,0,4))]
            im=over(im,s/255.,c);im=over(im,m/255.*(s>0),C[4],.5);im=over(im,e/255.,'#12301a',.9);al=np.maximum(al,np.maximum(s,e)/255.)
    s=np.zeros((h,n),np.uint8);cv2.line(s,(0,h//2),(980,h//2),255,9,cv2.LINE_AA);im=over(im,s/255.,'#a9b86a');al=np.maximum(al,s/255.);idx=ni.distance_transform_edt(al<.5,return_distances=False,return_indices=True);save('frond',im[idx[0],idx[1]],al,86,(768,288))
J=dict(frond=frond,grass=grass,dirt=dirt,stone=stone,plaster=plaster,concrete=concrete,rock=rock,planks=planks,tin=tin,bark=bark,blades=blade,puffs=puffs,flames=flames,clouds=clouds,
 leafG=lambda:clump('leaf_green',['#1f4a26','#2c6430','#3d7d38','#559742','#79b552'],'#132c18',131),leafF=lambda:clump('leaf_flame',['#7d1d17','#a92c1b','#cf4420','#ea6a2b','#ffa04a'],'#4a1210',132),leafD=lambda:clump('leaf_deep',['#17382c','#1f4c38','#2b6445','#3e7f50','#5c9a5c'],'#0e211b',133))
if __name__=='__main__':
    for k in sys.argv[1:]:J[k]()
