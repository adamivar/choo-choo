import asyncio
from playwright.async_api import async_playwright
svg=open('/home/claude/pwa_src/icon.svg').read()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,z,k in [('icon-192',192,1),('icon-512',512,1),('icon-maskable',512,.8),('apple-touch-icon',180,1)]:
      pg=await b.new_page(viewport={'width':z,'height':z})
      await pg.set_content(f"<style>body{{margin:0;background:#8fd56c;overflow:hidden}}svg{{width:{z*k}px;height:{z*k}px;position:absolute;left:{z*(1-k)/2}px;top:{z*(1-k)/2}px;overflow:visible}}</style>"+svg)
      await pg.screenshot(path=f'/home/claude/pwa/{n}.png');await pg.close()
    await b.close()
asyncio.run(main())
