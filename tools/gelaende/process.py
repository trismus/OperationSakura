import glob, numpy as np, rasterio, os
from rasterio.merge import merge
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
E0,N0,E1,N1 = 2671800,1242300,2673200,1243700
OUT="/home/claude/work/data"; os.makedirs(OUT,exist_ok=True)
def mosaic(pat):
    srcs=[rasterio.open(f) for f in glob.glob(pat)]
    arr,tr=merge(srcs,bounds=(E0,N0,E1,N1),res=0.5,nodata=-9999)
    return arr[0].astype("float32")
dem=mosaic("/home/claude/work/dl/swissalti3d_*.tif")
dsm=mosaic("/home/claude/work/dl/swisssurface3d-raster_*.tif")
print(dem.shape, dem.min(), dem.max(), (dem<-9000).sum(), (dsm<-9000).sum())
dsm=np.where(dsm<-9000,dem,dsm)
np.save(f"{OUT}/dem_0.5.npy",dem); np.save(f"{OUT}/dsm_0.5.npy",dsm)
# ortho stitch
big=Image.new("RGB",(5600,5600))
for e in (2671800,2672500):
    for n in (1242300,1243000):
        t=Image.open(f"/home/claude/work/ortho/ortho_{e}_{n}.png").convert("RGB")
        x=(e-E0)*4; y=(N1-(n+700))*4
        big.paste(t,(x,y))
big.save(f"{OUT}/ortho_5600.png")
big.resize((2048,2048),Image.LANCZOS).save(f"{OUT}/ortho_2048.jpg",quality=90)
# hillshade preview
d=dem[::2,::2]; gy,gx=np.gradient(d,1.0)
sl=np.pi/2-np.arctan(np.hypot(gx,gy)); asp=np.arctan2(-gx,gy)
az=np.radians(315); alt=np.radians(40)
hs=np.sin(alt)*np.sin(sl)+np.cos(alt)*np.cos(sl)*np.cos(az-asp)
Image.fromarray((np.clip(hs,0,1)*255).astype("uint8")).resize((1000,1000)).save(f"{OUT}/hillshade_preview.png")
print("elev range",dem.min(),dem.max())
