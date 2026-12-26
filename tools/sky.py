import numpy as np
from PIL import Image
W,H=1280,624; rs=np.random.default_rng(3)
def hx(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
def fbm(w,h,fx,fy,oct=6,seed=0):
    r=np.random.default_rng(seed); o=np.zeros((h,w)); a=1;t=0
    for k in range(oct):
        gx,gy=int(fx*2**k)+2,int(fy*2**k)+2; g=r.random((gy,gx)).astype('f4'); o+=a*np.asarray(Image.fromarray(g).resize((w,h),3)); t+=a; a*=.5
    return o/t
Y,X=np.mgrid[0:H,0:W]; y=Y/H; x=X/W
DAY=[('#3f9fd8','#9fe0e0','#fff0c4',(.24,.30)),('#4a5a9c','#9ab088','#e8f0a0',(.70,.28)),('#3f86dc','#a4d4f8','#fff0e4',(.2,.32)),('#7a5ad8','#f08ac0','#ffd09a',(.74,.5)),('#a84a5c','#f08a50','#ffd884',(.24,.42)),('#30289a','#7a5ad0','#f0a0e0',(.16,.3)),('#c87a78','#f4b878','#fff0b8',(.68,.34)),('#e0788c','#ffb088','#ffeab0',(.72,.42))]
NGT=[('#081634','#1c4470','#3f8a94',(.70,.24)),('#0e0830','#38206a','#4f7a5a',(.22,.22)),('#060f38','#1a3f8c','#4f9ac8',(.80,.24)),('#0c0630','#3a1478','#c0328c',(.22,.22)),('#180618','#5a1a3a','#c84a28',(.74,.24)),('#05041e','#241a66','#7a3aa8',(.14,.24)),('#100a26','#3c2450','#a05a48',(.20,.24)),('#160824','#54184c','#c0484c',(.24,.24))]
for i in range(8):
    for n,(c0,c1,c2,(sx,sy)) in (('d',DAY[i]),('n',NGT[i])):
        k=np.clip(y/.78,0,1)[...,None]; im=np.where(k<.55,hx(c0)+(hx(c1)-hx(c0))*(k/.55),hx(c1)+(hx(c2)-hx(c1))*((k-.55)/.45))
        d=np.hypot((x-sx)*2.05,y-sy); f=fbm(W,H,3,9,6,i+5); f2=fbm(W,H,5,14,5,i+40); w=np.clip((f-.50)*5,0,1)*np.clip(1.15-y*1.1,0,1)*(.4+.6*f2)
        if n=='d': im+= (255-im)*(np.exp(-d*3.2)*.75)[...,None]; im+=(255-im)*np.clip((.055-d)*90,0,1)[...,None]; im+=(np.array([255,250,240])-im)*(w*.6)[...,None]
        else:
            neb=np.clip((fbm(W,H,2,3,6,i+80)-.5)*4,0,1); im+=(hx(c2)*1.1-im)*(neb*.35*np.clip(1-y,0,1))[...,None]
            st=np.zeros((H,W)); r=np.random.default_rng(i)
            for q in range(420): a,b=int(r.random()*W),int(r.random()**1.4*H*.7); v=r.random()**3; st[b,a]=max(st[b,a],.35+.65*v); 
            for q in range(26): a,b=int(4+r.random()*(W-8)),int(4+r.random()*H*.5); st[b,a-2:a+3]=np.maximum(st[b,a-2:a+3],[.2,.55,1,.55,.2]); st[b-2:b+3,a]=np.maximum(st[b-2:b+3,a],[.2,.55,1,.55,.2])
            im+=(255-im)*st[...,None]; im+=(hx(c2)+60-im)*(w*.22)[...,None]
            mc=hx(['#e8fff0','#e4ffb0','#f0f8ff','#ffd0f4','#ff7a4a','#d8c8ff','#ffe0a8','#ff5a4a'][i]); R=[.10,.09,.10,.10,.115,.05,.10,.13][i]; im+=(mc-im)*(np.exp(-np.clip(d-R,0,9)*7)*.42)[...,None]; di=np.clip((R-d)*220,0,1); cr=fbm(W,H,34,17,4,i+9); sh=np.clip(1.0-.45*np.clip((cr-.48)*5,0,1)-.5*np.clip(((x-sx)*2.05*.7+(y-sy)*.7)/R,0,1),0,1); im+=(mc*sh[...,None]-im)*di[...,None]
        im+=rs.normal(0,1.2,(H,W,1)); Image.fromarray(np.clip(im,0,255).astype('u1')).save(f'wr/{i}/sky_{n}.png')
