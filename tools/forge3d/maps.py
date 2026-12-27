"""python3 maps.py <dir with the pictures from maps.js>   writes dist/art/maps/<arena>.webp (menu) and <arena>_t.webp (button)"""
import sys,os,glob,cv2,numpy as np
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/maps/')
for f in sorted(glob.glob(sys.argv[1]+'/*.png')):
    n=os.path.basename(f)[:-4];i=cv2.imread(f);cv2.imwrite(O+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,80]);t=cv2.resize(i[60:840,107:1493],(480,270),interpolation=cv2.INTER_AREA).astype(np.float32)/255;l=t.mean(2,keepdims=True);t=np.clip(l+(t-l)*1.14,0,1);t=t+(t*t*(3-2*t)-t)*.35;cv2.imwrite(O+n+'_t.webp',(t*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82]);print(n,os.path.getsize(O+n+'.webp'),os.path.getsize(O+n+'_t.webp'))
