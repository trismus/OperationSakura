import numpy as np
from scipy import ndimage as ndi
from PIL import Image
D="/home/claude/work/data"; ZB=500.0
dem=np.load(f"{D}/dem_0.5.npy"); dsm=np.load(f"{D}/dsm_0.5.npy")
ortho=np.asarray(Image.open(f"{D}/ortho_5600.png").convert("RGB").reduce(2)).astype("float32")
ndsm=np.clip(dsm-dem,0,60); gy,gx=np.gradient(dsm,0.5); rough=ndi.uniform_filter(np.hypot(gx,gy),5)
exg=ndi.uniform_filter(2*ortho[...,1]-ortho[...,0]-ortho[...,2],5)
bld=(ndsm>2.5)&(rough<1.0)&(exg<18); bld=ndi.binary_opening(bld,iterations=2)
lab,n=ndi.label(bld); sz=ndi.sum(bld,lab,range(1,n+1)); bld=np.isin(lab,np.where(sz>=100)[0]+1)
veg=(ndsm>2.0)&~ndi.binary_dilation(bld,iterations=2)
sm=ndi.gaussian_filter(np.where(veg,ndsm,0),1.3)
mx=(sm==ndi.maximum_filter(sm,size=5))&(sm>2.5)&veg; ti,tj=np.nonzero(mx)
rows=[]
for i,j in zip(ti,tj):
    c=ortho[max(i-2,0):i+3,max(j-2,0):j+3].reshape(-1,3).mean(0)/255.0
    h=float(ndsm[i,j]); lum=c.mean(); con=(lum<0.27) or (h>22 and lum<0.31)
    col=np.clip(c**2.2*np.array([0.50,0.62,0.45])*1.6,0,1)
    rows.append((j*0.5-700,700-i*0.5,dem[i,j]-ZB,h,1.0 if con else 0.0,*col))
a=np.array(rows,dtype=np.float32); np.save("/home/claude/work/data/baumpositionen.npy",a); print(a.shape,a[:,4].mean(),a[:,3].min(),a[:,3].max())
