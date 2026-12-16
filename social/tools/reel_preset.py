# Reel "ricetta creata sul telefono" (16/12/2026): clip iPhone di Walter che crea la ricetta in SimForge (accelerata)
# -> due verticali -> tre orizzontali impilate -> verticale -> clip mentre dà il nome -> scheda ricetta.
# Colori delle foto e del video NON toccati: solo ridimensionamento e ritaglio.
# Uso: RP_IN=<cartella con clip.mov, v1.jpg, v2.jpg, v3.jpg, h1.jpg, h2.jpg, h3.jpg> RP_OUT=<cartella> python3 reel_preset.py stills|video|cover
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
IN, OUT = os.environ['RP_IN'], os.environ['RP_OUT']; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); BRAND = os.path.join(HERE, '..', '..', 'brand')
MONT = os.environ.get('RP_MONT', '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf')
INTER_B, INTER_R = '/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
OR, TX, MUT, BG = (244,160,12), (242,237,228), (154,147,137), (17,17,17)
NAME = os.environ.get('RP_NAME', 'GOLD HOUR'); SLUG = os.environ.get('RP_SLUG', 'gold-hour')
# ricetta mandata da Walter il 16/12/2026 (in SimForge si chiama "Red sunset"; nel Reel "Gold Hour", scelto da Walter)
ROWS = [('Film simulation', 'PRO Neg. Std'), ('Dynamic range', 'DR200'), ('White balance', 'Daylight · R+3 B−4'),
        ('Highlight', '−1.5'), ('Shadow', '+1'), ('Color', '+1'),
        ('Sharpness · NR · Clarity', '+2 · −1 · +1'), ('Color Chrome Effect', 'Strong'), ('Color Chrome FX Blue', 'Weak'),
        ('Grain', 'Off'), ('ISO', 'Auto, up to 6400')]

def mont(sz):
    f = ImageFont.truetype(MONT, sz); f.set_variation_by_name('ExtraBold'); return f
def inter(sz, bold=True): return ImageFont.truetype(INTER_B if bold else INTER_R, sz)
def ease(t): t = max(0, min(1, t)); return t*t*(3-2*t)
def ease_out(t): t = max(0, min(1, t)); return 1-(1-t)**3
def fit(img, w, h, zoom=1.0, cx=0.5, cy=0.5):
    sw, sh = img.size; sc = max(w/sw, h/sh); cw, ch = w/sc/zoom, h/sc/zoom
    x0 = max(0, (sw-cw)*cx); y0 = max(0, (sh-ch)*cy)
    return img.resize((w, h), Image.LANCZOS, box=(x0, y0, x0+cw, y0+ch)).convert('RGBA')
def grad(h, a):
    g = Image.new('L', (1, h))
    for y in range(h): g.putpixel((0, y), int(a*(1-y/h)**1.6))
    lay = Image.new('RGBA', (W, h), (0,0,0,0)); lay.putalpha(g.resize((W, h))); return lay
GT = grad(820, 215)
def text_sh(im, xy, s, font, fill, alpha=255, anchor='mt', shadow=190):
    lay = Image.new('RGBA', im.size, (0,0,0,0)); d = ImageDraw.Draw(lay)
    if shadow:
        d.text((xy[0], xy[1]+3), s, font=font, fill=(0,0,0,int(shadow*alpha/255)), anchor=anchor); lay = lay.filter(ImageFilter.GaussianBlur(8)); d = ImageDraw.Draw(lay)
    d.text(xy, s, font=font, fill=fill+(alpha,), anchor=anchor); im.alpha_composite(lay)
def flash(im, f, k=3):
    if f < k: im.alpha_composite(Image.new('RGBA', (W, H), (255,255,255,int(90*(1-f/k)))))
# correzione colore del solo video iPhone (chiesta da Walter il 16/12/2026) per avvicinarlo alle foto: meno contrasto e saturazione,
# neri sollevati, luci calde. Le foto non si toccano. RP_GRADE=0 per il video originale.
GRADE = ("eq=contrast=0.86:saturation=0.75:brightness=0.01,"
         "colorbalance=rs=-0.02:bs=0.05:rm=0.05:gm=0.02:bm=-0.05:rh=0.06:gh=0.03:bh=-0.07,"
         "curves=all='0/0.06 0.5/0.5 1/0.96',") if os.environ.get('RP_GRADE', '1') != '0' else ''
def clip(start, n, speed):
    # legge n fotogrammi in uscita a partire da start, accelerati di 'speed'; 720x1280 -> 1080x1920
    raw = subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-i',f'{IN}/clip.mov','-an','-vf',
        f'{GRADE}setpts=PTS/{speed},fps={FPS},scale={W}:{H}:flags=lanczos','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],
        capture_output=True, check=True).stdout
    return [Image.fromarray(a) for a in np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)]
P = {}; CA = []; CF = []

# A · aggancio: mani, telefono e fotocamera, testo visibile dal fotogramma 0
NA = 84
def sA(f):
    im = fit(CA[min(f, len(CA)-1)], W, H, 1.0 + 0.06*ease(f/NA)); im.alpha_composite(GT)
    text_sh(im, (W//2, 250), 'I built a recipe', mont(96), TX)
    text_sh(im, (W//2, 368), 'on my phone.', mont(96), OR)
    if f >= 30:
        a = int(255*ease_out((f-30)/8)); text_sh(im, (W//2, 515), 'SIMFORGE · PRO NEG. STD BASE', inter(34), TX, a, shadow=170)
    return im

# B · prima verticale con il secondo testo
NB = 42
def sB(f):
    im = fit(P['v1'], W, H, 1.0 + 0.05*f/NB, 0.9, 0.35); im.alpha_composite(GT)
    text_sh(im, (W//2, 250), 'Then I shot', mont(96), TX); text_sh(im, (W//2, 368), 'with it.', mont(96), OR)
    flash(im, f); return im

# C · seconda verticale
NC = 36
def sC(f):
    im = fit(P['v2'], W, H, 1.0 + 0.05*f/NC); flash(im, f); return im

# D · tre orizzontali impilate, entrano una alla volta (destra, sinistra, destra)
GAP = 14; PH = (H - 2*GAP)//3; ND = 84
def sD(f):
    im = Image.new('RGBA', (W, H), BG+(255,))
    for i, k in enumerate(('h1', 'h2', 'h3')):
        p = ease_out((f - i*8)/14)
        if p <= 0: continue
        ph = fit(P[k], W, PH, 1.0 + 0.04*f/ND)
        x = int(W*(1-p)) if i != 1 else int(-W*(1-p))
        im.alpha_composite(ph, (x, i*(PH+GAP)))
    return im

# E · terza verticale
NE = 36
def sE(f):
    im = fit(P['v3'], W, H, 1.0 + 0.05*f/NE); flash(im, f); return im

# F · clip mentre scrive "Buon Natale" sul telefono (voluto da Walter)
NF = 108   # 6 s di sorgente (42–48 s) a 2x + 0,6 s fermi sulla scritta finita
def sF(f):
    im = fit(CF[min(f, len(CF)-1)], W, H, 1.3, 0.7, 0.62); flash(im, f); return im

# G · scheda ricetta
LOGO = Image.open(f'{BRAND}/forgelab-logo-esteso-trasparente.png').convert('RGBA')
LOGO = LOGO.resize((560, int(560*LOGO.height/LOGO.width)), Image.LANCZOS)
NG = 99; LAST = None
def card(f):
    im = Image.new('RGBA', (W, H), BG+(255,)); d = ImageDraw.Draw(im)
    a = int(255*ease_out(f/8))
    d.text((110, 270), 'SIMFORGE RECIPE', font=inter(34), fill=OR+(a,))
    d.text((110, 325), NAME, font=mont(104), fill=TX+(a,))
    y0, rh = 510, 70
    for i, (k, v) in enumerate(ROWS):
        st = 6 + i*3
        if f < st: continue
        b = ease_out((f-st)/7); y = y0 + i*rh + int(16*(1-b)); al = int(255*b)
        d.text((110, y), k, font=inter(34, False), fill=MUT+(al,))
        d.text((W-110, y), v, font=inter(34), fill=TX+(al,), anchor='ra')
        d.line((110, y+rh-18, W-110, y+rh-18), fill=(42,40,38,al), width=2)
    if f >= 45:
        c = ease_out((f-45)/10); lg = LOGO.copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v*c)))
        im.alpha_composite(lg, (W//2 - lg.width//2, 1380))
        d.text((W//2, 1380 + lg.height + 30), 'SAVE IT · @FORGELAB.TOOLS', font=inter(28), fill=OR+(int(255*c),), anchor='mt')
    return im
def sG(f):
    c = card(f); return Image.blend(LAST, c, ease(f/6)) if f < 6 else c

def cover():
    # copertina in stile griglia: tutto ciò che conta sta nel centro 3:4 (y 240–1680)
    im = Image.new('RGBA', (W, H), BG+(255,)); PY = 820
    im.alpha_composite(fit(P['v1'], W, H-PY, 1.0, 0.9, 0.45), (0, PY))
    d = ImageDraw.Draw(im); d.rectangle((0, PY-6, W, PY), fill=OR)
    sym = Image.open(f'{BRAND}/forgelab-simbolo-trasparente.png').convert('RGBA'); sym = sym.resize((96, int(96*sym.height/sym.width)), Image.LANCZOS)
    im.alpha_composite(sym, (W//2 - sym.width//2, 290))
    d.text((W//2, 420), 'SIMFORGE', font=mont(56), fill=OR, anchor='mt')
    d.text((W//2, 500), NAME, font=mont(118), fill=TX, anchor='mt')
    d.text((W//2, 660), 'A RECIPE BUILT ON MY PHONE', font=inter(34), fill=MUT, anchor='mt')
    im.convert('RGB').save(f'{OUT}/forgelab-reel-{SLUG}-copertina.jpg', quality=93)
    im.convert('RGB').crop((0, 240, W, 1680)).resize((300, 400)).save(f'{OUT}/chk_cover_grid.jpg')

SCENES = [('a', sA, NA), ('b', sB, NB), ('c', sC, NC), ('d', sD, ND), ('e', sE, NE), ('f', sF, NF), ('g', sG, NG)]
def encode(name, fn, n):
    global LAST
    tmp = f'{OUT}/{name}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
        '-r',str(FPS),tmp], stdin=subprocess.PIPE)
    for f in range(n):
        im = fn(f); p.stdin.write(im.convert('RGB').tobytes())
        if f == n-1: LAST = im
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, f'{OUT}/{name}.mp4')

if __name__ == '__main__':
    for k in ('v1', 'v2', 'v3', 'h1', 'h2', 'h3'): P[k] = Image.open(f'{IN}/{k}.jpg').convert('RGB')
    mode = sys.argv[1]
    if mode == 'cover': cover(); sys.exit()
    CA.extend(clip(2.0, NA, 2.5)); CF.extend(clip(42.0, 90, 2.0))
    print('clip', len(CA), len(CF), 'durata', round(sum(n for *_, n in SCENES)/FPS, 2), 's')
    if mode == 'stills':
        LAST = sF(NF-1)
        for name, fn, fr in [('a0', sA, 0), ('a', sA, 60), ('b', sB, 20), ('c', sC, 20), ('d1', sD, 12), ('d', sD, 70), ('e', sE, 20), ('f', sF, 30), ('g', sG, 98)]:
            fn(fr).convert('RGB').save(f'{OUT}/still_{name}.jpg', quality=85)
    else:
        for name, fn, n in SCENES: encode(name, fn, n)
        open(f'{OUT}/list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n, *_ in SCENES))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/v.tmp.mp4'], check=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/v.tmp.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest',
                        '-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/r.tmp.mp4'], check=True)
        os.replace(f'{OUT}/r.tmp.mp4', f'{OUT}/forgelab-reel-{SLUG}.mp4'); print('ok')
