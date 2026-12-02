# Copertine dei Reel in stile griglia: il centro 3:4 è identico alla slide 1 dei post
from PIL import Image
from playwright.sync_api import sync_playwright
CSS = open('/home/claude/scripts/slide.css').read()
def up(src, w, h, name):
    im = Image.open(src).convert('RGB'); s = max(w/im.width, h/im.height)
    im = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS); l, t = (im.width-w)//2, (im.height-h)//2
    p = f'/home/claude/work/tmp/{name}.png'; im.crop((l, t, l+w, t+h)).save(p); return 'file://' + p
items = [('summer-74', '/home/claude/work/render_summer/2263.png', "Summer '74", "Nostalgic Neg. · Summer"),
         ('raw-asphalt', '/home/claude/work/render_hr/1324.png', 'Raw Asphalt', 'Classic Chrome · Street'),
         ('tungsten-blues', '/home/claude/work/render_hr/4286.png', 'Tungsten Blues', 'Eterna · Night')]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width':1080,'height':1350})
    for key, src, name, tag in items:
        img = up(src, 760, 1140, 'cov_'+key)
        html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s"><div class="hero port"><img src="{img}"></div><div class="foot"><div class="rn">{name}</div><div class="rs">{tag}</div></div></div></body></html>'
        open('/home/claude/work/tmp/c.html','w').write(html); pg.goto('file:///home/claude/work/tmp/c.html'); pg.wait_for_timeout(250)
        pg.screenshot(path='/home/claude/work/tmp/c.png')
        post = Image.open('/home/claude/work/tmp/c.png').convert('RGB'); w = round(1350*3/4)
        tile = post.crop(((1080-w)//2, 0, (1080-w)//2+w, 1350)).resize((1080, 1440), Image.LANCZOS)
        cov = Image.new('RGB', (1080, 1920), (17,17,17)); cov.paste(tile, (0, 240))
        cov.save(f'/home/claude/work/reel_covers/forgelab-reel-{key}-copertina.jpg', quality=93)
    b.close()
