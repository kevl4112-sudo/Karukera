"""Small sound workshop shared by sfx.py and music.py: noise that moves, struck bodies, bubbles, sparks, and one-shots of the FluidR3 GM bank (MIT)."""
import numpy as np,scipy.signal as sg,subprocess,struct,os,tempfile,hashlib
SR=44100;R=np.random.RandomState(7)
BANK=os.environ.get('SOUNDFONT','/usr/share/sounds/sf2/FluidR3_GM.sf2')
def T(d): return np.arange(int(d*SR))/SR
def nz(d): return R.randn(int(d*SR))
def pad(x,n): return np.concatenate([x,np.zeros(max(0,n-len(x)))])[:n]
def mix(*L):
    """(sound, start in seconds, level) ..."""
    n=max(int(t*SR)+len(x) for x,t,g in L);o=np.zeros(n)
    for x,t,g in L: i=int(t*SR);o[i:i+len(x)]+=x*g
    return o
def bp(x,lo,hi,o=2): return sg.sosfilt(sg.butter(o,[lo/(SR/2),min(.99,hi/(SR/2))],'band',output='sos'),x)
def lp(x,f,o=2): return sg.sosfilt(sg.butter(o,min(.99,f/(SR/2)),'low',output='sos'),x)
def hp(x,f,o=2): return sg.sosfilt(sg.butter(o,f/(SR/2),'high',output='sos'),x)
def dec(d,k,a=.002): t=T(d);return np.exp(-t/k)*np.minimum(1,t/a)
def bell(d,at=.5,w=.2,skew=1.): t=T(d)/d;return np.exp(-np.abs((t-at)/w/np.where(t<at,1,skew))**2)
def curve(d,*p): t=T(d)/d;return np.exp(np.interp(t,[q[0] for q in p],[np.log(q[1]) for q in p]))
def tone(f,d=None,ph=0.):
    f=np.broadcast_to(f,(int(d*SR),)) if np.ndim(f)==0 else f;return np.sin(2*np.pi*np.cumsum(f)/SR+ph)
def drive(x,k): return np.tanh(x*k)/np.tanh(k)
def norm(x,p=.92): return x/(np.abs(x).max()+1e-9)*p
def moving(d,fc,oct,x=None,slope=0.):
    """noise whose colour follows fc(t); oct is the half width in octaves"""
    x=nz(d) if x is None else x;n=len(x);W=1024;H=256;f,t,Z=sg.stft(x,SR,nperseg=W,noverlap=W-H);c=np.interp(t*SR,np.arange(n),fc);w=np.interp(t*SR,np.arange(n),oct) if np.ndim(oct) else np.full(len(t),oct);l=np.log2(np.maximum(f,20))[:,None];g=np.exp(-.5*((l-np.log2(c)[None])/w[None])**2)*2**(slope*(l-np.log2(c)[None]));_,y=sg.istft(Z*g,SR,nperseg=W,noverlap=W-H);return pad(y,n)
def struck(base,ratios,decays,amps,d,jit=.0):
    t=T(d);o=np.zeros(len(t))
    for r,k,a in zip(ratios,decays,amps): o+=a*np.exp(-t/k)*np.sin(2*np.pi*base*r*(1+jit*R.randn())*t+R.rand()*6.28)
    return o*np.minimum(1,t/.0008)
def bubbles(d,n,lo=300,hi=2600,up=.55,env=None):
    o=np.zeros(int(d*SR))
    for _ in range(n):
        f=lo*(hi/lo)**R.rand();k=.012+9./f;L=min(int(k*6*SR),len(o)-1);s=int(R.rand()**1.3*(len(o)-L));t=np.arange(L)/SR;a=(.4+.6*R.rand())*(500/f)**.35
        if env is not None: a*=env[s]
        o[s:s+L]+=a*np.exp(-t/k)*np.sin(2*np.pi*f*(t+up*t*t/k/8))
    return o
def grains(d,n,lo,hi,k=.006,env=None):
    """crackle: many tiny bursts"""
    o=np.zeros(int(d*SR));L=int(k*7*SR);t=np.arange(L)/SR
    for _ in range(n):
        s=int(R.rand()*(len(o)-L));kk=k*(.3+1.4*R.rand());f=lo*(hi/lo)**R.rand();o[s:s+L]+=(R.rand()**2+.08)*(env[s] if env is not None else 1)*np.exp(-t/kk)*np.sin(2*np.pi*f*t+R.rand()*6.28)*(1+.6*R.randn(L))
    return o
def room(x,d=.5,mix_=.25,dark=3500,pre=.012,tail=True):
    n=int(d*SR);ir=lp(R.randn(n)*np.exp(-np.arange(n)/SR/(d/5)),dark);ir/=np.sqrt((ir**2).sum());y=sg.fftconvolve(np.concatenate([np.zeros(int(pre*SR)),x]),ir);y=y if tail else y[:len(x)];o=np.zeros(max(len(x),len(y)));o[:len(x)]+=x;o[:len(y)]+=y*mix_;return o
def cut(x,fade=.03,thr=.004):
    e=np.where(np.abs(x)>thr*np.abs(x).max())[0];x=x[:e[-1]+1].copy();n=min(int(fade*SR),len(x)//2);x[-n:]*=np.linspace(1,0,n)**1.5;return x
# ---- a tiny MIDI writer and FluidSynth
def vlq(n):
    o=[n&127];n>>=7
    while n: o.append(n&127|128);n>>=7
    return bytes(o[::-1])
def midi(events,bpm,path):
    """events: (beat, channel, kind, a, b): kind 'on','off','prog','cc','bend'"""
    TPQ=480;ev=sorted(events,key=lambda e:(e[0],{'prog':0,'cc':1,'bend':1,'off':2,'on':3}[e[2]]));b=b'\0\xff\x51\x03'+struct.pack('>I',int(6e7/bpm))[1:];last=0
    for t,c,k,x,y in ev:
        q=int(round(t*TPQ));b+=vlq(q-last);last=q;x=int(x)
        b+={'on':lambda:bytes([0x90|c,x,int(y)]),'off':lambda:bytes([0x80|c,x,0]),'prog':lambda:bytes([0xC0|c,x]),'cc':lambda:bytes([0xB0|c,x,int(y)]),'bend':lambda:bytes([0xE0|c,x&127,x>>7])}[k]()
    b+=b'\0\xff\x2f\0';open(path,'wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,TPQ)+b'MTrk'+struct.pack('>I',len(b))+b)
def render(events,bpm,d,reverb=True,gain=.5):
    """stereo float array of d seconds"""
    p=tempfile.mkdtemp();midi(events,bpm,p+'/a.mid');subprocess.run(['fluidsynth','-ni','-q','-g',str(gain),'-r',str(SR),'-R','1' if reverb else '0','-C','0','-o','synth.polyphony=512','-O','float','-T','raw','-F',p+'/a.raw',BANK,p+'/a.mid'],check=True,capture_output=True);x=np.fromfile(p+'/a.raw','<f4').reshape(-1,2).astype(float);n=int(d*SR);o=np.zeros((n,2));o[:min(n,len(x))]=x[:n];return o
_c={}
def one(prog,note,d,vel=120,drum=False,rev=False,hold=None):
    """one note of the bank, mono"""
    k=(prog,note,d,vel,drum,rev,hold)
    if k not in _c: ch=9 if drum else 0;x=render([(0,ch,'prog',prog,0),(0,ch,'on',note,vel),((hold or d)*2,ch,'off',note,0)],120,d,rev);x=x.mean(1);i=np.where(np.abs(x)>.04*np.abs(x).max())[0][0];x=x[max(0,i-60):];x[:40]*=np.linspace(0,1,min(40,len(x)));_c[k]=norm(x,1.)
    return _c[k].copy()

_A=None
def weigh(x):
    """how loud the ear finds it: A-weighted level of the loudest 60 ms"""
    n=len(x);f=np.fft.rfftfreq(max(n,4096),1/SR);f2=f*f;a=(12194**2*f2*f2)/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2)+1e-9)*1.2589;y=np.fft.irfft(np.fft.rfft(x,max(n,4096))*a,max(n,4096));w=int(.06*SR);p=np.convolve(y*y,np.ones(w)/w,'same');return float(np.sqrt(p.max())+1e-9)
def shelf(x,f,db,high=True):
    """gentle tilt above (or below) f"""
    a=hp(x,f,1) if high else lp(x,f,1);return x+a*(10**(db/20)-1)
def master(x,want=.26):
    """small speakers must carry the blow: less rumble, more middle, then equal loudness under a soft ceiling"""
    x=hp(x,42);x=shelf(x,120,-5,False);x=shelf(x,1500,3.5);x=norm(x,1.)
    for _ in range(4): x=np.tanh(x*np.clip(want/weigh(x),.05,4)*1.0)
    return x*min(1.,.95/np.abs(x).max())
