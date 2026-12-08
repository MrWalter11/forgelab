# Reel "SimForge sul campo": risultato subito, poi il processo accelerato dalla registrazione schermo, poi ricetta e chiusura.
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.argv_backup = sys.argv; sys.argv = ['x', 'none']
os.environ.setdefault('REEL_PHOTO', '1324')
import reel as R
sys.argv = sys.argv_backup
W, H, FPS = R.W, R.H, R.FPS
OUT = '/home/claude/sfvid/out'
REC = '/home/claude/sfvid/in/rec.mp4'
before = Image.open('/home/claude/sfvid/www_in/roma_orig_soft_a.png').convert('RGB')
after = Image.open('/home/claude/sfvid/www_in/roma_soft_a.png').convert('RGB')
TX, OR, BG = R.TX, R.OR, R.BG
mont, inter, ease, ease_out, scaled_text, pill = R.mont, R.inter, R.ease, R.ease_out, R.scaled_text, R.pill
GT = R.grad(True, 760, 215)

# --- schermo: ritaglio senza barra di stato e senza tab bar, dentro una "scheda" ---
SY0, SY1 = 200, 2340
CH = 1500; CW = int(1206 * CH / (SY1 - SY0)); CX = (W - CW) // 2; CY = 330
MASK = Image.new('L', (CW, CH), 0); ImageDraw.Draw(MASK).rounded_rectangle((0, 0, CW-1, CH-1), radius=44, fill=255)
SHADOW = Image.new('RGBA', (W, H), (0,0,0,0)); ImageDraw.Draw(SHADOW).rounded_rectangle((CX-6, CY+10, CX+CW+6, CY+CH+22), radius=50, fill=(0,0,0,200))
SHADOW = SHADOW.filter(ImageFilter.GaussianBlur(22))

def clip(start, dur, speed):
    n = int(round(dur / speed * FPS))
    cmd = ['ffmpeg','-v','error','-ss',str(start),'-t',str(dur),'-i',REC,'-vf',
           f"setpts=PTS/{speed},fps={FPS},crop=1206:{SY1-SY0}:0:{SY0},scale={CW}:{CH}:flags=lanczos",
           '-f','rawvideo','-pix_fmt','rgb24','-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, CH, CW, 3)
    return [Image.fromarray(f) for f in fr[:n]]

def screen_frame(sc, step, title, f, n):
    im = Image.new('RGBA', (W, H), BG + (255,)); im.alpha_composite(SHADOW)
    card = sc.convert('RGBA'); card.putalpha(MASK); im.alpha_composite(card, (CX, CY))
    ImageDraw.Draw(im).rounded_rectangle((CX, CY, CX+CW-1, CY+CH-1), radius=44, outline=(60,60,60), width=2)
    a = ease_out(f / 5) if f < 5 else 1
    d = ImageDraw.Draw(im)
    d.text((W//2, 120), step, font=inter(38), fill=OR + (int(255*a),), anchor='mt')
    scaled_text(im, 225, title, 84, TX, 1.0, int(255*a))
    return im

def frame_of(img, zoom=1.0): return R.frame_of(img, zoom, 0.5, 0.5)

# S1 aggancio 0-1.0s: subito il risultato, scambi prima/dopo
N1 = 30
def s1(f):
    z = 1.0 + 0.03 * f / N1; is_after = not (8 <= f < 16)
    im = frame_of(after if is_after else before, z).convert('RGBA'); im.alpha_composite(GT)
    scaled_text(im, 300, 'Recipe built', 104, TX, 1.0, 255, shadow=170)
    scaled_text(im, 425, 'on location.', 104, OR, 1.0, 255, shadow=170)
    pill(im, W//2, 540, 'AFTER' if is_after else 'BEFORE', OR if is_after else TX, inter(40))
    if f in (8, 16): im.alpha_composite(Image.new('RGBA', (W, H), (255,255,255,60)))
    return im

SEGS = []
def build_segments():
    global SEGS
    SEGS = [
        ('1 · SHOOT', 'Take the photo', clip(15.0, 6.0, 5.0)),      # fotocamera in SimForge -> Usa foto
        ('2 · TUNE', 'Dial it in live', clip(22.0, 30.5, 7.5)),     # cursori, Chrome, WB, DR
        ('3 · SAVE', 'Saved as "Roma"', clip(63.9, 1.4, 1.0)),       # "Ricetta Roma salvata"
    ]

CHIPS = ['Classic Neg.', 'DR200', 'WB Auto R+3 B−2', 'Shadow +1.5', 'Color +2', 'FX Blue Strong']
N5 = 78
def s5(f):  # tendina prima -> dopo e ricetta
    B = frame_of(before, 1.03).convert('RGBA'); A = frame_of(after, 1.03).convert('RGBA')
    p = ease((f - 2) / 24); x = int(p * W); im = B.copy()
    if x > 0: im.paste(A.crop((0, 0, x, H)), (0, 0))
    d = ImageDraw.Draw(im)
    if 0 < x < W:
        d.rectangle((x-3, 0, x+3, H), fill=OR); d.ellipse((x-34, H//2-34, x+34, H//2+34), fill=OR)
    im.alpha_composite(R.grad(True, 1000, 235))
    scaled_text(im, 300, 'ROMA', 118, TX, 1.0, 255, shadow=170)
    d = ImageDraw.Draw(im); d.text((W//2, 385), 'MY RECIPE · CLASSIC NEG.', font=inter(34), fill=OR, anchor='mt')
    fnt = inter(36); rows = [CHIPS[:3], CHIPS[3:]]
    for r, row in enumerate(rows):
        ws = [d.textbbox((0,0), s, font=fnt)[2] + 48 for s in row]; xx = W//2 - (sum(ws) + 18*(len(row)-1))//2
        for i, s in enumerate(row):
            st = 20 + (r*3+i)*4
            if f >= st:
                a = ease_out((f-st)/6); pill(im, xx, 470 + r*96 + int(26*(1-a)), s, TX, fnt, anchor='left', pad=(24,14), bg=(17,17,17,int(225*a)))
            xx += ws[i] + 18
    return im

LOGO = R.LOGO
N6 = 54
LAST = None
def end_card(f):
    im = Image.new('RGBA', (W, H), BG + (255,)); d = ImageDraw.Draw(im)
    a = ease_out(f / 8); d.text((W//2, 560), 'Save this recipe.', font=mont(84), fill=TX + (int(255*a),), anchor='mt')
    if f >= 6:
        b = ease_out((f-6)/8); lg = LOGO.copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v*b)))
        im.alpha_composite(lg, (W//2 - lg.width//2, 760))
    if f >= 12:
        c = ease_out((f-12)/8); d.text((W//2, 1130), 'SimForge beta: send a DM', font=mont(54), fill=OR + (int(255*c),), anchor='mt')
        d.text((W//2, 1220), '@FORGELAB.TOOLS', font=inter(36), fill=(154,147,137,int(255*c)), anchor='mt')
    return im
def s6(f):
    card = end_card(f)
    return Image.blend(LAST, card, ease(f/6)) if f < 6 else card

def scene_list():
    sc = [('h', s1, N1)]
    for k, (step, title, fr) in enumerate(SEGS):
        sc.append((f'c{k}', (lambda fr, step, title: (lambda f: screen_frame(fr[f], step, title, f, len(fr))))(fr, step, title), len(fr)))
    sc += [('w', s5, N5), ('e', s6, N6)]
    return sc

def encode(name, fn, n):
    global LAST
    tmp, dst = f'{OUT}/{name}.tmp.mp4', f'{OUT}/{name}.mp4'
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp], stdin=subprocess.PIPE)
    for f in range(n):
        im = fn(f); p.stdin.write(im.convert('RGB').tobytes())
        if f == n-1: LAST = im
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, dst)

if __name__ == '__main__':
    build_segments()
    scenes = scene_list()
    print('durate', [(n_, round(n/FPS,2)) for n_, _, n in scenes], 'tot', round(sum(n for *_, n in scenes)/FPS, 2))
    if sys.argv[1] == 'stills':
        LAST = s5(N5-1)
        picks = {'h': [0, 10, 29], 'c0': [3, 15], 'c1': [5, 50, 100], 'c2': [20], 'w': [14, 60], 'e': [40]}
        for name, fn, n in scenes:
            for f in picks.get(name, []):
                if f < n: fn(f).convert('RGB').save(f'{OUT}/still_{name}_{f}.jpg', quality=88)
    else:
        for name, fn, n in scenes: encode(name, fn, n)
        names = [n for n, *_ in scenes]
        open(f'{OUT}/list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n in names))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/v.tmp.mp4'], check=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/v.tmp.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/r.tmp.mp4'], check=True)
        os.replace(f'{OUT}/r.tmp.mp4', f'{OUT}/forgelab-reel-simforge-roma.mp4'); print('ok')
