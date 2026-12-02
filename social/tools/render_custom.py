import sys, json, base64, subprocess, time
from playwright.sync_api import sync_playwright
www, recipe_photo, out = sys.argv[1], sys.argv[2], sys.argv[3]; names = sys.argv[4:]
srv = subprocess.Popen([sys.executable,'-m','http.server','8766','--bind','127.0.0.1'], cwd=www, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = b.new_page(); pg.goto('http://127.0.0.1:8766/index.html', wait_until='load'); pg.wait_for_timeout(1500)
        res = pg.evaluate('''async ([rp, names]) => {
          const it = COLLECTION.items.find(x => x.photo === rp); const r = normalize({ ...it.r }); const out = {};
          for (const n of names) {
            const img = new Image(); img.src = 'in/' + n + '.jpg'; await img.decode();
            const cv = await renderRecipeOn(img, r, 4000); out[n] = cv.toDataURL('image/png');
          } return out; }''', [recipe_photo, names])
        b.close()
finally:
    srv.terminate()
for n, d in res.items(): open(f'{out}/{n}.png','wb').write(base64.b64decode(d.split(',')[1]))
print('ok', list(res))
