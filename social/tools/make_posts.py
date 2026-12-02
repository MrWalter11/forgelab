import json, os, sys, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
R = '/home/claude/work/render_hr'; SIM = '/home/claude/work/www_hr/photos'; BR = '/home/claude/forgelab'
OUT = '/home/claude/work/posts'; TMP = '/home/claude/work/tmp'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT); os.makedirs(TMP, exist_ok=True)
meta = {x['photo']: x for x in json.load(open(f'{R}/meta.json'))}
posts = json.load(open(sys.argv[1]))
CSS = open('/home/claude/scripts/slide.css').read()

def up(src, w, h, name):
    im = Image.open(src).convert('RGB')
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    p = f'{TMP}/{name}.png'; im.crop((l, t, l + w, t + h)).save(p); return 'file://' + p

def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">{body}</div></body></html>'
LOGO = 'file://' + BR + '/brand/forgelab-logo-esteso-trasparente.png'
SYM = 'file://' + BR + '/brand/forgelab-simbolo-trasparente.png'
def brand_slide(line):
    return page(f'<div class="brand"><img class="logo" src="{LOGO}"><div class="bl">{line}</div><div class="url">forgelab.tools · @forgelab.tools</div></div>')

def recipe_slides(p):
    x = meta[p['photo']]; ph = p['photo']; o = []
    land = Image.open(f'{SIM}/db_{ph}.jpg').width > Image.open(f'{SIM}/db_{ph}.jpg').height
    if land:
        img = up(f'{R}/{ph}.png', 960, 640, ph + 'a'); cls = 'land'
    else:
        img = up(f'{R}/{ph}.png', 760, 1140, ph + 'a'); cls = 'port'
    o.append(page(f'<div class="hero {cls}"><img src="{img}"></div><div class="foot"><div class="rn">{x["name"]}</div><div class="rs">{x["sim"]} · {p.get("tag","")}</div></div>'))
    if p.get('before'):
        if land:
            b = up(f'{SIM}/db_{ph}.jpg', 960, 560, ph + 'b'); a = up(f'{R}/{ph}.png', 960, 560, ph + 'c')
            o.append(page(f'<div class="ttl">Before / After</div><div class="ba v"><figure><img src="{b}"><figcaption>Before · original</figcaption></figure><figure><img src="{a}"><figcaption class="o">After · {x["name"]}</figcaption></figure></div>'))
        else:
            b = up(f'{SIM}/db_{ph}.jpg', 500, 750, ph + 'b'); a = up(f'{R}/{ph}.png', 500, 750, ph + 'c')
            o.append(page(f'<div class="ttl">Before / After</div><div class="ba"><figure><img src="{b}"><figcaption>Before · original</figcaption></figure><figure><img src="{a}"><figcaption class="o">After · {x["name"]}</figcaption></figure></div><div class="note">Same file, same light. Only the recipe changes.</div>'))
    if p.get('card'):
        rows = ''.join(f'<div class="row"><span>{k}</span><b>{v}</b></div>' for k, v in x['rows'])
        o.append(page(f'<div class="eyb">Recipe</div><div class="ct">{x["name"]}</div><div class="cs">{x["en"]}</div><div class="rows">{rows}</div><div class="cf">Free in the SimForge app</div>'))
    return o

def text_slides(p):
    o = []
    for i, sl in enumerate(p['slides']):
        if sl.get('cover'):
            o.append(page(f'<div class="cover"><img class="sym" src="{SYM}"><div class="eyb">{sl.get("eyb","")}</div><h1>{sl["h"]}</h1><p class="lead">{sl.get("p","")}</p><div class="swipe">Swipe →</div></div>'))
        else:
            icon = f'<img class="appic" src="file://{BR}/{sl["icon"]}">' if sl.get('icon') else (f'<div class="appic t">{sl["mono"]}</div>' if sl.get('mono') else '')
            items = ''.join(f'<li>{li}</li>' for li in sl.get('li', []))
            tag = f'<span class="tag">{sl["tag"]}</span>' if sl.get('tag') else ''
            o.append(page(f'<div class="tx"><div class="num">{i:02d}</div>{icon}<h2>{sl["h"]}</h2>{tag}<p>{sl.get("p","")}</p><ul>{items}</ul></div><div class="mark"><img src="{SYM}">FORGE <b>LAB</b></div>'))
    return o

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for n, p in enumerate(posts, 1):
        d = f'{OUT}/{n:02d}-{p["date"]}-{p["slug"]}'; os.makedirs(d)
        slides = recipe_slides(p) if p['kind'] in ('recipe', 'photo') else text_slides(p)
        slides.append(brand_slide(p.get('brand', 'A recipe on Monday, a tip on Wednesday,<br>a photo on Friday.')))
        for k, html in enumerate(slides, 1):
            f = f'{TMP}/s.html'; open(f, 'w').write(html)
            pg.goto('file://' + f); pg.wait_for_timeout(250)
            pg.screenshot(path=f'{d}/{k}.png'); Image.open(f'{d}/{k}.png').convert('RGB').save(f'{d}/{n:02d}-{k}.jpg', quality=93); os.remove(f'{d}/{k}.png')
        open(f'{d}/caption.txt', 'w').write(p['caption'])
        print(d, len(slides))
    b.close()
