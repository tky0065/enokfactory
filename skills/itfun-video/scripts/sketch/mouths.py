# usage: mouths.py '{"theo1":[mx,my,mw,pw],…}' <planche_controle.png> <dossier_poses>
# mx,my = centre de la bouche en % de la pose ; mw = largeur de la bouche ; pw = largeur du pansement couleur peau. Dessine la bouche ouverte pour vérifier, imprime la couleur de peau.
# verify mouth positions: draws skin patch + open mouth on each pose; prints skin colors json
import sys, json, numpy as np
from PIL import Image, ImageDraw
M = json.loads(sys.argv[1]); out = sys.argv[2]; d0 = sys.argv[3]
tiles = []; skins = {}
for name, (mx, my, mw, pw) in M.items():
    im = Image.open(f"{d0}/{name}.png").convert("RGBA"); W, H = im.size
    a = np.asarray(im).astype(int); cx, cy, w = mx/100*W, my/100*H, mw/100*W
    box = a[int(cy-w*0.6):int(cy+w*0.6), int(cx-w*1.0):int(cx+w*1.0)].reshape(-1, 4)
    lum = box[:, :3].sum(1); ok = box[(lum > 250) & (box[:, 3] > 200)]
    skin = tuple(int(v) for v in np.median(ok[:, :3], 0)); skins[name] = '#%02x%02x%02x' % skin
    d = ImageDraw.Draw(im)
    p = pw/100*W/2; d.ellipse([cx-p, cy-w*0.36, cx+p, cy+w*0.36], fill=skin+(255,))
    d.ellipse([cx-w*0.45, cy-w*0.25, cx+w*0.45, cy+w*0.25], fill=(60,20,25,255), outline=(0,0,0,255), width=5)
    crop = im.crop((int(cx-w*2.2), int(cy-w*1.6), int(cx+w*2.2), int(cy+w*1.3))).resize((300, 200))
    bg = Image.new("RGBA", crop.size, (40,40,40,255)); bg.alpha_composite(crop); ImageDraw.Draw(bg).text((4,4), name, fill=(255,255,0,255)); tiles.append(bg)
sh = Image.new("RGB", (6*304, 2*204), (0,0,0))
for i, t in enumerate(tiles): sh.paste(t, ((i % 6)*304, (i//6)*204))
sh.save(out); print(json.dumps(skins))
