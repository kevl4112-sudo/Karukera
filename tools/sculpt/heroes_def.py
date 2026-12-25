import numpy as np
def gauss(e,x,y,r,ry=None):return np.exp(-(((e['xx']-x)/r)**2+((e['yy']-y)/(ry or r))**2))
def foot(e,s,ground,ankle):
    """toes reach forward: the drawing's foot is a slope running from the ankle down to the sole"""
    t=np.clip((e['yy']-ankle)/(ground-ankle),0,1);return t
def ramp(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def arms(e,cutA,cutB):
    M,J=e['M'],e['J'];out={}
    for s,ln in(('A',cutA),('B',cutB)):
        import cv2
        c=M.astype(np.uint8).copy();cv2.polylines(c,[np.array(ln,np.int32)],False,0,4);out[s]=e['comp'](c>0,tuple(J['elbow'+s]))
    return out
def limbs(e,ar,kf=.85,kb=.85,zc=0.):
    r=[]
    for s in 'AB':
        J=e['J'];m=ar[s]|(e['cap'](J['shoulder'+s],np.array(J['shoulder'+s])*.8+np.array(J['elbow'+s])*.2,D_SH,D_SH-4)&e['M'])
        w=np.hypot(e['xx']-J['knuck'+s][0],e['yy']-J['knuck'+s][1])
        k=1-.25*np.exp(-(w/45)**2)
        r.append(dict(name='arm'+s,mask=m,kf=kf*k,kb=kb*k,zc=zc))
    return r
D_SH=30
D_HEM=0
def legparts(e,la,lb,ankle,ground,thigh=(46,40),k=1.):
    r=[];J=e['J']
    for s,m in(('A',la),('B',lb)):
        m=(m&e['M'])|e['cap'](J['hip'+s],np.array(J['hip'+s])*.35+np.array(J['knee'+s])*.65,*thigh)
        t=np.clip((e['yy']-ankle)/(ground-ankle),0,1.05)
        kk=k*(1-.35*(1-ramp(D_HEM-90,D_HEM,e['yy']))) if D_HEM else k
        r.append(dict(name='leg'+s,mask=m,kf=kk,kb=kk,zc=.0+.035*t,addf=.15*t**1.1,addb=.03*np.sin(np.pi*np.clip(t,0,1))))
    return r
def headadd(e,fx,fy,r):
    """nose ridge, brow and chin relief on top of the inflated head"""
    n=gauss(e,fx,fy+r*.20,r*.16,r*.30)*.020+gauss(e,fx,fy+r*.38,r*.17,r*.12)*.012
    c=gauss(e,fx,fy+r*1.0,r*.35,r*.25)*.012;ch=(gauss(e,fx-r*.62,fy+r*.3,r*.3)+gauss(e,fx+r*.62,fy+r*.3,r*.3))*.006
    s=-(gauss(e,fx-r*.45,fy-r*.05,r*.25,r*.16)+gauss(e,fx+r*.45,fy-r*.05,r*.25,r*.16))*.008
    return n+c+ch+s
def toussaint(e):
    global D_HEM;D_HEM=690
    M,xx,yy,p=e['M'],e['xx'],e['yy'],e['poly'];ar=arms(e,((295,160),(338,182),(312,345)),((506,150),(486,185),(506,345)))
    head=M&p([(320,0),(480,0),(480,120),(446,160),(436,196),(385,196),(366,190),(362,130),(320,140)])
    locs=np.clip((372-xx)/40,0,1)*np.clip((140-yy)/40,0,1)+np.clip((48-yy)/25,0,1)
    body=M&~ar['A']&~ar['B']&(yy>138)&(yy<684)&~(head&(yy<166))
    tab=p([(383,378),(478,378),(482,740),(441,776),(386,742)])&M
    r=[dict(name='torso',mask=body,kf=.66,kb=.60,lim=.33,addf=.03*gauss(e,427,255,75,60)+.02*gauss(e,436,380,30)+.012*gauss(e,395,480,28,70),addb=.03*gauss(e,410,240,80,80))]
    r+=[dict(name='head',mask=head,kf=1.35,kb=1.5,zc=.03-.05*np.clip(locs,0,1),addf=headadd(e,408,102,36)*(xx>370))]
    r+=limbs(e,ar)+legparts(e,(yy>600)&(xx<388)&(xx>240),(yy>600)&(xx>466)&(xx<610),895,985,(52,58))
    r+=[dict(name='tab',mask=tab&(yy>560),kf=.35,kb=.35,zc=.185,group='tab',lim=.03)]
    return r
def leo(e):
    global D_HEM;D_HEM=0
    M,xx,yy,p=e['M'],e['xx'],e['yy'],e['poly'];ar=arms(e,((300,195),(335,215),(322,345)),((505,195),(478,215),(490,345)))
    head=M&p([(300,0),(480,0),(480,165),(440,172),(440,226),(392,226),(384,190),(374,166),(330,140),(300,120)])
    locs=np.clip((75-yy)/30,0,1)*(xx<415)
    body=M&~ar['A']&~ar['B']&(yy>160)&(yy<528)&~(head&(yy<196))&~p([(280,436),(330,436),(322,528),(280,528)])&~p([(500,440),(560,440),(560,620),(486,620)])
    r=[dict(name='torso',mask=body,kf=.64,kb=.60,lim=.24,addf=.012*gauss(e,430,280,60,50),addb=.045*gauss(e,408,205,60,35))]
    r+=[dict(name='head',mask=head,kf=1.35,kb=1.5,zc=.03-.05*locs,addf=headadd(e,415,132,36)*(yy>85))]
    r+=limbs(e,ar)
    r+=legparts(e,(yy>480)&(xx<411)&(xx>225),(yy>480)&(xx>=411)&(xx<585),880,970,(44,42))
    r+=[dict(name='skirt',mask=M&p([(284,436),(345,436),(335,528),(284,528)]),kf=1.,kb=1.,zc=.0),dict(name='skirt',mask=M&p([(455,415),(560,415),(560,620),(480,560)]),kf=1.1,kb=1.6,lim=.17)]
    return r
def yana(e):
    global D_HEM;D_HEM=715
    M,xx,yy,p,L=e['M'],e['xx'],e['yy'],e['poly'],e['L'];ni=e['ni']
    hz=p([(225,190),(330,150),(330,215),(318,230),(306,300),(325,330),(325,425),(225,425)])
    hside=ni.binary_opening(M&hz&(L<62)&(e['a']<137),iterations=1);hside=ni.binary_closing(hside,iterations=4)&M&hz&~p([(240,330),(200,430),(100,430),(228,330)])
    import cv2
    e2=dict(e);e2['M']=M&~hside
    ar=arms(e2,((330,180),(322,210),(318,330)),((430,185),(438,215),(443,288),(455,322),(478,343),(480,378)))
    # the long mane lives behind the body: its outline comes from the back view
    hback=(e['Bw']&(e['LB']<66)&p([(225,60),(345,40),(400,120),(395,250),(375,470),(300,470),(225,430)]))
    hback=ni.binary_opening(ni.binary_closing(hback,iterations=5),iterations=3)&M
    hback=e['comp'](hback|(hside&(xx<330)),(300,250))
    head=M&p([(290,0),(440,0),(440,205),(420,205),(405,185),(394,212),(350,212),(346,185),(325,185),(290,190)])
    body=M&~ar['A']&~ar['B']&~hside&(yy>188)&(yy<716)&(xx>200)&~(head&(yy<200))
    r=[dict(name='torso',mask=body,kf=.68,kb=.58,lim=.33,addf=.035*(gauss(e,345,278,26,24)+gauss(e,402,278,26,24))+.02*gauss(e,403,362,35),addb=.02*gauss(e,440,420,70,160))]
    r+=[dict(name='head',mask=head,kf=1.3,kb=1.5,zc=.03-.05*np.clip((70-yy)/30,0,1),addf=headadd(e,376,140,35)*(yy>85))]
    r+=limbs(e,ar)
    r+=legparts(e,(yy>640)&(xx>241)&(xx<366),(yy>640)&(xx>370)&(xx<476+np.clip(yy-840,0,30)),900,985,(44,44))
    r+=[dict(name='tailA',mask=M&(yy>668)&(xx<246)&(yy<815),kf=.6,kb=.6,zc=-.02,group='tA'),dict(name='tailB',mask=M&(yy>672)&(xx>468)&(yy<805),kf=.6,kb=.6,zc=-.05,group='tB')]
    r+=[dict(name='mane',mask=hback,kf=.55,kb=.95,zc=-.115+.07*np.clip((200-yy)/90,0,1)-.03*ramp(330,480,yy),group='hair',limb=.15)]
    return r
def anselm(e):
    global D_HEM;D_HEM=800
    M,xx,yy,p=e['M'],e['xx'],e['yy'],e['poly'];ni=e['ni'];ar=arms(e,((280,205),(340,205),(322,350)),((490,175),(462,205),(476,350)))
    hback=(e['Bw']&(e['LB']<62)&p([(300,20),(470,20),(478,230),(470,330),(440,450),(330,450),(310,330),(290,200)]))
    hback=ni.binary_opening(ni.binary_closing(hback,iterations=5),iterations=3)
    head=M&p([(300,0),(470,0),(470,160),(446,162),(428,200),(372,200),(362,168),(340,172),(330,205),(290,205),(290,140)])
    hz=M&p([(200,560),(560,560),(600,800),(545,802),(520,760),(420,790),(372,800),(200,800)])
    body=M&~ar['A']&~ar['B']&(yy>168)&(yy<560)&~(head&(yy<188))
    body=body|hz
    r=[dict(name='torso',mask=body,kf=.62,kb=.60,lim=.34,addf=.02*gauss(e,400,260,70,50),addb=.02*gauss(e,400,250,70,70))]
    r+=[dict(name='head',mask=head,kf=1.3,kb=1.5,zc=.03-.05*np.clip((62-yy)/30,0,1),addf=headadd(e,401,128,33)*(yy>90)*(xx>385))]
    r+=limbs(e,ar,.72,.72)
    r+=legparts(e,(yy>770)&(xx<330),(yy>770)&(xx>440)&(xx<560),905,992,(46,44))
    r+=[dict(name='tailB',mask=M&p([(318,745),(400,745),(398,880),(318,812)]),kf=.5,kb=.5,zc=-.16,group='tB')]
    r+=[dict(name='mane',mask=hback&(yy>60),kf=.5,kb=.9,zc=-.10+.05*np.clip((190-yy)/90,0,1),group='hair',limb=.15)]
    return r
def J(**k):return {a:tuple(b) for a,b in k.items()}
H=dict(
 toussaint=dict(cx=410,ground=988,face=(408,102,36),hem=690,parts=toussaint,tris=19000,share=dict(tab=700),
  joints=J(shoulderA=(322,222),elbowA=(222,362),wristA=(146,452),knuckA=(110,502),shoulderB=(496,222),elbowB=(590,362),wristB=(664,452),knuckB=(698,502),hipA=(368,470),kneeA=(305,742),ankleA=(282,905),hipB=(462,470),kneeB=(518,742),ankleB=(530,905),neck=(408,170),waist=(412,385))),
 leo=dict(cx=410,ground=976,face=(415,132,36),hem=600,parts=leo,skirtleg=.8,
  joints=J(shoulderA=(322,245),elbowA=(250,345),wristA=(182,415),knuckA=(142,464),shoulderB=(486,245),elbowB=(560,345),wristB=(628,415),knuckB=(668,464),hipA=(362,475),kneeA=(312,690),ankleA=(278,885),hipB=(455,475),kneeB=(478,690),ankleB=(497,885),neck=(412,196),waist=(408,405)),tris=19000),
 yana=dict(cx=375,ground=982,face=(376,140,35),hem=715,parts=yana,tris=18000,share=dict(tA=300,tB=300,hair=3500),hair=dict(mane=(150,330,'hair0','hair1')),
  joints=J(shoulderA=(302,240),elbowA=(218,365),wristA=(150,432),knuckA=(114,480),shoulderB=(452,240),elbowB=(538,365),wristB=(594,432),knuckB=(630,478),hipA=(336,470),kneeA=(288,725),ankleA=(247,915),hipB=(416,470),kneeB=(430,725),ankleB=(450,915),neck=(371,200),waist=(375,365))),
 anselm=dict(cx=400,ground=992,face=(401,128,33),hem=800,parts=anselm,tris=18000,share=dict(tB=300,hair=3500),hair=dict(mane=(150,330,'hair0','hair1')),sleeve=True,
  joints=J(shoulderA=(318,240),elbowA=(216,368),wristA=(152,424),knuckA=(110,472),shoulderB=(482,240),elbowB=(592,368),wristB=(646,424),knuckB=(682,472),hipA=(360,480),kneeA=(292,740),ankleA=(268,910),hipB=(455,480),kneeB=(472,740),ankleB=(485,910),neck=(402,190),waist=(395,385))))
