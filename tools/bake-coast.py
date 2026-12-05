"""coast.png for the TimeMap style of the app (sea shaded near the coast): the land of globe.bin rasterised on a 4096x2048
equirectangular grid, then R = closeness of the coast at sea (1 at the coast, 0 beyond 1.6 degrees), G = closeness of the coast on
land, B = land mask; written at 2048x1024. Run after build-android-assets.mjs: python3 bake-coast.py (needs numpy, scipy, Pillow)."""
import struct, numpy as np, sys
from PIL import Image, ImageDraw
from scipy import ndimage
import os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../android/app/src/main/assets/')
b = open(A + 'globe.bin','rb').read()
nv, ni, ns = struct.unpack_from('<III', b, 4)
pos = np.frombuffer(b, '<f4', nv*3, 16).reshape(-1,3)
off = 16 + nv*12 + nv*2 + (2 if nv % 2 else 0)
idx = np.frombuffer(b, '<u4', ni, off).reshape(-1,3)
W, H = 4096, 2048
lon = np.degrees(np.arctan2(pos[:,0], pos[:,2])); lat = np.degrees(np.arcsin(np.clip(pos[:,1],-1,1)))
X = (lon + 180) / 360 * W; Y = (90 - lat) / 180 * H
im = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(im)
for t in idx:
    xs = X[t]; ys = Y[t]
    if xs.max() - xs.min() > W/2:
        xs = np.where(xs < W/2, xs + W, xs)
        dr.polygon(list(zip(xs, ys)), fill=255); dr.polygon(list(zip(xs - W, ys)), fill=255)
    else: dr.polygon(list(zip(xs, ys)), fill=255)
land = np.array(im) > 127
# distances in degrees (plain grid distance; the stretch near the poles does not matter for a soft shading)
ds = ndimage.distance_transform_edt(~land) * (360 / W)   # sea: distance to land
dl = ndimage.distance_transform_edt(land) * (360 / W)    # land: distance to sea
R = ndimage.gaussian_filter(np.clip(1 - ds / 1.6, 0, 1), 2.5)     # 1.6 degrees of sea shading, smoothed
G = ndimage.gaussian_filter(np.clip(1 - dl / 1.5, 0, 1), 2)     # 1.5 degrees of land edge
out = np.dstack([(R**1.8*255).astype(np.uint8), (G**2*255).astype(np.uint8), (land*255).astype(np.uint8)])
img = Image.fromarray(out, 'RGB').resize((2048, 1024), Image.LANCZOS)
img.save(A + 'coast.png', optimize=True)
print('ok', land.mean())
