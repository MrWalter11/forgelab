# Reel "clip + verticale + split": apre con la clip sul campo (zoom), poi la foto verticale,
# poi le due orizzontali a metà schermo (una entra da destra, una da sinistra, fessura bianca al centro),
# chiude con la scheda ricetta. Copertina grafica con nome dell'app e della ricetta.
# Uso: python3 reel_split.py stills|video|cover
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN = os.environ.get('RS_IN', '/home/claude/work/mia/in')      # clip.mp4 (verticale), v.jpg, h1.jpg, h2.jpg
OUT = os.environ.get('RS_OUT', '/home/claude/work/mia/out2'); os.makedirs(OUT, exist_ok=True)
APP = 'SIMFORGE'; NAME = 'SUNLIT NOIR'; SLUG = 'sunlit-noir'
ROWS = [('Film simulation', 'Monochrome'), ('Filter', 'None · WC 0 · MG 0'), ('Dynamic range', 'DR200'),
        ('White balance', 'Auto · R+5 B−2'), ('Highlight', '+4'), ('Shadow', '+4'),
        ('Color Chrome Effect', 'Strong'), ('Color Chrome FX Blue', 'Strong'), ('Grain', 'Off'),
        ('Sharpness · NR · Clarity', '0 · 0 · 0'), ('ISO', 'Auto, up to 6400'), ('Exposure', '0')]
V_CX = float(os.environ.get('RS_VCX', '0.8'))                  # centro orizzontale del ritaglio della verticale
H_CX = (float(os.environ.get('RS_H1CX', '0.15')), float(os.environ.get('RS_H2CX', '0.2')))
MONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
INTER_B, INTER_R = '/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
OR, TX, MUT, BG = (244,160,12), (242,237,228), (154,147,137), (17,17,17)
def mont(sz):
    f = ImageFont.truetype(MONT, sz); f.set_variation_by_name('ExtraBold'); return f
def inter(sz, bold=True): return ImageFont.truetype(INTER_B if bold else INTER_R, sz)
def ease(t): t = max(0, min(1, t)); return t*t*(3-2*t)
def ease_out(t): t = max(0, min(1, t)); return 1-(1-t)**3

def fit(img, w, h, zoom=1.0, cx=0.5, cy=0.5):
    sw, sh = img.size; sc = max(w / sw, h / sh); cw, ch = w / sc / zoom, h / sc / zoom
    x0 = max(0, (sw - cw) * cx); y0 = max(0, (sh - ch) * cy)
    return img.resize((w, h), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).convert('RGBA')
def grad(h=760, a=210):
    g = Image.new('L', (1, h))
    for y in range(h): g.putpixel((0, y), int(a * (1 - y / h) ** 1.6))
    lay = Image.new('RGBA', (W, h), (0,0,0,0)); lay.putalpha(g.resize((W, h))); return lay
GT = grad(820, 225)
def text_sh(im, xy, s, font, fill, alpha=255, anchor='mt', shadow=180):
    lay = Image.new('RGBA', im.size, (0,0,0,0)); d = ImageDraw.Draw(lay)
    if shadow:
        d.text((xy[0], xy[1]+3), s, font=font, fill=(0,0,0,int(shadow*alpha/255)), anchor=anchor); lay = lay.filter(ImageFilter.GaussianBlur(8))
        d = ImageDraw.Draw(lay)
    d.text(xy, s, font=font, fill=fill+(alpha,), anchor=anchor); im.alpha_composite(lay)
def flash(im, f, k=3):
    if f < k: im.alpha_composite(Image.new('RGBA', (W, H), (255,255,255,int(90*(1-f/k)))))

P = {}
CLIP = []
def load():
    for k in ('v', 'h1', 'h2'): P[k] = Image.open(f'{IN}/{k}.jpg').convert('RGB')
    raw = subprocess.run(['ffmpeg','-v','error','-ss','0.6','-i',f'{IN}/clip.mp4','-frames:v',str(N1),'-vf',f'fps={FPS},scale={W}:{H}',
                          '-f','rawvideo','-pix_fmt','rgb24','-'], capture_output=True, check=True).stdout
    CLIP.extend(Image.fromarray(a) for a in np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))

# 1 · clip sul campo con zoom in avanti, titolo
N1 = 75
def s1(f):
    fr = CLIP[min(f, len(CLIP)-1)]; z = 1.0 + 0.28 * ease(f / N1)
    im = fit(fr, W, H, z); im.alpha_composite(GT)
    a = ease_out(f / 8)
    text_sh(im, (W//2, 260), f'{APP} RECIPE', inter(38), OR, int(255*a))
    if f >= 6:
        k = ease_out((f-6)/9); sz = int(120 * (1.25 - 0.25*k))
        text_sh(im, (W//2, 330), NAME, mont(sz), TX, int(255*min(1, (f-6)/5)), shadow=200)
    return im

# 2 · la verticale
N2 = 57
def s2(f):
    im = fit(P['v'], W, H, 1.0 + 0.05*f/N2, V_CX); flash(im, f); return im

# 3 · split: due orizzontali a metà schermo, fessura bianca al centro
GAP = 18; PH = (H - GAP) // 2
N3 = 96
def s3(f):
    im = Image.new('RGBA', (W, H), (255,255,255,255))
    top = fit(P['h1'], W, PH, 1.0 + 0.04*f/N3, H_CX[0]); bot = fit(P['h2'], W, PH, 1.0 + 0.04*f/N3, H_CX[1])
    pt = ease_out(f / 14); pb = ease_out((f - 8) / 14)
    # finché un pannello non è entrato, dietro c'è il nero
    im.paste(Image.new('RGBA', (W, PH), BG+(255,)), (0, 0)) if pt < 1 else None
    im.paste(Image.new('RGBA', (W, PH), BG+(255,)), (0, PH + GAP)) if pb < 1 else None
    im.alpha_composite(top, (int(W*(1-pt)), 0))                       # entra da destra
    im.alpha_composite(bot, (int(-W*(1-max(0, pb))), PH + GAP))       # entra da sinistra
    return im

# 4 · scheda ricetta (chiusura)
LOGO = Image.open('/home/claude/forgelab/brand/forgelab-logo-esteso-trasparente.png').convert('RGBA')
LOGO = LOGO.resize((560, int(560*LOGO.height/LOGO.width)), Image.LANCZOS)
N4 = 105; LAST = None
def card(f):
    im = Image.new('RGBA', (W, H), BG+(255,)); d = ImageDraw.Draw(im)
    a = ease_out(f/8); d.text((110, 270), f'{APP} RECIPE', font=inter(34), fill=OR+(int(255*a),))
    d.text((110, 325), NAME, font=mont(104), fill=TX+(int(255*a),))
    y0, rh = 500, 74
    for i, (k, v) in enumerate(ROWS):
        st = 6 + i*3
        if f < st: continue
        b = ease_out((f-st)/7); y = y0 + i*rh + int(16*(1-b)); al = int(255*b)
        d.text((110, y), k, font=inter(33, False), fill=MUT+(al,))
        d.text((W-110, y), v, font=inter(33), fill=TX+(al,), anchor='ra')
        d.line((110, y+rh-18, W-110, y+rh-18), fill=(42,40,38,al), width=2)
    if f >= 48:
        c = ease_out((f-48)/10); lg = LOGO.copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v*c)))
        im.alpha_composite(lg, (W//2 - lg.width//2, 1440))
        d.text((W//2, 1440 + lg.height + 30), 'SAVE IT · @FORGELAB.TOOLS', font=inter(28), fill=OR+(int(255*c),), anchor='mt')
    return im
def s4(f):
    c = card(f); return Image.blend(LAST, c, ease(f/6)) if f < 6 else c

# copertina grafica: il centro 3:4 (y 240–1680) contiene tutto ciò che conta
def cover():
    im = Image.new('RGBA', (W, H), BG+(255,))
    PY = 840; ph = fit(P['v'], W, H - PY, 1.0, V_CX, 0.85); im.alpha_composite(ph, (0, PY))
    d = ImageDraw.Draw(im); d.rectangle((0, PY-6, W, PY), fill=OR)
    sym = Image.open('/home/claude/forgelab/brand/forgelab-simbolo-trasparente.png').convert('RGBA'); sym = sym.resize((96, int(96*sym.height/sym.width)), Image.LANCZOS)
    im.alpha_composite(sym, (W//2 - sym.width//2, 290))
    d.text((W//2, 420), APP, font=mont(56), fill=OR, anchor='mt')
    d.text((W//2, 500), NAME, font=mont(124), fill=TX, anchor='mt')
    d.text((W//2, 665), 'B&W FUJIFILM RECIPE', font=inter(34), fill=MUT, anchor='mt')
    im.convert('RGB').save(f'{OUT}/forgelab-reel-{SLUG}-copertina.jpg', quality=93)
    im.convert('RGB').crop((0, 240, W, 1680)).resize((300, 400)).save(f'{OUT}/chk_cover_grid.jpg')

SCENES = [('a', s1, N1), ('b', s2, N2), ('c', s3, N3), ('d', s4, N4)]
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
    load(); print('durata', round(sum(n for *_, n in SCENES)/FPS, 2), 's')
    if sys.argv[1] == 'cover': cover()
    elif sys.argv[1] == 'stills':
        LAST = s3(N3-1)
        for name, fn, fr in [('a0', s1, 0), ('a', s1, 60), ('b', s2, 30), ('c1', s3, 9), ('c', s3, 60), ('d', s4, 100)]:
            fn(fr).convert('RGB').save(f'{OUT}/still_{name}.jpg', quality=85)
    else:
        for name, fn, n in SCENES: encode(name, fn, n)
        open(f'{OUT}/list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n, *_ in SCENES))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/v.tmp.mp4'], check=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/v.tmp.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest',
                        '-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/r.tmp.mp4'], check=True)
        os.replace(f'{OUT}/r.tmp.mp4', f'{OUT}/forgelab-reel-{SLUG}.mp4'); print('ok')
