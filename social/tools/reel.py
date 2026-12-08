import sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
OUT = os.environ.get('REEL_OUT', '/home/claude/work/reel')
MONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
INTER_SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
OR, OR2, TX, BG = (244,160,12), (217,119,6), (242,237,228), (17,17,17)
def mont(sz):
    f = ImageFont.truetype(MONT, sz); f.set_variation_by_name('ExtraBold'); return f
def inter(sz, bold=True): return ImageFont.truetype(INTER_B if bold else INTER_SB, sz)
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def ease_out(t): t=max(0,min(1,t)); return 1-(1-t)**3

PH = os.environ.get('REEL_PHOTO', '1324')
before = Image.open(f'/home/claude/work/www_hr/photos/db_{PH}.jpg').convert('RGB')
after = Image.open(f'/home/claude/work/render_hr/{PH}.png').convert('RGB')
TITLE = os.environ.get('REEL_TITLE', 'RAW ASPHALT')
SUB = os.environ.get('REEL_SUB', 'FUJIFILM RECIPE · STREET')
# 9:16 crop from 1600x2400: full height, width 1350, centred
def frame_of(img, zoom, cx=0.5, cy=0.5):
    sw, sh = img.size
    ch = sh / zoom; cw = ch * W / H
    if cw > sw: cw = sw; ch = cw * H / W
    x0 = (sw - cw) * cx; y0 = (sh - ch) * cy
    return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))

def grad(top=True, h=700, a=200):
    g = Image.new('L', (1, h))
    for y in range(h): g.putpixel((0, y), int(a * (1 - y / h) ** 1.6) if top else int(a * (y / h) ** 1.6))
    g = g.resize((W, h)); lay = Image.new('RGBA', (W, h), (0, 0, 0, 0)); lay.putalpha(g); return lay
DY = int(os.environ.get('REEL_DY', '0'))
GT, GB = grad(True, 760, 210), grad(True, 1000, 235)
if DY:
    _b = grad(False, 1200, 235); GT = Image.new('RGBA', (W, H), (0,0,0,0)); GT.alpha_composite(_b, (0, H-1200)); GB = GT

def text_c(d, y, s, font, fill, anchor='mt', x=W//2): d.text((x, y), s, font=font, fill=fill, anchor=anchor)
def pill(im, x, y, s, fg, font, anchor='center', pad=(26, 14), bg=(17,17,17,215)):
    d = ImageDraw.Draw(im); bb = d.textbbox((0, 0), s, font=font); tw, th = bb[2]-bb[0], bb[3]-bb[1]
    w, h = tw + 2*pad[0], th + 2*pad[1]
    if anchor == 'center': x0 = x - w//2
    elif anchor == 'left': x0 = x
    else: x0 = x - w
    lay = Image.new('RGBA', im.size, (0,0,0,0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((x0, y, x0+w, y+h), radius=h//2, fill=bg)
    ld.text((x0+pad[0]-bb[0], y+pad[1]-bb[1]), s, font=font, fill=fg)
    im.alpha_composite(lay)

def scaled_text(im, y, s, font_size, fill, scale=1.0, alpha=255, shadow=0):
    f = mont(font_size); d = ImageDraw.Draw(im)
    bb = d.textbbox((0,0), s, font=f); tw, th = bb[2]-bb[0], bb[3]-bb[1]
    while tw > 940 and font_size > 40:
        font_size -= 4; f = mont(font_size); bb = d.textbbox((0,0), s, font=f); tw, th = bb[2]-bb[0], bb[3]-bb[1]
    lay = Image.new('RGBA', (tw+40, th+40), (0,0,0,0))
    if shadow:
        sh = Image.new('RGBA', lay.size, (0,0,0,0)); ImageDraw.Draw(sh).text((20-bb[0], 23-bb[1]), s, font=f, fill=(0,0,0,int(shadow*alpha/255)))
        lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(9)))
    ImageDraw.Draw(lay).text((20-bb[0], 20-bb[1]), s, font=f, fill=fill+(alpha,))
    if scale != 1: lay = lay.resize((max(1,int(lay.width*scale)), max(1,int(lay.height*scale))), Image.LANCZOS)
    im.alpha_composite(lay, (W//2 - lay.width//2, int(y - lay.height//2)))

def tot_zoom(t_global): return 1.0 + 0.07 * (t_global / 8.0)  # slow push across photo scenes

# ---------- scenes ----------
def s1(f):  # hook 0-1.3s, 39f
    t = f / FPS; im = frame_of(before, tot_zoom(t)).convert('RGBA'); im.alpha_composite(GT)
    a1 = ease_out(f / 6); scaled_text(im, 330+DY, 'Same photo.', 104, TX, 0.92 + 0.08*a1, int(255*a1))
    if f >= 12:
        k = (f - 12) / 7; sc = 1.35 - 0.35*ease_out(k); scaled_text(im, 460+DY, 'One recipe.', 104, OR, sc, int(255*min(1, k*1.6)))
    return im
N1 = 39
V2 = os.environ.get('REEL_V2') == '1'
def s1v2(f):  # aggancio v2 0-1.4s, 42f: si parte dal DOPO, scambi ogni 7f, testo subito visibile
    t = f / FPS; is_after = (f // 7) % 2 == 0
    im = frame_of(after if is_after else before, tot_zoom(t)).convert('RGBA'); im.alpha_composite(GT)
    scaled_text(im, 330+DY, 'Same photo.', 104, TX, 1.0, 255, shadow=170); scaled_text(im, 460+DY, 'One recipe.', 104, OR, 1.0, 255, shadow=170)
    pill(im, W//2, 580+DY, 'AFTER' if is_after else 'BEFORE', OR if is_after else TX, inter(40))
    if f % 7 == 0 and f > 0: im.alpha_composite(Image.new('RGBA', (W, H), (255,255,255,60)))
    return im
N1V2 = 42
def s2(f):  # flips 1.3-2.5s, 36f: before/after every 6f
    t = (N1 + f) / FPS; is_after = (f // 6) % 2 == 1
    im = frame_of(after if is_after else before, tot_zoom(t)).convert('RGBA'); im.alpha_composite(GT)
    scaled_text(im, 330+DY, 'Same photo.', 104, TX); scaled_text(im, 460+DY, 'One recipe.', 104, OR)
    pill(im, W//2, 580+DY, 'AFTER' if is_after else 'BEFORE', OR if is_after else TX, inter(40))
    if f % 6 == 0:  # flash on the cut
        fl = Image.new('RGBA', (W, H), (255,255,255,60)); im.alpha_composite(fl)
    return im
N2 = 36
def s3(f):  # wipe 2.5-4.7s, 66f
    t = (N1 + N2 + f) / FPS; z = tot_zoom(t)
    B = frame_of(before, z).convert('RGBA'); A = frame_of(after, z).convert('RGBA')
    # sweep: 0-8 hold before, 8-50 line left->right, then hold after
    p = ease((f - 6) / 44); x = int(p * W)
    im = B.copy()
    if x > 0: im.paste(A.crop((0, 0, x, H)), (0, 0))
    d = ImageDraw.Draw(im)
    if 0 < x < W:
        glow = Image.new('RGBA', (W, H), (0,0,0,0)); gd = ImageDraw.Draw(glow); gd.rectangle((x-14, 0, x+14, H), fill=OR+(110,))
        glow = glow.filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(glow)
        d.rectangle((x-3, 0, x+3, H), fill=OR)
        d.ellipse((x-34, H//2-34, x+34, H//2+34), fill=OR); d.polygon([(x-18,H//2),(x-6,H//2-12),(x-6,H//2+12)], fill=BG); d.polygon([(x+18,H//2),(x+6,H//2-12),(x+6,H//2+12)], fill=BG)
    im.alpha_composite(GT)
    scaled_text(im, 330+DY, 'Same photo.', 104, TX); scaled_text(im, 460+DY, 'One recipe.', 104, OR)
    if x > 260: pill(im, max(110, x - 30), 580+DY, 'AFTER', OR, inter(40), anchor='right')
    if x < W - 260: pill(im, min(W - 110, x + 30), 580+DY, 'BEFORE', TX, inter(40), anchor='left')
    return im
N3 = 66
CHIPS = os.environ.get('REEL_CHIPS', 'Classic Chrome|DR200|Shadow +3|Clarity +3|Grain Strong|WB Auto R+1 B−3').split('|')
def s4(f):  # recipe reveal 4.7-8.0s, 99f
    t = (N1 + N2 + N3 + f) / FPS
    im = frame_of(after, tot_zoom(t)).convert('RGBA'); im.alpha_composite(GB, (0, 0))
    k = ease_out(f / 9); scaled_text(im, 340+DY, TITLE, 118, TX, 1.45 - 0.45*k, int(255*min(1, f/5)))
    if f >= 8:
        a = ease_out((f-8)/8); d = ImageDraw.Draw(im); fnt = inter(34)
        d.text((W//2, 425+DY), SUB, font=fnt, fill=OR+(int(255*a),), anchor='mt')
    # chips in 2 rows, staggered
    rows = [CHIPS[:3], CHIPS[3:]]; fnt = inter(36)
    for r, row in enumerate(rows):
        widths = []
        for s in row:
            bb = ImageDraw.Draw(im).textbbox((0,0), s, font=fnt); widths.append(bb[2]-bb[0] + 48)
        total = sum(widths) + 18*(len(row)-1); x = W//2 - total//2
        for i, s in enumerate(row):
            idx = r*3 + i; st = 16 + idx*5
            if f >= st:
                a = ease_out((f-st)/7); dy = int(30*(1-a))
                pill(im, x, 500 + DY + r*96 + dy, s, TX, fnt, anchor='left', pad=(24, 14), bg=(17,17,17,int(225*a)))
            x += widths[i] + 18
    return im
N4 = 99
LOGO = Image.open('/home/claude/forgelab/brand/forgelab-logo-esteso-trasparente.png').convert('RGBA')
LOGO = LOGO.resize((860, int(860*LOGO.height/LOGO.width)), Image.LANCZOS)
LAST = None
def end_card(f):
    im = Image.new('RGBA', (W, H), BG + (255,))
    a = ease_out((f - 6) / 10)
    lg = LOGO.copy(); lg.putalpha(lg.getchannel('A').point(lambda v: int(v*a)))
    im.alpha_composite(lg, (W//2 - lg.width//2, 640 + int(20*(1-a))))
    d = ImageDraw.Draw(im)
    if V2:
        a0 = ease_out(f / 8); d.text((W//2, 470), 'Save this recipe.', font=mont(84), fill=TX+(int(255*a0),), anchor='mt')
    if f >= 14:
        b = ease_out((f-14)/8)
        d.text((W//2, 1060), 'Recipe free in SimForge', font=mont(64), fill=TX+(int(255*b),), anchor='mt')
    if f >= 20:
        c = ease_out((f-20)/8)
        d.text((W//2, 1160), 'LINK IN BIO · @FORGELAB.TOOLS', font=inter(36), fill=OR+(int(255*c),), anchor='mt')
    return im
def s5(f):  # end 8.0-10.0s, 60f, crossfade from last s4 frame in first 8f
    card = end_card(f)
    if f < 8: return Image.blend(LAST, card, ease(f/8))
    return card
N5 = 60

SCENES = [(s1v2, N1V2), (s3, 72), (s4, 108), (s5, 66)] if V2 else [(s1, N1), (s2, N2), (s3, N3), (s4, N4), (s5, N5)]
def encode(i, fn, n):
    global LAST
    tmp = f'{OUT}/s{i}.tmp.mp4'; dst = f'{OUT}/s{i}.mp4'
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),tmp], stdin=subprocess.PIPE)
    for f in range(n):
        im = fn(f); p.stdin.write(im.convert('RGB').tobytes())
        if fn is s4 and f == n-1: LAST = im
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, dst)

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        LAST = s4(N4-1)
        for name, fn, f in [('a_hook', s1, 30), ('b_flip', s2, 8), ('c_wipe', s3, 30), ('d_recipe', s4, 60), ('e_end', s5, 40)]:
            fn(f).convert('RGB').save(f'{OUT}/{name}.jpg', quality=90)
    else:
        for i, (fn, n) in enumerate(SCENES): encode(i, fn, n)
        open(f'{OUT}/list.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(SCENES))))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/v.tmp.mp4'], check=True)
        # silent AAC track so Instagram/Business Suite accept it cleanly
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/v.tmp.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/reel.tmp.mp4'], check=True)
        os.replace(f'{OUT}/reel.tmp.mp4', f"{OUT}/{os.environ.get('REEL_NAME', 'forgelab-reel-raw-asphalt')}.mp4")
