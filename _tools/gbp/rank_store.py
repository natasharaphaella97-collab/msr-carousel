import asyncio,urllib.parse,sys,json
from playwright.async_api import async_playwright
cfg=json.load(open('/home/claude/msr-carousel/_tools/gbp/grid_config.json'))
async def main(store):
  c=cfg[store]; name,lat,lng=c['pts'][0]; t=c['t']; res={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",headless=True,args=["--no-sandbox"])
    ctx=await b.new_context(locale="id-ID",geolocation={"latitude":lat,"longitude":lng},permissions=["geolocation"],viewport={"width":1200,"height":900})
    pg=await ctx.new_page()
    for q in c['q']:
      pos='ERR'
      for attempt in range(2):
        try:
          await pg.goto(f"https://www.google.com/maps/search/{urllib.parse.quote_plus(q)}/@{lat},{lng},14z?hl=id",timeout=45000)
          await pg.wait_for_selector('div[role="feed"] a[aria-label]',timeout=15000)
          feed=pg.locator('div[role="feed"]')
          for _ in range(5):
            await feed.evaluate("e=>e.scrollBy(0,3000)"); await pg.wait_for_timeout(1000)
          names=[x for x in await pg.eval_on_selector_all('div[role="feed"] a[aria-label]',"els=>els.map(e=>e.getAttribute('aria-label'))") if x and not x.startswith('Kunjungi situs')]
          pos=next((i+1 for i,x in enumerate(names[:40]) if t in (x or '').lower()),None)
          if pos is None: pos=f">{min(len(names),40)}"
          break
        except Exception as e:
          # single-place page? check title
          try:
            h=await pg.locator('h1').first.inner_text(timeout=3000)
            pos= 1 if t in h.lower() else f'single:{h}'
            break
          except: pos='ERR'
      res[q]=pos
    await b.close()
  json.dump(res,open(f'rank_{store}.json','w'),ensure_ascii=False)
  print(store,res,flush=True)
asyncio.run(main(sys.argv[1]))
