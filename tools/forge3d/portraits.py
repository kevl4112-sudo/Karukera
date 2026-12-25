"""python3 portraits.py <dir with the pictures from portraits.js> [sheet.jpg]   trims them and writes dist/art/cast/<id>.webp and <id>_f.webp"""
import cv2,numpy as np,glob,json,os,sys
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/cast/')
def shrink(p,w,h):
    p=p.astype(np.float32);p[...,:3]*=p[...,3:]/255;p=cv2.resize(p,(w,h),interpolation=cv2.INTER_AREA);A=np.clip(p[...,3:],0,255);p[...,:3]=np.clip(p[...,:3]/np.maximum(A/255,.004),0,255);p[...,3:]=A;return p.astype(np.uint8)
HEAD={} # where the head is in each card, for the cut-in
def one(f):
    n=os.path.basename(f)[:-4];i=cv2.imread(f,-1);a=i[...,3]>24;ys,xs=np.where(a)
    if n.endswith('_f'):
        h,w=i.shape[:2];s=int(h*.92);x0=(w-s)//2 if w>s else 0;i=i[int(h*.03):int(h*.03)+s,x0:x0+s];i=shrink(i,224,224)
    else:
        y0,x0=max(0,ys.min()-3),max(0,xs.min()-3);i=i[y0:ys.max()+4,x0:xs.max()+4];hx,hy=map(float,open(f[:-4]+'.head').read().split());HEAD[n]=[round((hx-x0)/i.shape[1],3),round((hy-y0)/i.shape[0],3),round(i.shape[1]/i.shape[0],3)];h=760;w=round(i.shape[1]*h/i.shape[0]);i=shrink(i,w,h)
    cv2.imwrite(D+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,84]);return n,i
if __name__=='__main__':
    R=[one(f) for f in sorted(glob.glob(sys.argv[1]+'/*.png'))]
    P=D+'../roster.js';e=open(P,encoding='utf8').read();a=e.index('A.HEADS={');b=e.index('};',a)+2;old=json.loads(e[a+8:b-1]);old.update(HEAD);open(P,'w',encoding='utf8').write(e[:a]+'A.HEADS='+json.dumps(old,separators=(',',':'))+';'+e[b:])
    if len(sys.argv)>2:
        bg=np.array([92,64,46.]);on=lambda i:(i[...,:3]*(i[...,3:]/255.)+bg*(1-i[...,3:]/255.)).astype(np.uint8);T=[]
        for n,i in R:
            i=on(i);k=min(330/i.shape[1],380/i.shape[0]);i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);o=np.full((380,330,3),bg,np.uint8);y=380-i.shape[0];x=(330-i.shape[1])//2;o[y:y+i.shape[0],x:x+i.shape[1]]=i;T.append(o)
        while len(T)%8:T.append(T[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[k:k+8]) for k in range(0,len(T),8)]),[1,88])
