# usage: cutout.py <planche_fond_vert.png> <prefixe>  → <prefixe>1..6.png détourés (grille 3×2) + boîtes JSON
# usage: cutout.py <sheet.png> <outprefix>  -> outprefix1..6.png (alpha), + json bboxes
import sys, json, numpy as np
from PIL import Image
src, pre = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert("RGB")).astype(np.int32)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
mx = np.maximum(r, b)
green = (g - mx)                     # how much greener than other channels
a = np.clip(255 - (green - 40) * 4, 0, 255).astype(np.uint8)   # >=104 diff -> transparent
a[green < 40] = 255
# despill: clamp green to max(r,b) where it dominates
g2 = np.where(g > mx, mx + (g - mx) * 0.15, g)
out = np.dstack([r, g2, b, a]).clip(0, 255).astype(np.uint8)
H, W = a.shape
# grid split 3x2 using projection gaps
def segs(proj, n):
    on = proj > 0.002 * proj.max() * 0 + 5
    runs = []; s = None
    for i, v in enumerate(on):
        if v and s is None: s = i
        if not v and s is not None: runs.append((s, i)); s = None
    if s is not None: runs.append((s, len(on)))
    runs = sorted(runs, key=lambda x: x[1] - x[0], reverse=True)[:n]
    return sorted(runs)
mask = a > 128
rows = segs(mask.sum(1), 2)
meta = {}
k = 0
for (y0, y1) in rows:
    cols = segs(mask[y0:y1].sum(0), 3)
    for (x0, x1) in cols:
        k += 1
        sub = mask[y0:y1, x0:x1]
        ys, xs = np.where(sub)
        yy0, yy1, xx0, xx1 = y0 + ys.min(), y0 + ys.max() + 1, x0 + xs.min(), x0 + xs.max() + 1
        Image.fromarray(out[yy0:yy1, xx0:xx1]).save(f"{pre}{k}.png")
        meta[k] = [int(xx0), int(yy0), int(xx1 - xx0), int(yy1 - yy0)]
print(json.dumps(meta))
