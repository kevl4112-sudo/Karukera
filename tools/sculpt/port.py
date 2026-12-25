import cv2,base64,numpy as np
from seg import seg
B=dict(toussaint=(408,100),leo=(408,118),yana=(372,125),anselm=(400,118));C=dict(toussaint=(70,40,120),leo=(30,150,220),yana=(140,150,40),anselm=(170,90,130));o={}
for n,(x,y) in B.items():
    im=cv2.imread(n+'_x2.png');_,m=seg(n);r=84;a=im[max(0,(y-r)*2):(y+r)*2,(x-r)*2:(x+r)*2].astype(float);k=cv2.resize(m.astype(np.float32),None,fx=2,fy=2)[max(0,(y-r)*2):(y+r)*2,(x-r)*2:(x+r)*2];k=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3))),(0,0),1)[...,None]
    h,w=a.shape[:2];g=np.linspace(1.25,.55,h)[:,None,None]*np.array(C[n],float);a=a*k+g*(1-k);a=cv2.resize(a[:min(h,w),:min(h,w)].clip(0,255).astype(np.uint8),(240,240),interpolation=cv2.INTER_AREA);cv2.imwrite('port_'+n+'.png',a);o[n]='data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',a,[cv2.IMWRITE_WEBP_QUALITY,88])[1].tobytes()).decode()
import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/portraits.js'),'w').write('/* Portrait crops of the project concept sheets. */\nwindow.KarukeraPortraits='+json.dumps(o)+';\n')
