import sys, json, base64, subprocess, time, shutil, os
from playwright.sync_api import sync_playwright
www='/home/claude/simforge/www'
os.makedirs(www+'/in',exist_ok=True); shutil.copy('/home/claude/sfvid/www_in/roma_orig.jpg', www+'/in/roma_orig.jpg')
R={"name":"Roma","simulation":"classic-neg","monoFilter":"std","wc":0,"mg":0,"highlight":0.5,"shadow":1.5,"color":2,"cce":"weak","ccfxb":"strong","wb":"auto","kelvin":5500,"wbRed":3,"wbBlue":-2,"dr":"200","grain":"off","grainSize":"small","sharpness":1,"clarity":2,"nr":0,"iso":"auto-6400","expThirds":0}
srv = subprocess.Popen([sys.executable,'-m','http.server','8767','--bind','127.0.0.1'], cwd=www, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg = b.new_page(); pg.goto('http://127.0.0.1:8767/index.html', wait_until='load'); pg.wait_for_timeout(1500)
        d = pg.evaluate('''async (rr) => { const r = normalize(rr);
            const img = new Image(); img.src = 'in/roma_orig.jpg'; await img.decode();
            const cv = await renderRecipeOn(img, r, 4000); return cv.toDataURL('image/png'); }''', R)
        b.close()
finally:
    srv.terminate(); os.remove(www+'/in/roma_orig.jpg')
open('/home/claude/sfvid/www_in/roma_recipe.png','wb').write(base64.b64decode(d.split(',')[1])); print('ok')
