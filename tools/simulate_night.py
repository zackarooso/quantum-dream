import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page()
        pg.on('pageerror',lambda e:print('Error',e))
        await pg.goto('file://'+__import__('os').path.abspath('walkthrough.html')+''); await pg.wait_for_timeout(300)
        for per in (250,300):
            print(per, await pg.evaluate('''per=>{const S=window.__sim;S.per=per;const r={total:0,pool:0,tree:0,dawn:0,bar:0,building:0,at1030:0,at11:0};for(let k=0;k<20;k++){S.reset();while(S.t<23.2*60){S.step(.25);const c=s=>S.G.filter(g=>g.s===s).length;r.pool=Math.max(r.pool,c('pool')+c('door'));r.tree=Math.max(r.tree,c('tree'));r.dawn=Math.max(r.dawn,c('waking'));r.bar=Math.max(r.bar,c('morn'));r.building=Math.max(r.building,S.G.filter(g=>g.s!=='out').length);if(Math.abs(S.t-1350)<.01)r.at1030=Math.max(r.at1030,c('morn'));if(Math.abs(S.t-1380)<.01)r.at11=Math.max(r.at11,c('morn'));}r.total=S.total}return r}''',per))
        await b.close()
asyncio.run(main())
