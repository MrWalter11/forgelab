import sys, os, subprocess
sys.path.insert(0, '/home/claude/scripts')
import reel as R
from PIL import Image, ImageDraw, ImageFilter
W, H, FPS = R.W, R.H, R.FPS
OUT = '/home/claude/work/reel_summer'; os.makedirs(OUT, exist_ok=True)
ORDER = ['2513', '2055', '2526', '2530', '2263']
BEF = {n: Image.open(f'/home/claude/work/www_hr/in/{n}.jpg').convert('RGB') for n in ORDER}
AFT = {n: Image.open(f'/home/claude/work/render_summer/{n}.png').convert('RGB') for n in ORDER}
TITLE = "SUMMER '74"
GT2 = R.grad(True, 900, 240)
CHIPS = ['Nostalgic Neg.', 'DR400', 'Daylight R+3 B−5', 'Highlight −1', 'Color +2', 'Grain Weak Large']

def headline(im, f_rel=None):
    if f_rel is None:
        R.scaled_text(im, 330, '5 photos.', 104, R.TX, shadow=200); R.scaled_text(im, 460, '1 recipe.', 104, R.OR, shadow=200); return
    a1 = R.ease_out(f_rel / 6); R.scaled_text(im, 330, '5 photos.', 104, R.TX, 0.92 + 0.08*a1, int(255*a1), shadow=200)
    if f_rel >= 12:
        k = (f_rel - 12) / 7; R.scaled_text(im, 460, '1 recipe.', 104, R.OR, 1.35 - 0.35*R.ease_out(k), int(255*min(1, k*1.6)), shadow=200)

def dots(im, idx):
    d = ImageDraw.Draw(im); n = len(ORDER); gap = 34; x0 = W//2 - (n-1)*gap//2
    for i in range(n):
        x = x0 + i*gap; r = 9 if i == idx else 6
        d.ellipse((x-r, 660-r, x+r, 660+r), fill=R.OR if i == idx else (242,237,228,150))

def photo_scene(idx, lead):
    n = ORDER[idx]; total = lead + 42
    def fn(f):
        z = 1.0 + 0.05 * (f / total)
        B = R.frame_of(BEF[n], z).convert('RGBA'); A = R.frame_of(AFT[n], z).convert('RGBA')
        g = f - lead  # wipe timeline
        p = R.ease((g - 7) / 12); x = int(p * W)
        im = B.copy()
        if x > 0: im.paste(A.crop((0, 0, x, H)), (0, 0))
        d = ImageDraw.Draw(im)
        if 0 < x < W:
            glow = Image.new('RGBA', (W, H), (0,0,0,0)); ImageDraw.Draw(glow).rectangle((x-14, 0, x+14, H), fill=R.OR+(110,))
            im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14))); d.rectangle((x-3, 0, x+3, H), fill=R.OR)
        im.alpha_composite(GT2)
        headline(im, f if idx == 0 else None)
        if x <= 0: R.pill(im, W//2, 560, 'BEFORE', R.TX, R.inter(40))
        elif x >= W: R.pill(im, W//2, 560, 'AFTER', R.OR, R.inter(40))
        dots(im, idx)
        if idx > 0 and f < 2: im.alpha_composite(Image.new('RGBA', (W, H), (255,255,255,70)))
        return im
    return fn, total

LAST = None
def recipe(f):
    n = ORDER[-1]; z = 1.05 + 0.03 * (f / 75)
    im = R.frame_of(AFT[n], z).convert('RGBA'); im.alpha_composite(GT2, (0, 0))
    k = R.ease_out(f / 9); R.scaled_text(im, 340, TITLE, 118, R.TX, 1.45 - 0.45*k, int(255*min(1, f/5)), shadow=200)
    if f >= 8:
        a = R.ease_out((f-8)/8); ImageDraw.Draw(im).text((W//2, 425), 'FUJIFILM RECIPE · SUMMER', font=R.inter(34), fill=R.OR+(int(255*a),), anchor='mt')
    fnt = R.inter(36); rows = [CHIPS[:3], CHIPS[3:]]
    for r_, row in enumerate(rows):
        widths = [ImageDraw.Draw(im).textbbox((0,0), s, font=fnt)[2] + 48 for s in row]
        x = W//2 - (sum(widths) + 18*(len(row)-1))//2
        for i, s in enumerate(row):
            st = 16 + (r_*3 + i)*5
            if f >= st:
                a = R.ease_out((f-st)/7)
                R.pill(im, x, 500 + r_*96 + int(30*(1-a)), s, R.TX, fnt, anchor='left', pad=(24,14), bg=(17,17,17,int(225*a)))
            x += widths[i] + 18
    return im
def end(f):
    card = R.end_card(f)
    return Image.blend(LAST, card, R.ease(f/8)) if f < 8 else card

SCENES = [photo_scene(0, 15)] + [photo_scene(i, 0) for i in range(1, 5)] + [(recipe, 75), (end, 60)]
def encode(i, fn, n):
    global LAST
    tmp, dst = f'{OUT}/s{i}.tmp.mp4', f'{OUT}/s{i}.mp4'
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp], stdin=subprocess.PIPE)
    for f in range(n):
        im = fn(f); p.stdin.write(im.convert('RGB').tobytes())
        if fn is recipe and f == n-1: LAST = im
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, dst)

if sys.argv[1] == 'stills':
    LAST = recipe(74)
    shots = [(SCENES[0][0], 10, 'a'), (SCENES[0][0], 50, 'b'), (SCENES[2][0], 13, 'c'), (SCENES[3][0], 35, 'd'), (recipe, 60, 'e')]
    for fn, f, nm in shots: fn(f).convert('RGB').save(f'{OUT}/{nm}.jpg', quality=90)
else:
    for i, (fn, n) in enumerate(SCENES): encode(i, fn, n)
    open(f'{OUT}/list.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(SCENES))))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/v.tmp.mp4'], check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/v.tmp.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/r.tmp.mp4'], check=True)
    os.replace(f'{OUT}/r.tmp.mp4', f'{OUT}/forgelab-reel-summer-74.mp4')
