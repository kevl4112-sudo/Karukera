import cv2,numpy as np,sys,json,time,base64,struct
from scipy import ndimage as ni
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from skimage.measure import marching_cubes
import fast_simplification as fs
from heroes_def import H
from seg import seg
S=.0023; Q=3  # metres per sheet pixel; grid step in pixels
name=sys.argv[1];D=H[name];t0=time.time()
im,m=seg(name);HH=1024;W=768
F=m[:,:W].copy();B=m[:,W:][:,::-1].copy()       # back view mirrored into the front frame
cx=D['cx'];ground=D['ground']
# ---------- register back view onto the front silhouette ----------
def sd(a):return ni.distance_transform_edt(a)-ni.distance_transform_edt(~a)
def fitbox(a):
    ys,xs=np.where(a);return xs.min(),xs.max(),ys.min(),ys.max()
fb,bb=fitbox(F),fitbox(B)
yy,xx=np.mgrid[0:HH,0:W].astype(np.float32)
mx=((xx-fb[0])/(fb[1]-fb[0])*(bb[1]-bb[0])+bb[0]).astype(np.float32);my=((yy-fb[2])/(fb[3]-fb[2])*(bb[3]-bb[2])+bb[2]).astype(np.float32)
sf=np.clip(sd(F),-40,14).astype(np.float32);sb=np.clip(sd(B),-40,14).astype(np.float32)
u=np.zeros_like(xx);v=np.zeros_like(xx)
for sig,it in((22,60),(12,60),(7,50)):
    for _ in range(it):
        w=cv2.remap(sb,(mx+u).astype(np.float32),(my+v).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);d=w-sf
        gx=cv2.Sobel(w,cv2.CV_32F,1,0,scale=.125);gy=cv2.Sobel(w,cv2.CV_32F,0,1,scale=.125);k=d/(gx*gx+gy*gy+d*d*.02+.3)
        u-=np.clip(k*gx,-3,3);v-=np.clip(k*gy,-3,3);u=cv2.GaussianBlur(u,(0,0),sig);v=cv2.GaussianBlur(v,(0,0),sig)
bx,by=(mx+u).astype(np.float32),(my+v).astype(np.float32)
Bw=cv2.remap(B.astype(np.float32),bx,by,cv2.INTER_LINEAR)>.5
print(name,'IoU',round((Bw&F).sum()/(Bw|F).sum(),3),round(time.time()-t0,1))
# ---------- textures at 2x ----------
def fill(img,mask,er):
    mk=ni.binary_erosion(mask,iterations=er)|(ni.binary_opening(mask,iterations=er+2)==0)&ni.binary_erosion(mask,iterations=2)
    idx=ni.distance_transform_edt(~mk,return_distances=False,return_indices=True);return img[idx[0],idx[1]]
import os
up=cv2.imread(name+'_x2.png') if os.path.exists(name+'_x2.png') else cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
f2=up[:,:W*2];b2=up[:,W*2:][:,::-1]
big=lambda a:cv2.resize(a.astype(np.float32),(W*2,HH*2),interpolation=cv2.INTER_LINEAR)
b2w=cv2.remap(b2,(big(bx)*2+.5),(big(by)*2+.5),cv2.INTER_LANCZOS4)
ftex=fill(f2,big(F)>.5,D.get('erode',5));btex=fill(b2w,(big(Bw)>.5)&(big(F)>.3),5)
# ---------- 2D parts ----------
def poly(p):
    a=np.zeros((HH,W),np.uint8);cv2.fillPoly(a,[np.array(p,np.int32)],1);return a>0
def cap(a,b,ra,rb):
    a,b=np.array(a,float),np.array(b,float);ab=b-a;t=np.clip(((xx-a[0])*ab[0]+(yy-a[1])*ab[1])/(ab@ab),0,1)
    return np.hypot(xx-a[0]-t*ab[0],yy-a[1]-t*ab[1])<ra+(rb-ra)*t
lab=cv2.cvtColor(im[:,:W],cv2.COLOR_BGR2LAB)
labb=cv2.cvtColor(cv2.remap(im[:,W:][:,::-1],bx.astype(np.float32),by.astype(np.float32),cv2.INTER_LINEAR),cv2.COLOR_BGR2LAB)
J=D['joints']
env=dict(M=F,Bw=Bw,poly=poly,cap=cap,xx=xx,yy=yy,J=J,np=np,ni=ni,L=lab[...,0].astype(int),LB=labb[...,0].astype(int),a=lab[...,1].astype(int),b=lab[...,2].astype(int))
def comp(a,seed):
    lb,_=ni.label(a);sx,sy=seed;i=lb[sy,sx]
    if i==0:
        d=np.where(a,np.hypot(xx-sx,yy-sy),1e9);yy0,xx0=np.unravel_index(d.argmin(),d.shape);i=lb[yy0,xx0]
    return lb==i
env['comp']=comp
parts=D['parts'](env)  # list of dict(name,mask,kf,kb,zc,group)
# ---------- inflate each part ----------
gx_=np.arange(0,W,Q);gy_=np.arange(0,HH,Q);nx,ny=len(gx_),len(gy_)
def poisson(mask):
    sdm=sd(mask);s=ni.zoom(sdm,1,order=1)[::Q,::Q];ins=s>0
    id_=-np.ones(ins.shape,int);id_[ins]=np.arange(ins.sum());n=ins.sum();r,c=np.where(ins);i=id_[r,c]
    rows=[i];cols=[i];vals=[np.full(n,4.)]
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        r2=np.clip(r+dy,0,ny-1);c2=np.clip(c+dx,0,nx-1);j=id_[r2,c2];ok=j>=0;rows.append(i[ok]);cols.append(j[ok]);vals.append(np.full(ok.sum(),-1.))
        # sub-cell boundary: move the zero crossing to the true silhouette
        s0=s[r,c][~ok];s1=np.minimum(s[r2,c2][~ok],-.01);th=np.clip(s0/(s0-s1),.15,1);vals[0][~ok]+=1/th-1
    A=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    sol=spsolve(A.tocsc(),np.full(n,2*Q*Q*1.));U=np.zeros(ins.shape);U[ins]=sol
    # negative side keeps the slope so the iso-surface closes cleanly
    U=np.where(ins,U,s*Q*2.0);return U*S*S,s
zmax=D.get('zmax',.54);dz=S*Q;gz=np.arange(-zmax,zmax+dz,dz)
ZZ=gz[None,None,:]
fields={};order=[]
for p in parts:
    U,s=poisson(p['mask']);U=ni.gaussian_filter(U,p.get('soft',.8))
    def grid(v):
        if np.isscalar(v):return v
        return v[::Q,::Q]
    kf,kb=grid(p.get('kf',1.)),grid(p.get('kb',1.));zc=grid(p.get('zc',0.));
    lim=p.get('lim',9.);uf=np.where(U>0,1,0)
    hf=np.sqrt(np.maximum(U,0))*kf;hb=np.sqrt(np.maximum(U,0))*kb
    hf=lim*np.tanh(hf/lim);hb=p.get('limb',lim)*np.tanh(hb/p.get('limb',lim))
    if 'addf' in p:hf=hf+grid(p['addf'])*np.minimum(1,np.maximum(U,0)/.0004)
    if 'addb' in p:hb=hb+grid(p['addb'])*np.minimum(1,np.maximum(U,0)/.0004)
    zz=ZZ-np.asarray(zc)[...,None] if not np.isscalar(zc) else ZZ-zc
    h=np.where(zz>0,hf[...,None],hb[...,None]);az=np.abs(zz)
    base=np.where(U>0,0,U)[...,None]
    g=(h*h-az*az+base*1.0)/(h+az+.012)
    p['g']=g.astype(np.float32)
groups={}
for p in parts:groups.setdefault(p.get('group','main'),[]).append(p)
def smax(a,b,k):
    h=np.clip(.5+.5*(a-b)/k,0,1);return b*(1-h)+a*h+k*h*(1-h)
V=[];N=[];FC=[];PI=[];off=0
tot=D.get('tris',20000)
sizes={}
for gname,ps in groups.items():
    f=ps[0]['g'].copy();own=np.zeros(f.shape,np.int8);best=f.copy()
    for i,p in enumerate(ps[1:],1):
        own=np.where(p['g']>best,i,own);best=np.maximum(best,p['g']);f=smax(f,p['g'],.018)
    f=ni.gaussian_filter(f,.7)
    f[0]=f[-1]=-1;f[:,0]=f[:,-1]=-1;f[...,0]=f[...,-1]=-1
    v,fc,_,_=marching_cubes(f,0)
    lb_n=len(fc);share=D.get('share',{}).get(gname)
    target=share or tot
    # keep the head dense: simplify body and head with separate budgets
    v2,f2_=fs.simplify(v.astype(np.float32),fc.astype(np.int32),target_count=min(target,len(fc)),agg=4)
    v2=np.asarray(v2,float)
    g=np.stack([ni.map_coordinates(ni.sobel(f,axis=a),v2.T,order=1,mode='nearest') for a in range(3)],1)
    n=-g;n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    o=ni.map_coordinates(own.astype(np.float32),v2.T,order=0);
    V.append(v2);N.append(n);FC.append(f2_+off);PI+= [ps[int(k)]['name'] for k in o];off+=len(v2)
    print(' ',gname,lb_n,'->',len(f2_),len(v2))
V=np.concatenate(V);N=np.concatenate(N);FC=np.concatenate(FC);PI=np.array(PI)
py=V[:,0]*Q;px=V[:,1]*Q;zf=-zmax+V[:,2]*dz       # zf: + is towards the viewer of the front art
P=np.stack([-(px-cx)*S,(ground-py)*S,-zf],1);Nn=np.stack([-N[:,1],-N[:,0],-N[:,2]],1)
a=P[FC];fn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);flip=(fn*Nn[FC].sum(1)).sum(1).mean()<0
if flip:FC=FC[:,::-1];fn=-fn
# ---------- skin weights ----------
bones=['rig','spine','head','armB','armA','elbowB','elbowA','handB','handA','fingB','fingA','legB','legA','kneeB','kneeA','footB','footA','sash','hair0','hair1','hair2','flapB','flapA']
bi={b:i for i,b in enumerate(bones)}
WT=np.zeros((len(P),len(bones)),np.float32)
sm=lambda e0,e1,x:(lambda t:t*t*(3-2*t))(np.clip((x-e0)/(e1-e0),0,1))
XY=np.stack([px,py],1)
def along(a,b):a,b=np.array(a,float),np.array(b,float);d=b-a;return (XY-a)@d/np.linalg.norm(d),np.linalg.norm(d)
def add(sel,b,w):WT[sel,bi[b]]+=(w[sel] if not np.isscalar(w) else w)
if name!='leo':PI=PI.astype(object);PI[np.isin(PI,['legA','legB'])&(py<D['hem']-8)]='torso'
for s in 'AB':
    sel=PI=='arm'+s
    t1,l1=along(J['shoulder'+s],J['elbow'+s]);t2,l2=along(J['elbow'+s],J['wrist'+s]);t3,l3=along(J['wrist'+s],J['knuck'+s])
    wa=sm(-34,26,t1)
    if 'pad' in D: wa=np.maximum(wa*1.0,0)
    we=sm(-24,24,t2);wh=sm(-14,14,t3);wf=sm(l3-10,l3+8,t3)
    hang=D.get('sleeve')
    if hang:                      # wide sleeves hang from the forearm, hands move on their own
        pass
    add(sel,'spine',1-wa);add(sel,'arm'+s,wa*(1-we));add(sel,'elbow'+s,wa*we*(1-wh));add(sel,'hand'+s,wa*we*wh*(1-wf));add(sel,'fing'+s,wa*we*wh*wf)
    sel=PI=='leg'+s
    t1,l1=along(J['hip'+s],J['knee'+s]);t2,l2=along(J['knee'+s],J['ankle'+s]);w1=sm(-30,40,t1);w2=sm(-30,30,t2);w3=sm(l2-22,l2+12,t2)
    add(sel,'rig',1-w1);add(sel,'leg'+s,w1*(1-w2));add(sel,'knee'+s,w1*w2*(1-w3));add(sel,'foot'+s,w1*w2*w3)
wy,ny_,hy=J['waist'][1],J['neck'][1],D['hem']
mid=(J['hipA'][0]+J['hipB'][0])/2
sel=np.isin(PI,['torso','skirt','tailA','tailB'])
up_=sm(wy+22,wy-40,py);leg=sm(wy+45,hy,py)*D.get('skirtleg',.72);side=sm(-34,34,px-mid)
add(sel,'spine',up_);add(sel,'rig',(1-up_)*(1-leg));add(sel,'legB',(1-up_)*leg*side);add(sel,'legA',(1-up_)*leg*(1-side))
# shoulders: torso vertices near the arm root share the arm motion for a soft deltoid
for s in 'AB':
    t1,_=along(J['shoulder'+s],J['elbow'+s]);w=sm(-20,45,t1)*sm(wy-20,wy-90,py)*sm(80,28,np.hypot(px-J['shoulder'+s][0],py-J['shoulder'+s][1]))*.8;w=w*np.isin(PI,['torso'])
    WT*=(1-w)[:,None];WT[:,bi['arm'+s]]+=w
sel=PI=='head';wn=sm(ny_+16,ny_-16,py);add(sel,'spine',1-wn);add(sel,'head',wn)
sel=PI=='tab';w=sm(wy-10,wy+40,py);add(sel,'rig',1-w);add(sel,'sash',w)
for s in 'AB':
    pass
if 'hair' in D:
    for part,(y0,y1,b1,b2) in D['hair'].items():
        sel=PI==part;w=sm(y0,y1,py);add(sel,b1,1-w);add(sel,b2,w)
bad=WT.sum(1)<1e-6;assert not bad.any(),set(PI[bad])
WT/=WT.sum(1,keepdims=True)
idx=np.argsort(-WT,1)[:,:4];ww=np.take_along_axis(WT,idx,1);ww/=ww.sum(1,keepdims=True)
# ---------- face normals: flatten so cel light falls in clean shapes ----------
fcx,fcy,fr=D['face'];w=np.clip(1.25-np.hypot((px-fcx)/fr,(py-fcy)/(fr*1.25)),0,1)*(zf>0)*(PI=='head');w=np.minimum(1,w*2)*.8
sph=np.stack([-(px-fcx)/fr*.75,-(py-fcy)/fr*.35+.12,-np.ones_like(px)],1);sph/=np.linalg.norm(sph,axis=1,keepdims=True)
Nn=Nn*(1-w[:,None])+sph*w[:,None];Nn/=np.linalg.norm(Nn,axis=1,keepdims=True)
# ---------- front/back texture assignment, atlas = [front | back] ----------
fnz=fn[:,2]/(np.linalg.norm(fn,axis=1)+1e-9);front=fnz<.05
for _ in range(2):  # majority filter over shared vertices
    acc=np.zeros(len(P));cnt=np.zeros(len(P))
    for k in range(3):np.add.at(acc,FC[:,k],front);np.add.at(cnt,FC[:,k],1)
    r=(acc/np.maximum(cnt,1))[FC].mean(1);front=np.where(abs(fnz)<.35,r>.5,front)
only=D.get('frontOnly')
x0,x1,y0,y1=fb[0]-6,fb[1]+6,fb[2]-6,min(HH,fb[3]+8);cw,ch=x1-x0,y1-y0
atlas=np.concatenate([ftex[y0*2:y1*2,x0*2:x1*2],btex[y0*2:y1*2,x0*2:x1*2]],1)
u_=(px-x0)/cw*.5;v_=(py-y0)/ch
key=FC*2+(~front)[:,None];uq,inv=np.unique(key,return_inverse=True);inv=inv.reshape(-1,3)
vi=uq//2;bk=uq%2;UV=np.stack([u_[vi]+bk*.5,v_[vi]],1)
inset=1.5/(cw*2);UV[:,0]=np.where(bk==0,np.clip(UV[:,0],inset,.5-inset),np.clip(UV[:,0],.5+inset,1-inset))
P2,N2=P[vi],Nn[vi];I=idx[vi];WW=ww[vi]
# vertex cache-friendly order not needed at this size
aw,ah=2560,2048
tex=cv2.resize(atlas,(aw,ah),interpolation=cv2.INTER_AREA if atlas.shape[1]>aw else cv2.INTER_LANCZOS4)
if name in('toussaint',) :tex=np.clip((tex/255.)**.92*255,0,255).astype(np.uint8)
ok,buf=cv2.imencode('.webp',tex,[cv2.IMWRITE_WEBP_QUALITY,86])
nv=len(P2);SC=1/8000.
pos=np.round(P2/SC).astype('<i2');nrm=np.round(N2*127).astype('i1');uvq=np.round(np.clip(UV,0,1)*65535).astype('<u2')
w8=np.round(WW*255).astype(int);w8[:,0]+=255-w8.sum(1)
blob=pos.tobytes()+uvq.tobytes()+inv.astype('<u2').tobytes()+nrm.tobytes()+I.astype('u1').tobytes()+w8.astype('u1').tobytes()
assert nv<65536
jw=lambda p:[round(-(p[0]-cx)*S,4),round((ground-p[1])*S,4),0]
meta=dict(nv=nv,nt=len(inv),scale=SC,bones=bones,joints={k:jw(v) for k,v in J.items()},height=round((ground-fb[2])*S,3))
open(f'out_{name}.js','w').write('(function(g){(g.KarukeraModels=g.KarukeraModels||{}).'+name+'='+json.dumps(meta)[:-1]+',"data":"'+base64.b64encode(blob).decode()+'","tex":"data:image/webp;base64,'+base64.b64encode(buf.tobytes()).decode()+'"};})(window);\n')
cv2.imwrite(f'tex_{name}.jpg',cv2.resize(atlas,None,fx=.5,fy=.5))
dbg=np.zeros((HH,W,3),np.uint8);rng=np.random.RandomState(3)
for p in parts:dbg[p['mask']]=dbg[p['mask']]//2+rng.randint(60,255,3)//2
cv2.imwrite(f'parts_{name}.jpg',cv2.addWeighted(dbg,.6,im[:,:W],.4,0))
print(' verts',nv,'tris',len(inv),'webp',len(buf)//1024,'KB blob',len(blob)//1024,'KB',round(time.time()-t0,1),'s')
if len(sys.argv)>2:
    for p in np.unique(PI):
        s=PI==p;print(p,s.sum(),'px',px[s].min().round(),px[s].max().round(),'dom',{bones[k]:int((idx[s,0]==k).sum()) for k in np.unique(idx[s,0])})
