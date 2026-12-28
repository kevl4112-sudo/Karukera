"""Paints the skies: half a turn of horizon each (clouds, far ranges, towers in the haze), wrapped left to right.
   python3 sky.py <name|all> [preview_dir]   -> dist/art/maps/sky_<name>.webp   (3072 x 768: 180 degrees by 45, horizon at 88 %)"""
import sys,os,math,cv2,numpy as np
W,H=3072,768;HZ=int(H*.88);OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/maps/');os.makedirs(OUT,exist_ok=True)
hx=lambda h:np.array([(h>>16)&255,(h>>8)&255,h&255],np.float32)/255
def grad(stops):
    y=np.linspace(0,1,H);o=np.zeros((H,W,3),np.float32);ys=[s[0] for s in stops];cs=np.array([hx(s[1]) for s in stops])
    for c in range(3):o[...,c]=np.interp(y,ys,cs[:,c])[:,None]
    return o
def noise1(n,seed,p=1.):
    r=np.random.default_rng(seed);f=np.fft.rfft(r.standard_normal(W));k=np.arange(len(f));f*=np.exp(-(k/n)**2)*(k>0);a=np.fft.irfft(f,W);return a/np.abs(a).max()
def noise2(sx,sy,seed):
    r=np.random.default_rng(seed);f=np.fft.fft2(r.standard_normal((H,W)));fx=np.fft.fftfreq(W)*sx;fy=np.fft.fftfreq(H)[:,None]*sy;a=np.real(np.fft.ifft2(f*np.exp(-(np.hypot(fx,fy)*1.9)**2)));a=(a-a.min())/(a.max()-a.min());return a.astype(np.float32)
def fill(img,poly,col,a=1.,soft=False):
    """polygon with wrap; col is a colour or an image"""
    P=np.array(poly,np.float32);x0,x1=P[:,0].min(),P[:,0].max()
    for o in(-W,0,W):
        if x1+o<0 or x0+o>W:continue
        q=P+np.array([o,0],np.float32);a0,b0=max(0,int(q[:,0].min())-2),min(W,int(q[:,0].max())+3);a1,b1=max(0,int(q[:,1].min())-2),min(H,int(q[:,1].max())+3)
        if b0<=a0 or b1<=a1:continue
        m=np.zeros((b1-a1,b0-a0),np.uint8);cv2.fillPoly(m,[np.round((q-np.array([a0,a1]))*16).astype(np.int32)],255,cv2.LINE_AA,4);m=(m.astype(np.float32)/255*a)[...,None];s=(slice(a1,b1),slice(a0,b0));c=col[s] if isinstance(col,np.ndarray) and col.ndim==3 else col;img[s]=img[s]*(1-m)+c*m
def cloud(img,cx,base,w,h,seed,tones,a=1.):
    """a heaped cloud: round heads that climb to a peak, each one a white cap over a blue belly"""
    r=np.random.default_rng(seed);B=[]
    for i in range(int(26+w/26)):
        u=r.random()*2-1;top=(1-abs(u)**1.35)*(.72+.28*math.sin(u*4+seed));v=r.random()**.8*top;q=h*(.10+.15*r.random())*(1.25-.6*v)+w*.012;B.append((cx+u*w*.5*(1-.35*v),base-v*h*.86-q*.4,q))
    B.sort(key=lambda b:b[1])
    lay=np.zeros((H,W,3),np.float32);al=np.zeros((H,W),np.float32)
    def disc(x,y,q,col,k=1.,ex=1.):
        P=[(x+math.cos(t)*q*ex*(1+.045*math.sin(t*6+x)),y+math.sin(t)*q*(1+.045*math.sin(t*6+x))) for t in np.linspace(0,2*math.pi,40,endpoint=False)];fill(img,P,col,k*a)
    for i,(x,y,q) in enumerate(B):
        t=np.clip((base-y)/h,0,1);d=hx(tones[2])*(1-t)+hx(tones[1])*t;disc(x,y,q,d);disc(x-q*.10,y-q*.14,q*.84,hx(tones[1])*(1-t*.6)+hx(tones[0])*t*.6);disc(x-q*.20,y-q*.26,q*.62,hx(tones[0]))
def streaks(img,n,seed,col,y0,y1,a):
    r=np.random.default_rng(seed)
    for _ in range(n):
        x,y=r.random()*W,r.uniform(y0,y1)*H;l=r.uniform(160,620);t=r.uniform(3,13);sl=r.uniform(-.05,.02);up=[];dn=[]
        for k in range(13):
            u=k/12;q=t*math.sin(math.pi*u)**.7*(.6+.4*r.random());up.append((x+u*l,y+u*l*sl-q));dn.append((x+u*l,y+u*l*sl+q*.55))
        fill(img,up+dn[::-1],hx(col),a*r.uniform(.45,1.))
def ridge(img,base,amp,rough,seed,light,dark,haze,foot,lines=None):
    """a range of mountains: planes lit from the left, drowned in haze at the foot"""
    f=noise1(rough,seed)*.62+noise1(rough*3.2,seed+1)*.26+noise1(rough*9,seed+2)*.12;f=(f-f.min())/(f.max()-f.min());top=base-amp*f;Y,X=np.mgrid[0:H,0:W].astype(np.float32);m=np.clip(Y-top[None],0,1);dep=(Y-top[None])
    n=noise2(120,260,seed+3);sl=np.gradient(cv2.GaussianBlur(top[None].astype(np.float32),(0,0),3)[0]);g=np.roll(n,3,1)-np.roll(n,-3,1);k=np.clip(sl[None]*-.9+g*26+.5+.18*np.sin(X/17+dep/23),0,1);k=np.clip((k-.5)*5+.5,0,1)[...,None];c=hx(light)*(k)+hx(dark)*(1-k);fo=np.clip(dep/foot,0,1)[...,None]**.8;c=c*(1-fo)+hx(haze)*fo
    if lines:
        e=np.clip(1.6-np.abs(dep-1.4),0,1)[...,None]*.8;c=c*(1-e)+hx(lines)*e
    img[:]=img*(1-m[...,None])+c*m[...,None]
def spire(img,x,base,w,h,seed,light,dark,line,haze,k):
    """a stone needle with ledges like rings round a finger; k: how far it is lost in the haze"""
    r=np.random.default_rng(seed);n=26;L=[];R=[];led=sorted(r.uniform(.12,.62,r.integers(1,4)));c1=hx(light)*(1-k)+hx(haze)*k;c2=hx(dark)*(1-k)+hx(haze)*k;cl=hx(line)*(1-k*.85)+hx(haze)*k*.85
    for i in range(n+1):
        t=i/n;q=w*.5*((1-t)**.62*.86+.06)*(1+.10*r.normal()*(1-t));L.append((x-q,base-t*h));R.append((x+q*(1+.05*r.normal()),base-t*h))
    fill(img,[(p[0]-2,p[1]) for p in L]+[(L[-1][0],L[-1][1]-3)]+[(p[0]+2,p[1]) for p in R[::-1]],cl);fill(img,L+R[::-1],c1);mid=[(x+w*.5*((1-i/n)**.7)*(.10+.22*r.random()),base-i/n*h) for i in range(n+1)];fill(img,mid+R[::-1],c2)
    for _ in range(int(9*(1-k)+4)):
        t=r.random()*.85;q=w*.5*(1-t)**.62*.8;x0=x+(r.random()*2-1)*q;l=h*r.uniform(.05,.16);fill(img,[(x0-1.2,base-t*h),(x0+1.6,base-t*h),(x0+r.normal()*5+.6,base-t*h+l)],cl,.8)
    for t in led:
        q=w*.5*((1-t)**.62*.9+.12)*1.28;y=base-t*h;th=h*.030+3;fill(img,[(x-q,y),(x+q,y),(x+q*.84,y+th*2.4),(x-q*.84,y+th*2.4)],cl);fill(img,[(x-q+2,y+2),(x+q*.2,y+2),(x+q*.2,y+th*2.1),(x-q*.82,y+th*2.1)],c1*.93);fill(img,[(x+q*.2,y+2),(x+q-2,y+2),(x+q*.82,y+th*2.1),(x+q*.2,y+th*2.1)],c2*.92);fill(img,[(x-q,y-2),(x+q,y-2),(x+q,y+1.5),(x-q,y+1.5)],hx(0x86b05c)*(1-k)+hx(haze)*k)
def mist(img,y0,y1,col,a,seed):
    Y=np.arange(H)[:,None];m=np.clip((Y-y0)/(y1-y0),0,1)*np.clip(noise2(500,60,seed)*1.5-.2,.35,1.)*a;img[:]=img*(1-m[...,None])+hx(col)*m[...,None]
def island():
    i=grad([(0,0x1e6fe0),(.45,0x4aa6f2),(.80,0xa8e0f8),(.88,0xd8f2f6),(1,0xbfe6f0)]);streaks(i,22,1,0xffffff,.10,.55,.8)
    for x,b,w,h,s in((260,650,520,300,1),(1010,664,420,190,2),(1500,640,640,380,3),(2150,662,380,170,4),(2650,655,560,280,5)):cloud(i,x,b,w,h,s,(0xffffff,0xe4f2fc,0xa9cfee))
    ridge(i,HZ-6,150,7,11,0xa9cbe4,0x8db6da,0xcfeaf2,150);ridge(i,HZ+4,96,12,31,0x7fb59a,0x5f9a92,0xbfe2e4,120,0x4f8088);return i
def valley():
    i=grad([(0,0x2a6be0),(.42,0x5c9ff0),(.80,0xb4d8f4),(.90,0xdcecf2),(1,0xb9cfe0)]);streaks(i,40,2,0xffffff,.05,.62,.85)
    for x,b,w,h,s in((420,560,460,190,7),(1900,540,600,240,8),(2820,585,360,150,9)):cloud(i,x,b,w,h,s,(0xffffff,0xe6f0fb,0xb4cdea))
    r=np.random.default_rng(5)
    for k,n,wh in((.72,26,(70,210)),(.46,17,(105,330)),(.18,11,(150,480))):
        for q in range(n):spire(i,(q+r.random())*W/n,HZ+30,wh[0]*r.uniform(.7,1.3),wh[1]*r.uniform(.55,1.1),int(r.integers(1e6)),0xb9ab9e,0x7f7a8c,0x3a3548,0xb8d0e6,k)
        mist(i,HZ-150+int((1-k)*70),HZ+30,0xc6dcec,.72,int(k*100))
    return i
def forest():
    i=grad([(0,0x2f6a4c),(.35,0x5f9a62),(.72,0xb8d98a),(.9,0xe4f0b0),(1,0x8fb878)]);r=np.random.default_rng(3)
    for k,c,n,w in((0,0xa6cc84,26,34),(1,0x7fb070,20,54),(2,0x568c5a,14,84),(3,0x346647,9,120)):
        for q in range(n):
            x=(q+r.random())*W/n;l=r.normal()*110;ww=w*r.uniform(.6,1.3);P=[(x-ww*.9,H),(x-ww*.5,HZ-60),(x+l-ww*.36,-4),(x+l+ww*.36,-4),(x+ww*.5,HZ-60),(x+ww*.9,H)];fill(i,P,hx(c));fill(i,[(x+ww*.05,H),(x+l+ww*.05,-4),(x+l+ww*.36,-4),(x+ww*.5,HZ-60),(x+ww*.9,H)],hx(c)*.86)
        for q in range(n*2):
            x,y=r.random()*W,r.uniform(-20,150-k*20);R=r.uniform(60,150);fill(i,[(x+math.cos(t)*R*(1+.07*abs(math.sin(t*6))),y+math.sin(t)*R*.62*(1+.09*abs(math.sin(t*6)))) for t in np.linspace(0,6.28,44)],hx(c)*(.82+.1*r.random()))
        mist(i,HZ-260+k*60,HZ+40,0xdcecaa,.5-.09*k,20+k)
    return i
def town():
    i=grad([(0,0x1f8ee6),(.45,0x4fb8f0),(.82,0xb6ecf6),(.9,0xe6f8f4),(1,0xc2e4ea)]);streaks(i,14,4,0xffffff,.08,.4,.7);r=np.random.default_rng(12)
    for x,b,w,h,s in((160,660,460,330,21),(760,670,360,200,22),(1340,655,560,420,23),(2010,668,420,240,24),(2560,655,620,360,25)):cloud(i,x,b,w,h,s,(0xffffff,0xdff3fb,0x9fd4ee))
    ridge(i,HZ-4,120,8,41,0xb4d6e6,0x98c2dc,0xd6eef2,140);ridge(i,HZ+6,70,14,51,0x86bfa6,0x68a49c,0xc4e6e4,100,0x4f8a8c)
    for q in range(130):
        x=r.random()*W;y=HZ-r.uniform(2,34);w=r.uniform(7,15);h=r.uniform(7,18);k=.35;c=[0xf4e2c0,0xf0b8a0,0xc8e4dc,0xffe0a0,0xe8f0f4][q%5];fill(i,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],hx(c)*(1-k)+hx(0xc4e6e4)*k);fill(i,[(x-1.5,y),(x+w/2,y-w*.4),(x+w+1.5,y)],hx([0xc85a42,0x3f8a8c,0xd89040][q%3])*(1-k)+hx(0xc4e6e4)*k)
    mist(i,HZ-20,HZ+30,0xdcf2f2,.8,9);return i
def factory():
    i=grad([(0,0x0c1030),(.4,0x1c2350),(.78,0x3d3a6e),(.88,0x6a4a72),(1,0x2a2348)]);n=noise2(520,120,7)*.6+noise2(170,50,8)*.3+noise2(50,22,9)*.1
    for lo,c,a in((.44,0x2b3266,.85),(.53,0x3b4078,.75),(.60,0x545290,.7),(.66,0x7a6a9c,.55)):
        m=np.clip((n-lo)/.012,0,1)*a;m*=np.clip(1.15-np.arange(H)[:,None]/HZ*.6,0,1);i[:]=i*(1-m[...,None])+hx(c)*m[...,None]
    r=np.random.default_rng(6)
    for k,c,cnt in((0,0x3a3560,34),(1,0x272347,24),(2,0x181634,15)):
        for q in range(cnt):
            x=(q+r.random())*W/cnt;w=r.uniform(16,46)*(1+k*.45);h=r.uniform(70,250)*(1+k*.18);t=r.random();P=[(x-w,HZ+30),(x-w*.72,HZ-h),(x+w*.72,HZ-h),(x+w,HZ+30)];fill(i,P,hx(c))
            if t<.45:fill(i,[(x-w*.95,HZ-h),(x-w*.95,HZ-h-9),(x+w*.95,HZ-h-9),(x+w*.95,HZ-h)],hx(c));fill(i,[(x-w*.7,HZ-h-8),(x,HZ-h-w*1.5),(x+w*.7,HZ-h-8)],hx(c))
            for z in range(int(h/34)):
                if r.random()<.5:yy=HZ-h+18+z*34;xx=x+r.uniform(-.4,.4)*w;fill(i,[(xx-3-k,yy),(xx+3+k,yy),(xx+3+k,yy+9+k*2),(xx-3-k,yy+9+k*2)],hx([0xffb648,0xff8a3a,0xffe08a][r.integers(3)]),.55+.2*k)
        for q in range(cnt//2):
            x=r.random()*W;y=HZ-r.uniform(20,150);l=r.uniform(90,330);fill(i,[(x,y),(x+l,y+r.normal()*8),(x+l,y+7+k*2),(x,y+7+k*2)],hx(c))
        mist(i,HZ-120+k*40,HZ+30,0x4a3f6e,.42,30+k)
    return i
def arena():
    """evening over the ring: blue above, rose below, long clouds lit from underneath"""
    i=grad([(0,0x2f56b4),(.26,0x5c7ccb),(.48,0xa79bcc),(.64,0xe6a9a8),(.78,0xf7c092),(.88,0xfbdca6),(1,0xe8b8a0)]);n=noise2(620,46,71)*.60+noise2(210,24,72)*.28+noise2(60,12,73)*.12;Y=np.arange(H)[:,None]/HZ
    for lo,c,a in((.53,0x8f93cc,.45),(.585,0xc9a3bd,.55),(.635,0xf0b7a4,.60)):m=np.clip((n-lo)/.022,0,1)*a*np.clip(1.2-np.abs(Y-.44)*1.6,0,1);i[:]=i*(1-m[...,None])+hx(c)*m[...,None]
    streaks(i,54,74,0xffdcc0,.20,.70,.55);streaks(i,20,75,0x7680c6,.03,.36,.45)
    for x,b,w,h,s in((330,560,760,120,31),(1240,600,560,90,32),(1880,540,660,110,33),(2660,590,820,130,34)):cloud(i,x,b,w,h,s,(0xffe2c4,0xf0b4a8,0xa995c0),.92)
    ridge(i,HZ-6,140,7,81,0xb99bc0,0x9a86b8,0xf2c4ae,150);ridge(i,HZ+4,86,12,91,0x7f6f9c,0x685f92,0xe0ab9e,110,0x4c4676);return i
S=dict(island=island,valley=valley,forest=forest,town=town,factory=factory,arena=arena)
if __name__=='__main__':
    for n in(S if sys.argv[1]=='all' else [sys.argv[1]]):
        i=np.clip(S[n](),0,1);i=(cv2.GaussianBlur(i,(0,0),.6)[...,::-1]*255).astype(np.uint8);cv2.imwrite(OUT+f'sky_{n}.webp',i,[cv2.IMWRITE_WEBP_QUALITY,80]);print(n,os.path.getsize(OUT+f'sky_{n}.webp'))
        if len(sys.argv)>2:cv2.imwrite(f'{sys.argv[2]}/sky_{n}.png',cv2.resize(i,(1536,384),interpolation=cv2.INTER_AREA))
