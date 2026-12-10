# Reel "dietro lo scatto": 3 foto già scattate con la ricetta in macchina + clip della fotocamera sul campo.
# Aggancio sulla foto 1 -> clip sul campo -> foto 2 e 3 (con panoramica sulle orizzontali) -> ricetta -> chiusura.
# Uso: python3 reel_bts.py stills|video   (percorsi e testi qui sotto)
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN = os.environ.get('BTS_IN', '/home/claude/work/mia/in')
OUT = os.environ.get('BTS_OUT', '/home/claude/work/mia/out'); os.makedirs(OUT, exist_ok=True)
NAME = 'SUNLIT NOIR'; SUB = 'FUJIFILM RECIPE · B&W STREET'; SLUG = 'sunlit-noir'
CHIPS = ['Monochrome', 'DR200', 'WB Auto R+5 B−2', 'Highlight +4', 'Shadow +4', 'Chrome FX Blue Strong']
MONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
OR, TX, BG = (244,160,12), (242,237,228), (17,17,17)
def mont(sz):
    f = ImageFont.truetype(MONT, sz); f.set_variation_by_name('ExtraBold'); return f
def inter(sz): return ImageFont.truetype(INTER_B, sz)
def ease(t): t = max(0, min(1, t)); return t*t*(3-2*t)
def ease_out(t): t = max(0, min(1, t)); return 1-(1-t)**3

P = {k: Image.open(f'{IN}/{k}.jpg').convert('RGB') for k in ('p1', 'p2', 'p3')}
def frame_of(img, zoom=1.0, cx=0.5, cy=0.5):
    sw, sh = img.size; ch = sh / zoom; cw = ch * W / H
    if cw > sw: cw = sw; ch = cw * H / W
    x0 = (sw - cw) * cx; y0 = (sh - ch) * cy
    return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).convert('RGBA')
def grad(h=760, a=210):
    g = Image.new('L', (1, h))
    for y in range(h): g.putpixel((0, y), int(a * (1 - y / h) ** 1.6))
    lay = Image.new('RGBA', (W, h), (0,0,0,0)); lay.putalpha(g.resize((W, h))); return lay
GT, GT2 = grad(760, 215), grad(1000, 235)
def scaled_text(im, y, s, size, fill, scale=1.0, alpha=255, shadow=190):
    f = mont(size); d = ImageDraw.Draw(im); bb = d.textbbox((0,0), s, font=f); tw, th = bb[2]-bb[0], bb[3]-bb[1]
    while tw > 940 and size > 40:
        size -= 4; f = mont(size); bb = d.textbbox((0,0), s, font=f); tw, th = bb[2]-bb[0], bb[3]-bb[1]
    lay = Image.new('RGBA', (tw+40, th+40), (0,0,0,0))
    if shadow:
        sh = Image.new('RGBA', lay.size, (0,0,0,0)); ImageDraw.Draw(sh).text((20-bb[0], 23-bb[1]), s, font=f, fill=(0,0,0,int(shadow*alpha/255)))
        lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(lay).text((20-bb[0], 20-bb[1]), s, font=f, fill=fill+(alpha,))
    if scale != 1: lay = lay.resize((max(1, int(lay.width*scale)), max(1, int(lay.height*scale))), Image.LANCZOS)
    im.alpha_composite(lay, (W//2 - lay.width//2, int(y - lay.height//2)))
def pill(im, x, y, s, fg, font, anchor='center', pad=(26, 14), bg=(17,17,17,215)):
    d = ImageDraw.Draw(im); bb = d.textbbox((0,0), s, font=font); w, h = bb[2]-bb[0]+2*pad[0], bb[3]-bb[1]+2*pad[1]
    x0 = x - w//2 if anchor == 'center' else (x if anchor == 'left' else x - w)
    lay = Image.new('RGBA', im.size, (0,0,0,0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((x0, y, x0+w, y+h), radius=h//2, fill=bg); ld.text((x0+pad[0]-bb[0], y+pad[1]-bb[1]), s, font=font, fill=fg)
    im.alpha_composite(lay)
def flash(im, f, k=2):
    if f < k: im.alpha_composite(Image.new('RGBA', (W, H), (255,255,255,int(80*(1-f/k)))))
def counter(im, i):  # in alto a destra, lontano dai volti
    pill(im, W-70, 250, f'{i}/3', OR, inter(34), anchor='right')

# 1 · aggancio sulla foto 1 (soggetto in basso, testo sulla trave scura)
N1 = 45
def s1(f):
    im = frame_of(P['p1'], 1.0 + 0.04*f/N1, 0.8); im.alpha_composite(GT)
    a1 = ease_out(f/5); scaled_text(im, 320, '3 photos.', 104, TX, 0.94 + 0.06*a1, int(255*a1))
    if f >= 9:
        k = (f-9)/7; scaled_text(im, 450, '1 B&W recipe.', 104, OR, 1.3 - 0.3*ease_out(k), int(255*min(1, k*1.6)))
    counter(im, 1); return im

# 2 · clip sul campo (tempo reale)
N2 = 69
def load_clip(start=1.2):
    raw = subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-i',f'{IN}/clip.mp4','-frames:v',str(N2),'-vf',f'fps={FPS},scale={W}:{H}',
                          '-f','rawvideo','-pix_fmt','rgb24','-'], capture_output=True, check=True).stdout
    return [Image.fromarray(a) for a in np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)]
CLIP = []
def s2(f):
    im = CLIP[min(f, len(CLIP)-1)].convert('RGBA'); im.alpha_composite(GT2)
    a = ease_out(f/6); d = ImageDraw.Draw(im)
    d.text((W//2, 250), 'BEHIND THE SHOT', font=inter(38), fill=OR+(int(255*a),), anchor='mt')
    scaled_text(im, 380, 'Set it in camera.', 92, TX, 1.0, int(255*a))
    flash(im, f); return im

# 3 · foto 2 e 3 con panoramica
N3, N4 = 42, 48
def s3(f):
    im = frame_of(P['p2'], 1.0, 0.13 + 0.09*ease(f/N3)); flash(im, f); counter(im, 2); return im
def s4(f):
    im = frame_of(P['p3'], 1.0, 0.12 + 0.16*ease(f/N4)); flash(im, f); counter(im, 3); return im

# 5 · ricetta sulla foto 1
N5 = 78
def s5(f):
    im = frame_of(P['p1'], 1.06 + 0.03*f/N5, 0.8); im.alpha_composite(GT2)
    k = ease_out(f/9); scaled_text(im, 330, NAME, 118, TX, 1.4 - 0.4*k, int(255*min(1, f/5)))
    d = ImageDraw.Draw(im)
    if f >= 8: d.text((W//2, 418), SUB, font=inter(34), fill=OR+(int(255*ease_out((f-8)/8)),), anchor='mt')
    fnt = inter(36)
    for r, row in enumerate([CHIPS[:3], CHIPS[3:]]):
        ws = [d.textbbox((0,0), s, font=fnt)[2] + 48 for s in row]; x = W//2 - (sum(ws) + 18*(len(row)-1))//2
        for i, s in enumerate(row):
            st = 16 + (r*3+i)*5
            if f >= st:
                a = ease_out((f-st)/7); pill(im, x, 495 + r*96 + int(30*(1-a)), s, TX, fnt, anchor='left', pad=(24,14), bg=(17,17,17,int(225*a)))
            x += ws[i] + 18
    flash(im, f); return im

# 6 · chiusura
LOGO = Image.open('/home/claude/forgelab/brand/forgelab-logo-esteso-trasparente.png').convert('RGBA')
LOGO = LOGO.resize((860, int(860*LOGO.height/LOGO.width)), Image.LANCZOS)
N6 = 51; LAST = None
def end_card(f):
    im = Image.new('RGBA', (W, H), BG+(255,)); d = ImageDraw.Draw(im)
    a0 = ease_out(f/8); d.text((W//2, 470), 'Save this recipe.', font=mont(84), fill=TX+(int(255*a0),), anchor='mt')
    a = ease_out((f-4)/10); lg = LOGO.copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v*a)))
    im.alpha_composite(lg, (W//2 - lg.width//2, 640 + int(20*(1-a))))
    if f >= 10: d.text((W//2, 1060), 'Import it in SimForge', font=mont(64), fill=TX+(int(255*ease_out((f-10)/8)),), anchor='mt')
    if f >= 16: d.text((W//2, 1160), 'CODE IN CAPTION · @FORGELAB.TOOLS', font=inter(36), fill=OR+(int(255*ease_out((f-16)/8)),), anchor='mt')
    return im
def s6(f):
    c = end_card(f); return Image.blend(LAST, c, ease(f/6)) if f < 6 else c

SCENES = [('a', s1, N1), ('b', s2, N2), ('c', s3, N3), ('d', s4, N4), ('e', s5, N5), ('f', s6, N6)]
def encode(name, fn, n):
    global LAST
    tmp = f'{OUT}/{name}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp], stdin=subprocess.PIPE)
    for f in range(n):
        im = fn(f); p.stdin.write(im.convert('RGB').tobytes())
        if f == n-1: LAST = im
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, f'{OUT}/{name}.mp4')

if __name__ == '__main__':
    CLIP = load_clip()
    print('durata', round(sum(n for *_, n in SCENES)/FPS, 2), 's')
    if sys.argv[1] == 'stills':
        LAST = s5(N5-1)
        for name, fn, fr in [('a', s1, 30), ('b', s2, 30), ('c', s3, 20), ('d', s4, 30), ('e', s5, 70), ('f', s6, 40)]:
            fn(fr).convert('RGB').save(f'{OUT}/still_{name}.jpg', quality=85)
    else:
        for name, fn, n in SCENES: encode(name, fn, n)
        open(f'{OUT}/list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n, *_ in SCENES))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/v.tmp.mp4'], check=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/v.tmp.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest',
                        '-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/r.tmp.mp4'], check=True)
        os.replace(f'{OUT}/r.tmp.mp4', f'{OUT}/forgelab-reel-{SLUG}.mp4'); print('ok')
