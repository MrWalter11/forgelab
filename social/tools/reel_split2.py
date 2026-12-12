# Reel Sunlit Noir v2 (12/12/2026): clip X-T5 in B&N -> split con due orizzontali (destra/sinistra)
# -> verticale della donna -> clip X100VI in B&N -> foto in silhouette (dal formato intero al taglio verticale) -> scheda ricetta.
# Uso: RS_IN=<cartella> RS_OUT=<cartella> python3 reel_split2.py stills|video
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reel_split as RS
W, H, FPS = RS.W, RS.H, RS.FPS
IN, OUT = os.environ['RS_IN'], os.environ['RS_OUT']; os.makedirs(OUT, exist_ok=True)
fit, ease, ease_out, text_sh, mont, inter, flash = RS.fit, RS.ease, RS.ease_out, RS.text_sh, RS.mont, RS.inter, RS.flash
TX, OR, BG = RS.TX, RS.OR, RS.BG
P = {k: Image.open(f'{IN}/{k}.jpg').convert('RGB') for k in ('vecchio_seduto', 'vecchio_pali', 'donna', 'silhouette')}
def clip(name, start, n):
    raw = subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-i',f'{IN}/{name}','-frames:v',str(n),'-vf',f'fps={FPS},scale={W}:{H}',
                          '-f','rawvideo','-pix_fmt','rgb24','-'], capture_output=True, check=True).stdout
    return [Image.fromarray(a) for a in np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)]
GT = RS.grad(820, 215)

# A · clip X-T5, aggancio
NA = 78; CA = []
def sA(f):
    im = fit(CA[min(f, len(CA)-1)], W, H, 1.0 + 0.10*ease(f/NA)); im.alpha_composite(GT)
    text_sh(im, (W//2, 250), 'Hard sun.', mont(112), TX, 255, shadow=200)
    text_sh(im, (W//2, 385), 'No color.', mont(112), OR, 255, shadow=200)
    if f >= 10:
        a = int(255*ease_out((f-10)/8)); text_sh(im, (W//2, 530), 'SUNLIT NOIR · FUJIFILM RECIPE', inter(34), TX, a, shadow=160)
    return im

# B · split: seduto entra da destra (sopra), pali entra da sinistra (sotto)
GAP = 18; PH = (H - GAP)//2; NB = 90
def sB(f):
    im = Image.new('RGBA', (W, H), (255,255,255,255))
    top = fit(P['vecchio_seduto'], W, PH, 1.0 + 0.04*f/NB, 0.0); bot = fit(P['vecchio_pali'], W, PH, 1.0 + 0.04*f/NB, 0.05)
    pt = ease_out(f/12); pb = ease_out((f-7)/12)
    if pt < 1: im.paste(Image.new('RGBA', (W, PH), BG+(255,)), (0, 0))
    if pb < 1: im.paste(Image.new('RGBA', (W, PH), BG+(255,)), (0, PH+GAP))
    im.alpha_composite(top, (int(W*(1-pt)), 0))
    im.alpha_composite(bot, (int(-W*(1-max(0, pb))), PH+GAP))
    return im

# C · la donna, verticale
NC = 48
def sC(f):
    im = fit(P['donna'], W, H, 1.0 + 0.05*f/NC, 1.0); flash(im, f); return im

# D · clip X100VI
ND = 75; CD = []
def sD(f):
    im = fit(CD[min(f, len(CD)-1)], W, H, 1.0 + 0.08*ease(f/ND)); flash(im, f); return im

# E · silhouette: parte intera (orizzontale su nero) e si stringe sul taglio verticale attorno all'uomo
NE = 66
SIL = P['silhouette']; MX = 0.37   # posizione orizzontale della figura
def sE(f):
    t = ease((f-12)/40)
    sw, sh = SIL.size
    s0 = W / sw; s1 = H / sh; s = s0 + (s1 - s0)*t            # scala: da larghezza piena ad altezza piena
    dw, dh = sw*s, sh*s
    cx0 = dw/2; cx1 = min(max(MX*dw, W/2), dw - W/2); cx = cx0 + (cx1 - cx0)*t
    x = W/2 - cx; y = (H - dh)/2
    im = Image.new('RGBA', (W, H), BG+(255,))
    big = SIL.resize((int(dw), int(dh)), Image.LANCZOS)
    im.paste(big, (int(round(x)), int(round(y))))
    flash(im, f); return im

# F · scheda ricetta
NF = 96; LAST = None
def sF(f):
    c = RS.card(f)
    return Image.blend(LAST, c, ease(f/6)) if f < 6 else c

SCENES = [('a', sA, NA), ('b', sB, NB), ('c', sC, NC), ('d', sD, ND), ('e', sE, NE), ('f', sF, NF)]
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
    CA.extend(clip('c9202_bw.mp4', 0.3, NA)); CD.extend(clip('c9200_bw.mp4', 0.6, ND))
    print('clip', len(CA), len(CD), 'durata', round(sum(n for *_, n in SCENES)/FPS, 2), 's')
    if sys.argv[1] == 'stills':
        LAST = sE(NE-1)
        for name, fn, fr in [('a0', sA, 0), ('a', sA, 50), ('b1', sB, 8), ('b', sB, 60), ('c', sC, 30), ('d', sD, 40), ('e0', sE, 5), ('e1', sE, 30), ('e', sE, 65), ('f', sF, 95)]:
            fn(fr).convert('RGB').save(f'{OUT}/still_{name}.jpg', quality=85)
    else:
        for name, fn, n in SCENES: encode(name, fn, n)
        open(f'{OUT}/list.txt','w').write(''.join(f"file '{n}.mp4'\n" for n, *_ in SCENES))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/v.tmp.mp4'], check=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/v.tmp.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest',
                        '-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/r.tmp.mp4'], check=True)
        os.replace(f'{OUT}/r.tmp.mp4', f'{OUT}/forgelab-reel-sunlit-noir.mp4'); print('ok')
