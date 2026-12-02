import sys, json, base64, subprocess, time, os
from playwright.sync_api import sync_playwright
www, out = sys.argv[1], sys.argv[2]
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765', '--bind', '127.0.0.1'], cwd=www, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = b.new_page()
        pg.on('console', lambda m: print('console:', m.text) if m.type in ('error','warning') else None)
        pg.goto('http://127.0.0.1:8765/index.html', wait_until='load')
        pg.wait_for_timeout(1500)
        res = pg.evaluate('''async () => {
          try { LANG = 'en'; } catch(e) {}
          const out = [];
          for (let i = 0; i < COLLECTION.items.length; i++) {
            const it = COLLECTION.items[i];
            const img = await collectionImage(i, 'db');
            const r = normalize({ ...it.r });
            const cv = await renderRecipeOn(img, r, 4000);
            out.push({ i, photo: it.photo, cat: it.cat, name: r.name, en: it.en, it: it.it, sim: dbSimName(r),
              rows: recipeRows(r).map(x => [x[1], x[2]]), r, gl: Preview.available,
              data: cv.toDataURL('image/png') });
          }
          return out;
        }''')
        b.close()
finally:
    srv.terminate()
os.makedirs(out, exist_ok=True)
meta = []
for x in res:
    d = x.pop('data'); open(f"{out}/{x['photo']}.png", 'wb').write(base64.b64decode(d.split(',')[1])); meta.append(x)
json.dump(meta, open(f'{out}/meta.json', 'w'), ensure_ascii=False, indent=1)
print(len(meta), 'gl=', meta[0]['gl'])
