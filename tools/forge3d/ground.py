"""Calm painted surfaces for the arenas: broad brush planes, close values, no black cracks. The fighters carry the contrast.
   python3 ground.py [out_dir]   writes <name>.png (tileable) and, with --pack, rewrites them inside dist/art/textures.js"""
import sys,re,base64,cv2,numpy as np
N=1024;R=np.random.default_rng(5)
def noise(sx,sy=None,seed=0,p=1.0,n=N):
    # periodic noise with features of about sx by sy pixels
    sy=sy or sx;r=np.random.default_rng(seed);f=np.fft.fft2(r.standard_normal((n,n)));fx=np.fft.fftfreq(n)*sx;fy=np.fft.fftfreq(n)[:,None]*sy;d=np.hypot(fx,fy)
    a=np.real(np.fft.ifft2(f*np.exp(-(d*1.9)**2*p)));a=a.ravel().argsort().argsort().reshape(n,n)/(n*n-1);return a
def warp(a,k,s,seed):
    dx=(noise(s,seed=seed)-.5)*k;dy=(noise(s,seed=seed+1)-.5)*k;y,x=np.mgrid[0:N,0:N].astype(np.float32);m=np.pad(a,64,mode='wrap').astype(np.float32);return cv2.remap(m,(x+dx).astype(np.float32)+64,(y+dy).astype(np.float32)+64,cv2.INTER_LINEAR)
hexc=lambda h:np.array([(h>>16)&255,(h>>8)&255,h&255],float)/255
def tones(v,cols,soft=.03):
    n=len(cols);out=np.zeros(v.shape+(3,))+hexc(cols[0])
    for i in range(1,n):
        t=np.clip((v-i/n)/soft+.5,0,1);t=t*t*(3-2*t);out=out*(1-t[...,None])+hexc(cols[i])*t[...,None]
    return out
def mix(a,c,m):return a*(1-m[...,None])+(hexc(c) if isinstance(c,int) else c)*m[...,None]
step=lambda v,a,b:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def cells(k,seed,ax=1.,ay=1.,jit=.85,w=0,ws=90):
    # nearest and second nearest of a jittered periodic grid: k cells across, stretched by ax, ay
    r=np.random.default_rng(seed);gx,gy=int(k/ax),int(k/ay);px=(np.arange(gx)[None]+.5+(r.random((gy,gx))-.5)*jit)/gx;py=(np.arange(gy)[:,None]+.5+(r.random((gy,gx))-.5)*jit)/gy
    y,x=np.mgrid[0:N,0:N]/N
    if w:x=x+(noise(ws,seed=seed+7)-.5)*w;y=y+(noise(ws,seed=seed+8)-.5)*w
    d1=np.full((N,N),9.);d2=d1.copy();d1id=np.zeros((N,N),int);P=[(px.ravel()[i]+a,py.ravel()[i]+b,i) for i in range(gx*gy) for a in(-1,0,1) for b in(-1,0,1)]
    for X,Y,i in P:
        if X<-.3 or X>1.3 or Y<-.3 or Y>1.3:continue
        d=np.hypot((x-X)*gx,(y-Y)*gy);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));d1id=np.where(m,i,d1id);d1=np.where(m,d,d1)
    val=r.random(gx*gy);tx=(r.random(gx*gy)-.5);return d1,d2-d1,val[d1id],tx[d1id],d1id
def bevel(edge,lo=.0,hi=.14):
    g=np.clip((edge-lo)/(hi-lo),0,1);b=np.pad(g,8,mode='wrap');gx=cv2.Sobel(b,cv2.CV_64F,1,0,ksize=5)[8:-8,8:-8];gy=cv2.Sobel(b,cv2.CV_64F,0,1,ksize=5)[8:-8,8:-8];return np.clip((gy*.9+gx*.5)*.9,-1,1)  # light from the top left
T={}
def grass():
    a=noise(150,seed=1)*.62+noise(46,30,seed=2)*.38;b=tones(a,[0x5f9a3e,0x6ba846,0x78b44e,0x86bf58],.10);d=warp(noise(9,20,seed=3),40,60,4);b*=(.955+.09*step(d,.35,.75))[...,None];return mix(b,0xa6cf6a,step(noise(6,17,seed=9),.90,.97)*.35)
def dirt():
    a=noise(190,120,seed=11)*.7+noise(40,26,seed=12)*.3;b=tones(a,[0xc09a68,0xcba574,0xd5b180,0xdebd8e],.12);b*=(.97+.06*noise(22,8,seed=13))[...,None];return mix(b,0xeed4a8,step(noise(8,7,seed=14),.955,.985)*.5)
def stone():
    d,e,v,t,_=cells(7,21,1.15,.9,.8,.03);b=tones(np.clip(v*.75+.25*noise(60,seed=22),0,1),[0xb0a898,0xbab2a0,0xc4bcaa,0xcec6b4],.2);b*=(1+.10*bevel(e,.02,.20))[...,None];b*=(.97+.06*noise(26,14,seed=23))[...,None]
    j=1-step(e,.015,.085);b=mix(b,0x8f8a78,j*.85);return mix(b,0x8aa45e,step(j*.55+noise(70,seed=24)*.6,.86,.98)*.75)
def plaster():
    a=noise(210,150,seed=31)*.6+noise(34,70,seed=32)*.4;b=tones(a,[0xe6dfd0,0xeee8da,0xf4efe4,0xf9f5ec],.14);b*=(.98+.04*noise(5,46,seed=33))[...,None];m=step(noise(90,60,seed=34)*.8+noise(16,seed=35)*.2,.86,.90);b=mix(b,0xdcc4a8,m*.55);y=np.arange(N)[:,None]/N;return b
def concrete():
    y,x=np.mgrid[0:N,0:N]/N;row=np.floor(y*4);u=(x*2+.5*(row%2))%1;v=(y*4)%1;e=np.minimum(np.minimum(u,1-u)*2,np.minimum(v,1-v));r=np.random.default_rng(41).random((4,3));c=np.floor((x*2+.5*(row%2))%2).astype(int);k=r[row.astype(int),c]
    b=tones(np.clip(k*.55+noise(120,80,seed=42)*.45,0,1),[0xdccfb8,0xe4d8c2,0xebe0cc,0xf1e8d6],.2);b*=(1+.08*bevel(e,.01,.06))[...,None];b=mix(b,0xb8aa92,(1-step(e,.008,.026))*.8);return b*(.98+.04*noise(24,18,seed=43))[...,None]
def rock():
    # big leaning planes, each one tone; a lit upper lip, a cool foot
    d,e,v,t,_=cells(6,51,.8,1.6,.9,.045,240);y,x=np.mgrid[0:N,0:N]/N;g=warp(noise(70,260,seed=52),70,90,53);b=tones(np.clip(v*.62+g*.38,0,1),[0xb2a194,0xbfae9f,0xccbba9,0xd8c8b5],.13);b*=(1+.15*bevel(e,.0,.22))[...,None]
    d2,e2,v2,_,_=cells(13,55,.7,1.7,.95,.02,200);b*=(.965+.07*v2)[...,None];b*=(1+.05*bevel(e2,0,.2))[...,None];return mix(b,0x8d7f7c,(1-step(e,.0,.055))*.62)
def planks():
    y,x=np.mgrid[0:N,0:N]/N;n=8;c=np.floor(x*n).astype(int);r=np.random.default_rng(61);off=r.random(n)[c];s=np.floor((y*2+off)%2).astype(int);k=r.random((n,2))[c,s];u=(x*n)%1;v=(y*2+off)%1
    g=warp(noise(7,240,seed=62),16,90,63);b=tones(np.clip(k*.55+g*.45,0,1),[0xb98a5c,0xc39466,0xcd9f70,0xd7ab7c],.22);e=np.minimum(np.minimum(u,1-u)*1.0,np.minimum(v,1-v)*4);b*=(1+.07*np.where(u<.12,1,np.where(u>.88,-1,0)))[...,None];return mix(b,0x8a6342,(1-step(e,.015,.05))*.8)
def tin():
    y,x=np.mgrid[0:N,0:N]/N;w=.5+.5*np.cos(x*16*2*np.pi);b=tones(w,[0xc8ccd2,0xd8dce0,0xe8eaec,0xf6f6f4],.3);b*=(.97+.06*noise(12,120,seed=71))[...,None];b=mix(b,0xb8a89c,step(noise(120,190,seed=72)*.8+noise(20,60,seed=73)*.2,.80,.92)*.42);v=(y*2)%1;return mix(b,0xa2a6ae,(1-step(np.minimum(v,1-v),.004,.012))*.7)
def bark():
    g=warp(noise(16,220,seed=81),60,110,82);b=tones(g,[0x8a6a50,0x9c7a5c,0xac8a68,0xbc9a76],.12);b*=(1+.12*bevel(g,.2,.8))[...,None];return mix(b,0x8fae5c,step(noise(110,140,seed=83)*.8+noise(16,seed=84)*.2,.84,.90)*.62)
F=dict(grass=grass,dirt=dirt,stone=stone,plaster=plaster,concrete=concrete,rock=rock,planks=planks,tin=tin,bark=bark)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')];out=a[0] if a else '.';S=None
    for k,f in F.items():
        im=(np.clip(f(),0,1)[...,::-1]*255).astype(np.uint8);im=cv2.GaussianBlur(im,(0,0),.7);T[k]=im;cv2.imwrite(f'{out}/n_{k}.png',im)
    if '--pack' in sys.argv:
        P=__file__.rsplit('/',3)[0]+'/dist/art/textures.js' if __file__.count('/')>2 else '../../dist/art/textures.js';S=open(P).read()
        for k,im in T.items():
            q=im if k in('stone','rock','grass','dirt') else cv2.resize(im,(768,768),interpolation=cv2.INTER_AREA);b=base64.b64encode(cv2.imencode('.webp',q,[cv2.IMWRITE_WEBP_QUALITY,84])[1].tobytes()).decode();S,n=re.subn(r'("%s":"data:image/webp;base64,)[^"]+"'%k,lambda m:m[1]+b+'"',S);assert n==1,k
        open(P,'w').write(S);print('packed',len(S))
