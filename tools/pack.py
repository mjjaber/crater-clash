import json,os,glob
from PIL import Image,ImageFilter,ImageEnhance
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art'); os.makedirs(OUT,exist_ok=True); M={}
def outline(im,px,col=(12,8,20),a=.9):                       # thin dark contour so sprites read on any background
    al=im.split()[3]; g=al
    for _ in range(px): g=g.filter(ImageFilter.MaxFilter(3))
    g=g.filter(ImageFilter.GaussianBlur(.6)); base=Image.new('RGBA',im.size,col+(0,)); base.putalpha(g.point(lambda v:int(v*a))); base.alpha_composite(im); return base
def punch(im,s=1.08,c=1.06): a=im.split()[3]; r=ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(s)).enhance(c).convert('RGBA'); r.putalpha(a); return r
def save(im,name,q=86): im.save(f'{OUT}/{name}.webp',quality=q,method=5,alpha_quality=90)
def depth(im,i,t):                                   # a touch of lens blur and air keeps the scene behind the fighters
    a=im.split()[3]; bl=(2.2 if i==3 else 1.0)*im.width/1728; rgb=Image.composite(im.convert('RGB'),Image.new('RGB',im.size,(60,60,90)),a.point(lambda v:255 if v>8 else 0)).filter(ImageFilter.GaussianBlur(bl))
    hz=Image.open(f'wr/{i}/sky_{t}.png').convert('RGB').resize((1,1),4).getpixel((0,0)); k=(.40 if t=='n' else .26) if i==3 else .10; rgb=Image.blend(rgb,Image.new('RGB',im.size,hz),k); rgb=ImageEnhance.Color(rgb).enhance(1.12 if i!=3 else .95).convert('RGBA'); rgb.putalpha(a); return rgb
CL={'idle':24,'look':36,'move':10,'fire':8,'hurt':9,'joy':14}
FW,FH=224,196
for i in range(4):
    fr=[f'fr/{i}/{a}_{f:02d}.png' for a,n in CL.items() for f in range(n)]
    if not all(map(os.path.exists,fr)): print('crew',i,'missing',sum(not os.path.exists(f) for f in fr)); 
    sh=Image.new('RGBA',(FW*10,FH*11))
    for k,f in enumerate(fr):
        if os.path.exists(f): sh.paste(punch(outline(Image.open(f).convert('RGBA'),2)).resize((FW,FH),3),((k%10)*FW,(k//10)*FH))
    save(sh,f'crew{i}',84)
def atlas(names,out,scale={},ol=1,W=1536):
    ims=[]
    for n in names:
        p=f'as/{n}.png'
        if not os.path.exists(p): print('missing',n); continue
        im=Image.open(p).convert('RGBA'); 
        if ol: im=outline(im,ol)
        s=scale.get(n[:4],1)
        if s!=1: im=im.resize((round(im.width*s),round(im.height*s)),3)
        ims.append((n,punch(im)))
    ims.sort(key=lambda q:-q[1].height); x=y=h=0; pos=[]
    for n,im in ims:
        if x+im.width>W: x=0; y+=h+2; h=0
        pos.append((n,im,x,y)); x+=im.width+2; h=max(h,im.height)
    a=Image.new('RGBA',(W,y+h))
    for n,im,x,y in pos: a.paste(im,(x,y)); M[n]=[out,x,y,im.width,im.height]
    save(a,out)
AM='ram spine goo tad banana nana bouncer mole cluster bomblet breaker swarm sting brood0 brood1 brood2 brood3 meteor tele glove flare'.split()
atlas([f'am_{a}' for a in AM]+[f'gun{i}' for i in range(4)]+['crate0','crate1','crate2','chute','mega']+[f'boar{i}' for i in range(6)]+[f'bust{i}' for i in range(4)]+[f'bird{i}' for i in range(8)],'kit',{'bust':.8,'mega':.72,'gun0':.7,'gun1':.7,'gun2':.7,'gun3':.7})
for i in range(8):
    atlas([f'trim{i}_{k}' for k in range(4)]+[f'prop{i}_{k}' for k in range(3)],f'land{i}',ol=0,W=900); im=Image.open(f'as/tile{i}.png').convert('RGB'); punch(im.convert('RGBA'),1.08,1.04).convert('RGB').resize((512,512),3).save(f'{OUT}/tile{i}.webp',quality=84,method=5)
for b in('fire','ice','acid','volt','void'):
    for pre,n,c,w,h,o in(('bm_',14,7,224,224,'boom'),('dr_',12,4,440,330,'dragon')):
        fs=[f'as/{pre}{b}{f:02d}.png' for f in range(n)]
        if not all(map(os.path.exists,fs)): print('missing',o,b); continue
        sh=Image.new('RGBA',(w*c,h*((n+c-1)//c)))
        for k,f in enumerate(fs): im=Image.open(f).convert('RGBA'); im=im if im.size==(w,h) else im.resize((w,h)); sh.paste(outline(im,1) if pre=='dr_' else im,((k%c)*w,(k//c)*h))
        save(sh,f'{o}_{b}',82)
for n in 'wind needle fire0 fire1 fire2 fire3 key panel deck'.split()+[f'cloud{k}{t}' for k in range(3) for t in 'dn']:
    if os.path.exists(f'as/{n}.png'): save(Image.open(f'as/{n}.png').convert('RGBA'),n,88)
P={}
for i in range(8):
    for t in 'dn':
        if os.path.exists(f'wr/{i}/sky_{t}.png'): Image.open(f'wr/{i}/sky_{t}.png').convert('RGB').save(f'{OUT}/sky{i}{t}.webp',quality=82,method=5)
        if os.path.exists(f'wr/{i}/scene_{t}.png'): save(depth(Image.open(f'wr/{i}/scene_{t}.png').convert('RGBA'),i,t),f'scene{i}{t}',82)
    if os.path.exists(f'wr/{i}/parts.json'):
        m=json.load(open(f'wr/{i}/parts.json')); P[i]=[]
        for n,p in m.items():
            if not os.path.exists(f'wr/{i}/{n}_n.png'): print('part',i,n); 
            for t in 'dn':
                if os.path.exists(f'wr/{i}/{n}_{t}.png'): save(punch(Image.open(f'wr/{i}/{n}_{t}.png').convert('RGBA'),1.12,1.05),f'p{i}_{n}{t}',84)
            P[i].append(dict(n=n,**{k:(round(v,4) if isinstance(v,float) else v) for k,v in p.items() if k!='z'}))
json.dump(dict(at=M,parts=P),open('meta.json','w'),separators=(',',':'))
print(sum(os.path.getsize(f) for f in glob.glob(OUT+'/*'))//1024,'KB',len(glob.glob(OUT+'/*')))
for i in range(8):
    if os.path.exists(f'wr/{i}/scene_n.png'):
        a=Image.open(f'wr/{i}/sky_n.png').convert('RGBA').resize((640,312)); a.alpha_composite(Image.open(f'wr/{i}/scene_n.png').convert('RGBA').resize((640,312),3)); a.convert('RGB').resize((320,156),3).save(f'{OUT}/thumb{i}.webp',quality=82)
