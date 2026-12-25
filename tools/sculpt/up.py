import ncnn,numpy as np,cv2,sys,time
from seg import U,F
net=ncnn.Net();net.opt.num_threads=2;P='../esr/models/realesrgan-x4plus-anime';net.load_param(P+'.param');net.load_model(P+'.bin')
def x4(im):
    buf=np.ascontiguousarray(im[...,::-1].transpose(2,0,1).astype(np.float32)/255);x=ncnn.Mat(buf).clone();e=net.create_extractor();e.input('data',x);_,o=e.extract('output')
    return (np.array(o).transpose(1,2,0)[...,::-1].clip(0,1)*255).astype(np.uint8)
def tiled(im,t=192,p=10):
    H,W=im.shape[:2];out=np.zeros((H*2,W*2,3),np.uint8);im2=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_REFLECT)
    for y in range(0,H,t):
        for x in range(0,W,t):
            h,w=min(t,H-y),min(t,W-x);c=im2[y:y+h+2*p,x:x+w+2*p]
            if c.std()<4: r=cv2.resize(c,None,fx=2,fy=2)
            else: r=cv2.resize(x4(c),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
            out[y*2:(y+h)*2,x*2:(x+w)*2]=r[2*p:2*p+2*h,2*p:2*p+2*w]
    return out

if __name__=='__main__':
    n=sys.argv[1];im=cv2.imread(U+F[n]+'-image.png');a=cv2.imread(n+'_x2.png');p=10;t=192;H,W=im.shape[:2]
    im2=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_REFLECT);k=0
    bad=lambda r,o:(cv2.GaussianBlur(np.abs(cv2.resize(r,(o.shape[1],o.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)-o).sum(2),(0,0),3)>70).sum()
    for y in range(0,H,t):
        for x in range(0,W,t):
            h,w=min(t,H-y),min(t,W-x);o=im[y:y+h,x:x+w]
            if bad(a[y*2:(y+h)*2,x*2:(x+w)*2],o)<8:continue
            r=cv2.resize(x4(im2[y:y+h+2*p,x:x+w+2*p]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[2*p:2*p+2*h,2*p:2*p+2*w];k+=1
            if bad(r,o)>=8:print('STILL BAD',n,x,y,bad(r,o))
            a[y*2:(y+h)*2,x*2:(x+w)*2]=r
    cv2.imwrite(n+'_x2.png',a);print(n,'redone',k)
