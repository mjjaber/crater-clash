# heroes, logo and ledge for the title screen
from PIL import Image
import os,sys
A=sys.argv[1]; s=760/144
P=[int(x) for x in sys.argv[2:]]
for i in [p for p in P if p<4]:
    g=Image.open(f'mn/gun{i}.png').convert('RGBA').resize((int(48*s),int(48*s*397/560)),Image.LANCZOS)
    fr=[]
    for f in range(16):
        k=f
        while not os.path.exists(f'mn/h{i}_{k:02d}.png'): k-=1
        im=Image.open(f'mn/h{i}_{k:02d}.png').convert('RGBA'); L=Image.new('RGBA',im.size); px,py=380,665-40*s
        L.paste(g,(int(px-5*s),int(py-17*s))); L=L.rotate(28.6,Image.BICUBIC,center=(px,py)); im.alpha_composite(L); fr.append(im)
    # same frame box for everyone, feet on the bottom edge
    x0,x1=min(f.getbbox()[0] for f in fr),max(f.getbbox()[2] for f in fr); y0,y1=min(f.getbbox()[1] for f in fr),max(f.getbbox()[3] for f in fr); print(i,x0,y0,x1,y1)
    c=(x0+x1)//2; hw=max(c-x0,x1-c,300); bx=(c-hw,max(0,y1-600),c+hw,y1); w,h=int((bx[2]-bx[0])*.9),int((bx[3]-bx[1])*.9)
    S=Image.new('RGBA',(w*4,h*4))
    for n,f in enumerate(fr): S.paste(f.crop(bx).resize((w,h),Image.LANCZOS),(n%4*w,n//4*h))
    S.save(f'{A}/hero{i}.webp',quality=80,method=3); print(w,h,os.path.getsize(f'{A}/hero{i}.webp')//1024,'KB')
if 4 not in P: sys.exit()
im=Image.open('mn/logo.png').convert('RGBA'); im=im.crop(im.getbbox()); im.save(f'{A}/logo.webp',quality=88,method=3); print(im.size)
im=Image.open('mn/ledge.png').convert('RGBA'); im.save(f'{A}/ledge.webp',quality=80,method=3)
