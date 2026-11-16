import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D="/home/claude/work/data"
o=np.asarray(Image.open(f"{D}/ortho_5600.png").convert("RGB").reduce(4)).astype("float32")/255  # 1400^2, 1 m
r,g,b=o[...,0],o[...,1],o[...,2]; lum=o.mean(-1)
dem=np.load(f"{D}/dem_0.5.npy"); dsm=np.load(f"{D}/dsm_0.5.npy")
nd=(dsm-dem)[::2,::2]; nd=ndi.uniform_filter(nd,3)
forest=ndi.binary_closing(nd>2.0,iterations=2)
exg=ndi.uniform_filter(2*g-r-b,3)
grass=(exg>0.08)&~forest
stub=(r>0.9*g)&(lum>0.36)&(exg<0.09)&~forest
plow=(lum<0.30)&(exg<0.07)&~ndi.binary_dilation(forest,iterations=7)&~stub
road=((np.abs(r-g)<0.05)&(np.abs(g-b)<0.06)&(lum>0.28))&~forest
cl=np.zeros((1400,1400,4),np.float32)
cl[...,0]=grass; cl[...,1]=stub; cl[...,2]=plow; cl[...,3]=forest
cl=ndi.gaussian_filter(cl,(1.2,1.2,0))
u8=(np.clip(cl,0,1)*255).astype("uint8")
Image.fromarray(u8[...,:3],"RGB").resize((2048,2048),Image.BILINEAR).save(f"{D}/landcover_gsp_2048.png")
w=Image.fromarray(u8[...,3],"L").resize((2048,2048),Image.BILINEAR); Image.merge("RGB",(w,w,w)).save(f"{D}/landcover_wald_2048.png")
for n,m in (("gras",grass),("stoppel",stub),("acker",plow),("wald",forest),("weg/grau",road)): print(n,round(m.mean()*100,1),"%")
prev=np.zeros((1400,1400,3),np.uint8); prev[grass]=(80,200,80); prev[stub]=(230,210,120); prev[plow]=(120,70,40); prev[forest]=(20,80,30); prev[road&~forest]=(150,150,150)
Image.fromarray(prev).resize((800,800)).save(f"{D}/landcover_preview.png")
