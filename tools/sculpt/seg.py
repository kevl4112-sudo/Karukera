import cv2,numpy as np,sys
from scipy import ndimage as ni
import os
U=os.environ.get('KARUKERA_SHEETS','sheets')+'/'  # folder holding the four concept sheets
F={'toussaint':'341819b9','yana':'5e092f90','leo':'68cca622','anselm':'ec8b3390'}
def seg(n):
    im=cv2.imread(U+F[n]+'-image.png');f=im.astype(np.float32)
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32);L,a,b=[lab[...,i] for i in range(3)]
    g=cv2.GaussianBlur(L,(0,0),1);grad=np.hypot(cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1))
    # backdrop: lavender greys; floor shadow: same hue, darker
    X=np.arange(im.shape[1])[None,:];Y=np.arange(im.shape[0])[:,None]
    lim=np.where((n=='yana')&~((Y>425)&(Y<585)&((X<286-(Y-430)*.29)|((X>560)&(X<965))|(X>1330))),207,222)
    bgc=(L>150)&(L<lim)&(abs(a-130)<6)&(abs(b-120)<8)
    y=np.arange(im.shape[0])[:,None]
    sh=(y>790)&(L>88)&(L<207)&(b<121)&(abs(a-131)<8)
    cand=(bgc&(grad<30))|(sh&(grad<110))
    lb,k=ni.label(cand);sz=ni.sum(cand,lb,range(k+1));edge=set(np.unique(np.r_[lb[0],lb[-1],lb[:,0],lb[:,-1]]))
    keep=[i for i in range(1,k+1) if i in edge or sz[i]>1500]
    bg=np.isin(lb,keep)
    bg=ni.binary_dilation(bg,iterations=2)&(bgc|sh|bg)|bg
    m=~bg;m=ni.binary_opening(m,iterations=2)
    lb,k=ni.label(m);sz=ni.sum(m,lb,range(k+1));m=np.isin(lb,[i for i in range(1,k+1) if sz[i]>30000]);
    return im,m
if __name__=='__main__':
    out=[]
    for n in F:
        im,m=seg(n);cv2.imwrite(n+'_mask.png',m.astype(np.uint8)*255)
        v=im.copy();v[~m]=(0,255,0);out.append(v)
    cv2.imwrite('seg.jpg',np.vstack([np.hstack(out[:2]),np.hstack(out[2:])]))
