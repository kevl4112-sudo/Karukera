"""python3 pack.py <effects folder> <voices folder> <music folder> <version>   joins everything into a few mp3 files under dist/sound and writes dist/sound/map.js, which says where each sound starts."""
import sys,os,json,glob,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/sound');GAP=.09
def mp3(x,sr,path,rate): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac',str(1 if x.ndim==1 else x.shape[1]),'-i','-','-c:a','libmp3lame','-b:a',rate,'-map_metadata','-1','-id3v2_version','0',path],input=x.astype('<f4').tobytes(),check=True)
def strip(files): # clips one after another with a breath between them
    out=[np.zeros(int(.05*44100))];at={};t=len(out[0]);sr=None
    for n,f in files:
        x,s=sf.read(f);sr=sr or s;assert s==sr
        if t and len(out)==1: out=[np.zeros(int(.05*sr))];t=len(out[0])
        at[n]=[round(t/sr,3),round(len(x)/sr,3)];g=np.zeros(int(GAP*sr));out+=[x,g];t+=len(x)+len(g)
    return np.concatenate(out),sr,at
def loop(x,sr): # the seam is hidden inside: a loop of the exact length fits anywhere
    a=int(.25*sr);return np.concatenate([x[-a:],x,x[:a]])
if __name__=='__main__':
    fx,vo,mu,ver=sys.argv[1:5];os.makedirs(D,exist_ok=True);M=dict(v=int(ver),fx={},loops={},vox={},packs=[])
    L=json.load(open(fx+'/levels.json'));names=[n for n in L if not n.startswith('air_')];x,sr,at=strip([(n,f'{fx}/{n}.wav') for n in names]);jobs=[(x,sr,D+'/effets.mp3','96k')]
    for n in names: M['fx'][n]=at[n]+[round(L[n],2)]
    for f in sorted(glob.glob(fx+'/air_*.wav')):
        n=os.path.basename(f)[:-4];y,s=sf.read(f);M['loops'][n]=[f'{n}.mp3',.25,round(len(y)/s,5),L[n]];jobs.append((loop(y,s),s,f'{D}/{n}.mp3','48k'))
    for n in ('menu','fight','heat'): y,s=sf.read(f'{mu}/{n}.wav');M['loops'][n]=[f'{n}.mp3',.25,round(len(y)/s,5),1];jobs.append((loop(y,s),s,f'{D}/{n}.mp3','112k'))
    ids=[*json.load(open(vo+'/names.json')),'ring'];tmp=[]
    for i in ids: fs=sorted(glob.glob(f'{vo}/{i}_*.wav'));y,s,at=strip([(os.path.basename(f)[len(i)+1:-4],f) for f in fs]);M['vox'][i]=[0,0,0,at];tmp.append((y,s,f'{vo}/{i}.mp3','56k'))
    with ThreadPoolExecutor(4) as p: list(p.map(lambda j:mp3(*j),jobs+tmp))
    for k in range(0,len(ids),5): # five fighters share a file; each keeps its own slice of bytes
        b=b''
        for i in ids[k:k+5]: d=open(f'{vo}/{i}.mp3','rb').read();M['vox'][i][:3]=[k//5,len(b),len(b)+len(d)];b+=d
        M['packs'].append(f'voix{k//5}.mp3');open(f'{D}/voix{k//5}.mp3','wb').write(b)
    open(D+'/map.js','w').write('/* Where every sound starts inside the packed files; written by tools/sound/pack.py. */\nwindow.KarukeraSoundMap='+json.dumps(M,separators=(',',':'))+';\n')
    for f in sorted(os.listdir(D)): print(f,os.path.getsize(f'{D}/{f}')//1024,'KB',end=' | ')
