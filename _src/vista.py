import asyncio,subprocess,sys
SRV=subprocess.Popen([sys.executable,'-m','http.server','8777','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,cwd='.')
import time;time.sleep(1.5)
from playwright.async_api import async_playwright
from PIL import Image
SIL="HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve();};document.querySelectorAll('audio,video').forEach(m=>{m.muted=true;m.pause();});"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':375,'height':812},device_scale_factor=1)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.add_init_script(SIL);await pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');await pg.evaluate(SIL)
    await pg.wait_for_timeout(1500);await pg.mouse.click(187,400);await pg.wait_for_timeout(14500)
    await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(600)
    await pg.screenshot(path='_src/v1.png')
    await pg.evaluate("document.getElementById('amor').scrollIntoView()")
    await pg.evaluate("document.querySelectorAll('.rv').forEach(e=>{e.style.opacity=1;e.style.transform='none'})");await pg.wait_for_timeout(800)
    await pg.screenshot(path='_src/v2.png')
    print(await pg.evaluate("document.documentElement.scrollWidth"),errs)
    await b.close()
try: asyncio.run(main())
finally: SRV.terminate()
a=Image.open('_src/v1.png');c=Image.open('_src/v2.png');s=Image.new('RGB',(750,812));s.paste(a,(0,0));s.paste(c,(375,0));s.save('_src/v.png')
