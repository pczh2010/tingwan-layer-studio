from PIL import Image, ImageFilter, ImageDraw
import numpy as np, os, json
PARTS=os.path.expanduser('~/workspace/your_files/langcore-snowyowl-trial/parts')
EXP=os.path.expanduser('~/workspace/tingwan-snowyowl-unified/表情-1600画布')
OUT=os.path.expanduser('~/workspace/your_files/snowyowl-live2d-psd')
DX=333  # center character
def load(name):
    im=Image.open(os.path.join(PARTS,name)).convert('RGBA')
    c=Image.new('RGBA',(1600,1600)); c.paste(im,(DX,0)); return c
def load_exp(prefix,dx,dy):
    f=[x for x in os.listdir(EXP) if x.startswith(prefix)][0]
    im=Image.open(os.path.join(EXP,f)).convert('RGBA')
    c=Image.new('RGBA',(1600,1600)); c.paste(im,(dx+DX,dy)); return c
def mask_ellipse(box,feather=6):
    m=Image.new('L',(1600,1600),0); ImageDraw.Draw(m).ellipse(box,fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))
def apply_mask(im,mask):
    a=np.array(im).astype(float); m=np.array(mask).astype(float)/255
    a[...,3]*=m; return Image.fromarray(a.astype(np.uint8))
def split_eye(name):
    im=np.array(load(name)).astype(int)
    r,g,b,a=im[...,0],im[...,1],im[...,2],im[...,3]
    mx=im[...,:3].max(2); mn=im[...,:3].min(2); sat=mx-mn
    iris=(a>30)&(r>90)&(r>g+25)&(sat>60)          # amber/brown iris
    white=(a>30)&(mn>185)&(sat<55)                 # eyewhite+highlight
    rest=(a>30)&~iris&~white                        # lash/outline/shadow
    out={}
    for k,m in [('iris',iris),('eyewhite',white),('eyelash',rest)]:
        layer=im.copy(); layer[...,3]=np.where(m,layer[...,3],0)
        out[k]=Image.fromarray(layer.astype(np.uint8))
    return out
layers=[]  # (group,name,image,visible)
def add(g,n,im,vis=True): layers.append((g,n,im,vis))
# 01 back
add('01_Back_Hair_and_Tail','tail_wing_back',load('tail_wing_back.png'))
add('01_Back_Hair_and_Tail','head_back_base',load('head_full.png'))  # full head as occlusion base
# 02 lower body
add('02_Lower_Body','body_base',load('body.png'))
add('02_Lower_Body','socks',load('socks.png'),False)
add('02_Lower_Body','shoes',load('shoes.png'),False)
add('02_Lower_Body','shorts',load('shorts.png'),False)
# 03 upper body
add('03_Upper_Body','dress',load('dress.png'),False)
add('03_Upper_Body','coat',load('coat.png'),False)
add('03_Upper_Body','paw_gloves',load('paw_gloves.png'),False)
# 04 head and face
add('04_Head_and_Face','face_base',load('face.png'))
for side in ['L','R']:
    sp=split_eye(f'eye_{side}.png')
    add('04_Head_and_Face',f'eyewhite_{side}',sp['eyewhite'])
    add('04_Head_and_Face',f'iris_{side}',sp['iris'])
    add('04_Head_and_Face',f'eyelash_{side}',sp['eyelash'])
add('04_Head_and_Face','mouth_closed',load('mouth.png'))
# mouth_open from expression 04 aligned, ellipse around mouth (orig coords +DX)
exp4=load_exp('04',-323,-127)
add('04_Head_and_Face','mouth_open',apply_mask(exp4,mask_ellipse((380+DX,565,505+DX,670),5)),False)
# eye closed from expression 03
exp3=load_exp('03',-305,-127)
for side,box in [('L',(235+DX,470,425+DX,585)),('R',(445+DX,460,635+DX,575))]:
    add('04_Head_and_Face',f'eye_closed_{side}',apply_mask(exp3,mask_ellipse(box,5)),False)
# 05 front hair and accessories
add('05_Front_Hair_and_Accessories','front_bangs',load('hair_front_bangs.png'))
add('05_Front_Hair_and_Accessories','ahoge_and_feather_ears',load('hair_ahoge_ears.png'))
add('05_Front_Hair_and_Accessories','blue_strand',load('hair_blue_strand.png'))
add('05_Front_Hair_and_Accessories','glasses_on_forehead',load('glasses.png'),False)
add('05_Front_Hair_and_Accessories','hairpin_infinity',load('hairpin_infinity.png'),False)
# save layer pngs + recomposite visible
comp=Image.new('RGBA',(1600,1600))
manifest=[]
for g,n,im,vis in layers:
    im.save(os.path.join(OUT,'layers',f'{g}__{n}.png'))
    if vis: comp.alpha_composite(im)
    manifest.append({'group':g,'name':n,'visible':vis,'bbox':im.getchannel('A').getbbox()})
comp.save(os.path.join(OUT,'recomposite.png'))
master=Image.new('RGBA',(1600,1600)); master.paste(Image.open(os.path.join(PARTS,'master_rgba.png')).convert('RGBA'),(DX,0))
master.save(os.path.join(OUT,'master-centered.png'))
m=np.array(master).astype(int); c=np.array(comp).astype(int)
mask=(m[...,3]>10)|(c[...,3]>10)
diff=np.abs(m[...,:3]-c[...,:3])[mask].mean()
print('layers',len(layers),'recomposite meanabsdiff',round(float(diff),3))
json.dump(manifest,open(os.path.join(OUT,'manifest.json'),'w'),ensure_ascii=False,indent=1)
# PSD
from psd_tools import PSDImage
from psd_tools.api.layers import PixelLayer, Group
psd=PSDImage.new('RGBA',(1600,1600))
groups={}
for g,n,im,vis in layers:
    if g not in groups:
        grp=Group.new(psd,name=g); groups[g]=grp
    layer=PixelLayer.frompil(im,psd,name=n)
    layer.visible=vis
    groups[g].append(layer)
psd.save(os.path.join(OUT,'tingwan-snowyowl-live2d.psd'))
print('psd saved',os.path.getsize(os.path.join(OUT,'tingwan-snowyowl-live2d.psd')))
