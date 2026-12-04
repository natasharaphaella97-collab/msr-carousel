import sys, json, asyncio, urllib.parse
from playwright.async_api import async_playwright
async def main(target, pts, queries):
    res={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",headless=True,args=["--no-sandbox"])
        for name,lat,lng in pts:
            ctx=await b.new_context(locale="id-ID",geolocation={"latitude":lat,"longitude":lng},permissions=["geolocation"],viewport={"width":1200,"height":900})
            pg=await ctx.new_page()
            for q in queries:
                try:
                    await pg.goto(f"https://www.google.com/maps/search/{urllib.parse.quote_plus(q)}/@{lat},{lng},14z?hl=id",timeout=45000)
                    await pg.wait_for_selector('div[role="feed"] a[aria-label]',timeout=15000)
                    feed=pg.locator('div[role="feed"]')
                    for _ in range(3):
                        await feed.evaluate("e=>e.scrollBy(0,3000)"); await pg.wait_for_timeout(1200)
                    names=await pg.eval_on_selector_all('div[role="feed"] a[aria-label]',"els=>els.map(e=>e.getAttribute('aria-label'))")
                    pos=next((i+1 for i,x in enumerate(names[:20]) if target in (x or '').lower()),None)
                except Exception as e: pos='ERR'
                res.setdefault(q,{})[name]=pos
            await ctx.close()
        await b.close()
    print(json.dumps(res))
cfg=json.loads(sys.argv[1]); asyncio.run(main(cfg['t'],cfg['pts'],cfg['q']))
