import base64,json,os
o={}
for n in 'grass dirt stone plaster concrete rock planks tin bark blades leaf_green leaf_flame leaf_deep puffs flames cloud frond'.split():o[n]='data:image/webp;base64,'+base64.b64encode(open(f'tx/{n}.webp','rb').read()).decode()
s='/* Painted texture set baked by tools/sculpt/paint.py (original procedural art). */\nwindow.KarukeraTextures={\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v) for k,v in o.items())+'\n};\n'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/textures.js'),'w').write(s);print(len(s)//1024,'KB')
