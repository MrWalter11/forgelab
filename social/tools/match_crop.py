import sys, json, cv2, numpy as np
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
res = {}
for num, path in [a.split('=') for a in sys.argv[1:]]:
    orig = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    prev = Image.open(f'/home/claude/simforge/www/photos/db_{num}.jpg').convert('L')
    tw, th = prev.size
    tpl = np.asarray(prev, dtype=np.float32)
    best = None
    W, H = orig.size
    # crop height in original px: from full short-side-limited to 2x zoom
    maxh = min(H, W * th / tw)
    for ch in np.linspace(maxh, maxh / 2, 60):
        f = th / ch
        sm = np.asarray(orig.convert('L').resize((max(tw, round(W * f)), max(th, round(H * f))), Image.BILINEAR), dtype=np.float32)
        r = cv2.matchTemplate(sm, tpl, cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(r)
        if best is None or mv > best[0]: best = (mv, f, ml)
    mv, f, (x, y) = best
    box = (x / f, y / f, (x + tw) / f, (y + th) / f)
    res[num] = dict(score=round(float(mv), 4), box=[round(v, 1) for v in box], size=[W, H])
    print(num, res[num], flush=True)
json.dump(res, open('/home/claude/work/full/crops.json', 'w'))
