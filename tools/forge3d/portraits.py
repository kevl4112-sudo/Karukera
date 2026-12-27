"""python3 portraits.py <dir with the pictures from portraits.js> [sheet.jpg]   trims them and writes dist/art/cast/<id>.webp and <id>_f.webp"""
import cv2,numpy as np,glob,json,os,re,sys
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/cast/')
def shrink(p,w,h):
    p=p.astype(np.float32);p[...,:3]*=p[...,3:]/255;p=cv2.resize(p,(w,h),interpolation=cv2.INTER_AREA);A=np.clip(p[...,3:],0,255);p[...,:3]=np.clip(p[...,:3]/np.maximum(A/255,.004),0,255);p[...,3:]=A;return p.astype(np.uint8)
HEAD={} # where the head is in each card, for the cut-in
# ---- the small picture is a finished little poster: painted burst in the fighter's element, light along the edge, ink around the shape
HUE=dict(fire=0xff6a1f,storm=0xffc21a,spirit=0x8a45ff,sea=0x12b8d8,iron=0xd8402a,wind=0x35c8a8,gold=0xffa51f,leaf=0x5fae24,coral=0xff5a48,shadow=0xc01848,salt=0x5aa8e8,sand=0xd89038,ember=0xff7a18,crystal=0x18c088,ghost=0x18c8b0,moon=0x7a5ae8,petal=0x38c888)
def element(n):
    e=open(D+'../roster.js',encoding='utf8').read();h=open(D+'../fighters.js',encoding='utf8').read()+open(D+'../heroes.js',encoding='utf8').read()
    global IDS
    if not IDS:
        first=re.findall(r"Object\.assign\(H\[(\d)\],\{cls:'(\w+)'.*?el:'(\w+)'",e);order=['toussaint','leo','anselm','yana','kairo','zaria','makoa','amara']
        for i,c,l in first:IDS[order[int(i)]]=l
        for m in re.finditer(r"id:'(\w+)'",e):
            t=re.search(r"\bel:'(\w+)'",e[m.end():m.end()+900])
            if t:IDS.setdefault(m.group(1),t.group(1))
    return IDS.get(n,'gold')
IDS={}
def noise(rng,h,w,c):
    return cv2.resize(rng.random((max(2,h//c+2),max(2,w//c+2))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def ground(el,seed,S,side):
    """deep colour, a painted sun behind the head, strokes rushing out of it, a corner of dots"""
    rng=np.random.default_rng(seed);x=HUE[el];hue=np.array([x&255,x>>8&255,x>>16&255],np.float32)/255;yy,xx=np.mgrid[0:S,0:S].astype(np.float32)/S;cx,cy=.5-.10*side,.42;dx,dy=xx-cx,yy-cy;r=np.hypot(dx,dy);a=np.arctan2(dy,dx)
    deep=hue**1.6*.30+np.array([.07,.03,.04]);mid=hue*.92;hot=np.minimum(1,hue*.55+.62)
    n=noise(rng,S,S,S//9)*.5+noise(rng,S,S,S//22)*.3+noise(rng,S,S,S//48)*.2;k=np.clip(1.15-r*1.55+(n-.5)*.35,0,1);o=deep+(mid-deep)*k[...,None]
    turn=(a/np.pi+1)/2;tab=rng.random(64).astype(np.float32);band=tab[(turn*64).astype(int)%64];fine=cv2.GaussianBlur(rng.random((1,720)).astype(np.float32),(5,1),0)[0][(turn*720).astype(int)%720]
    ray=np.clip((band-.52)*5+(fine-.5)*3.2+(n-.5)*1.4,0,1)*np.clip((r-.26)*4.2,0,1);o=o+(hot-o)*(ray*.62)[...,None]
    sun=1/(1+np.exp((r-.36+(n-.5)*.10)*60));o=o+(hot-o)*(sun*.80)[...,None]
    g=S/26;u,v=(xx*S+yy*S*.5)/g,(yy*S-xx*S*.5)/g;dot=np.hypot(u%1-.5,v%1-.5);fade=np.clip((yy*1.1+(xx if side>0 else 1-xx)*.55)-.80,0,1);ds=1/(1+np.exp((dot-.55*fade**.5)*22))*(fade>0);o=o+(deep*.55-o)*(ds*.75)[...,None]
    return np.clip(o,0,1)
def poster(f,n,S=640,out=288):
    i=cv2.imread(f,-1).astype(np.float32)/255;hx,hy,lean,side=map(float,open(f[:-4]+'.head').read().split());side=1 if side>0 else -1;i[...,:3]*=i[...,3:]
    big=.88;M=cv2.getRotationMatrix2D((hx,hy),lean,S/600*big);M[0,2]+=S*(.5-.02*side)-hx;M[1,2]+=S*.50-hy;i=cv2.warpAffine(i,M,(S,S),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT);al=np.clip(i[...,3],0,1);el=element(n)
    bg=ground(el,sum(map(ord,n)),S,side);x=HUE[el];hue=np.array([x&255,x>>8&255,x>>16&255],np.float32)/255;c=i[...,:3]/np.maximum(al,.01)[...,None]
    # a little more contrast, then the element's light along the edge away from the sun
    l=c.mean(2,keepdims=True);c=l+(c-l)*1.03;c=np.clip(c*1.05,0,1);c=c+(c*c*(3-2*c)-c)*.34
    sh=lambda dx,dy,b:cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(S,S),borderMode=cv2.BORDER_REPLICATE),(0,0),b)
    edge=np.clip(al-sh(-side*-13,7,2.2),0,1)*(1-np.mgrid[0:S,0:S][0]/S*.55);c=c+(np.minimum(1,hue*.75+.42)-c)*(np.clip(edge*1.6,0,1)*.82)[...,None]
    edge2=np.clip(al-sh(-side*5,5,1.2),0,1);c=c+(1-c)*(np.clip(edge2*1.3,0,1)*.30)[...,None]
    yy=np.mgrid[0:S,0:S][0]/S;c*=(1-.38*np.clip((yy-.72)/.28,0,1))[...,None]
    ink=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)));glow=cv2.GaussianBlur(ink,(0,0),16);o=bg*(1-.45*glow[...,None]*np.clip(yy*1.4,0,1)[...,None]);o=o*(1-ink[...,None])+np.array([.10,.06,.08])*ink[...,None];o=o*(1-al[...,None])+np.clip(c,0,1)*al[...,None]
    return cv2.resize((np.clip(o,0,1)*255).astype(np.uint8),(out,out),interpolation=cv2.INTER_AREA)
# ---- the tall card: the same painted ground, higher, with the fighter from the belt up breaking out of it
def card(f,n,W=600,H=800,out=(300,400)):
    i=cv2.imread(f,-1).astype(np.float32)/255;hx,hy,lean,side=map(float,open(f[:-4]+'.head').read().split());side=1 if side>0 else -1;i[...,:3]*=i[...,3:]
    M=cv2.getRotationMatrix2D((hx,hy),lean,1.30);M[0,2]+=W*.5-hx;M[1,2]+=H*.33-hy;i=cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT);al=np.clip(i[...,3],0,1);el=element(n);x=HUE[el];hue=np.array([x&255,x>>8&255,x>>16&255],np.float32)/255
    bg=ground(el,sum(map(ord,n))+7,H,side)[:,(H-W)//2:(H-W)//2+W];c=i[...,:3]/np.maximum(al,.01)[...,None];l=c.mean(2,keepdims=True);c=np.clip((l+(c-l)*1.05)*1.06,0,1);c=c+(c*c*(3-2*c)-c)*.34
    sh=lambda dx,dy,b:cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE),(0,0),b);yy=np.mgrid[0:H,0:W][0]/H
    edge=np.clip(al-sh(side*11,6,2.),0,1)*(1-yy*.5);c=c+(np.minimum(1,hue*.75+.42)-c)*(np.clip(edge*1.6,0,1)*.80)[...,None];c*=(1-.30*np.clip((yy-.7)/.3,0,1))[...,None]
    ink=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)));light=cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));light=cv2.GaussianBlur(light,(0,0),1.2);o=bg*(1-light[...,None])+np.minimum(1,hue*.35+.68)*light[...,None];o=o*(1-ink[...,None])+np.array([.10,.05,.08])*ink[...,None];o=o*(1-al[...,None])+np.clip(c,0,1)*al[...,None]
    return cv2.resize((np.clip(o,0,1)*255).astype(np.uint8),out,interpolation=cv2.INTER_AREA)
def one(f):
    n=os.path.basename(f)[:-4]
    if n.endswith('_c'):
        i=card(f,n[:-2]);cv2.imwrite(D+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,85]);return n,i
    if n.endswith('_f'):
        i=poster(f,n[:-2]);cv2.imwrite(D+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,86]);return n,i
    i=cv2.imread(f,-1);a=i[...,3]>24;ys,xs=np.where(a)
    if 1:
        y0,x0=max(0,ys.min()-3),max(0,xs.min()-3);i=i[y0:ys.max()+4,x0:xs.max()+4];hx,hy=map(float,open(f[:-4]+'.head').read().split()[:2]);HEAD[n]=[round((hx-x0)/i.shape[1],3),round((hy-y0)/i.shape[0],3),round(i.shape[1]/i.shape[0],3)];h=760;w=round(i.shape[1]*h/i.shape[0]);i=shrink(i,w,h)
    cv2.imwrite(D+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,84]);return n,i
if __name__=='__main__':
    R=[one(f) for f in sorted(glob.glob(sys.argv[1]+'/*.png'))]
    P=D+'../roster.js';e=open(P,encoding='utf8').read();a=e.index('A.HEADS={');b=e.index('};',a)+2;old=json.loads(e[a+8:b-1]);old.update(HEAD);open(P,'w',encoding='utf8').write(e[:a]+'A.HEADS='+json.dumps(old,separators=(',',':'))+';'+e[b:])
    if len(sys.argv)>2:
        bg=np.array([92,64,46.]);on=lambda i:i if i.shape[2]==3 else (i[...,:3]*(i[...,3:]/255.)+bg*(1-i[...,3:]/255.)).astype(np.uint8);T=[]
        for n,i in R:
            i=on(i);k=min(330/i.shape[1],380/i.shape[0]);i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);o=np.full((380,330,3),bg,np.uint8);y=380-i.shape[0];x=(330-i.shape[1])//2;o[y:y+i.shape[0],x:x+i.shape[1]]=i;T.append(o)
        while len(T)%8:T.append(T[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[k:k+8]) for k in range(0,len(T),8)]),[1,88])
