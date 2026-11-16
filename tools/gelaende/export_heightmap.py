"""Exportiert das Hoehenmodell als 16-bit PNG (1009 und 2017 px) fuer die Engine."""
import numpy as np
from PIL import Image
D="/home/claude/work/data"; OUT="/home/claude/work/out"
dem=np.load(f"{D}/dem_0.5.npy"); lo,hi=float(dem.min()),float(dem.max())
for n in (1009,2017):
    a=np.asarray(Image.fromarray(dem).resize((n,n),Image.BILINEAR))
    Image.fromarray(((a-lo)/(hi-lo)*65535).astype("uint16")).save(f"{OUT}/heightmap_{n}_16bit.png")
print("0 =",lo,"m, 65535 =",hi,"m")
