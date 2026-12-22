"""Turns index.html (the brief) into the-quantum-dream-brief.pdf. Run from the repo root. Needs playwright and Chrome."""
import asyncio,os,re,sys
from playwright.async_api import async_playwright
OUT=sys.argv[1] if len(sys.argv)>1 else 'the-quantum-dream-brief.pdf'
EXTRA='<style>.ref img{max-height:3.4in;object-fit:cover}.bubble img{max-height:2.3in;width:auto}.bubble{break-inside:avoid}.trio img{height:2.1in}.duo img{height:1.7in}.insp li{break-inside:avoid}#mirrorHint{display:none}.toggles{display:none!important}</style>'
s=open('index.html').read()
s=re.sub(r'<link[^>]*googleapis[^>]*>','',s)
s=s.replace('</head>',open('tools/printcss.html').read()+EXTRA+'</head>',1)
s=re.sub(r'(?s)<video.*?</video>','<img src="bubble.jpg" alt="">',s)
open('_print.html','w').write(s)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':672,'height':1000})
        await pg.goto('file://'+os.path.abspath('_print.html')); await pg.wait_for_timeout(800)
        await pg.evaluate('document.fonts.ready'); await pg.evaluate('window.__fire && window.__fire()'); await pg.wait_for_timeout(1250)
        await pg.emulate_media(media='screen')
        await pg.pdf(path=OUT,prefer_css_page_size=True,print_background=True); await b.close()
asyncio.run(main()); os.remove('_print.html')
