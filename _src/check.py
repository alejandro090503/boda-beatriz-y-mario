import asyncio
from playwright.async_api import async_playwright
from PIL import Image
SIL="HTMLMediaElement.prototype.play=function(){this.muted=true;this.pause();return Promise.resolve();};document.querySelectorAll('audio,video').forEach(m=>{m.muted=true;m.pause();});"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    pg=await b.new_page(viewport={'width':375,'height':812},device_scale_factor=1)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    await pg.add_init_script(SIL)
    await pg.goto('http://127.0.0.1:8765/index.html');await pg.evaluate(SIL)
    await pg.wait_for_timeout(1500);await pg.screenshot(path='_src/s0.png')
    await pg.mouse.click(187,400);await pg.wait_for_timeout(14500)
    r=await pg.evaluate("""(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,env:(document.getElementById('zhEnv2')?getComputedStyle(document.getElementById('zhEnv2')).display:'gone'),glints:document.querySelectorAll('.glint').length,specks:document.querySelectorAll('.petal').length,h:document.body.scrollHeight}))()""")
    print(r,errs[:5])
    H=r['h']
    for y in range(0,H,700):
      await pg.evaluate(f'scrollTo(0,{y})');await pg.wait_for_timeout(250)
    await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(400)
    await pg.evaluate("document.querySelectorAll('.rv,.stagger-child').forEach(e=>{e.style.opacity=1;e.style.transform='none';e.style.visibility='visible'})")
    await pg.screenshot(path='_src/full.png',full_page=True)
    await b.close()
  im=Image.open('_src/full.png');w,h=im.size;n=5;seg=h//n+1
  cols=[im.crop((0,i*seg,w,min(h,(i+1)*seg))).resize((300,int(seg*300/w))) for i in range(n)]
  sh=Image.new('RGB',(310*n,cols[0].size[1]),'white')
  for i,c in enumerate(cols): sh.paste(c,(i*310,0))
  sh.save('_src/hoja.jpg',quality=70);print(sh.size)
asyncio.run(main())
