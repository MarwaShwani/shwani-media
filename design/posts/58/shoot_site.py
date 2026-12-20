# Screenshots of the Alien Burger site for posts 58-60 (prices hidden). Usage: python3 shoot_site.py <dir with site.html>; then convert shots/*.png to JPG in assets/alien-burger/.
import asyncio, sys, os
from playwright.async_api import async_playwright
D=sys.argv[1]; SRC="file://"+os.path.join(D,"site.html"); O=os.path.join(D,"shots")
HIDE="<style>.price,.pr,.big-add,.bar,.cartbtn b{visibility:hidden!important}.card{opacity:1!important;transform:none!important}</style>"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    # phone
    pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=3,is_mobile=True,has_touch=True)
    await pg.goto(SRC); await pg.add_style_tag(content=HIDE[7:-8]); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(1500)
    await pg.screenshot(path=f"{O}/m-hero.png")
    await pg.evaluate("document.querySelector('#menu').scrollIntoView()"); await pg.wait_for_timeout(1200)
    await pg.screenshot(path=f"{O}/m-menu.png")
    await pg.evaluate("window.scrollBy(0,700)"); await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{O}/m-menu2.png")
    await pg.evaluate("document.querySelector('.card[data-id=classic]').click()"); await pg.wait_for_timeout(2600)
    await pg.screenshot(path=f"{O}/m-detail.png")
    await pg.evaluate("document.querySelector('#exp').click()"); await pg.wait_for_timeout(1200)
    await pg.evaluate("document.querySelector('#ds .hot[data-k=\"2\"]').click()"); await pg.wait_for_timeout(800)
    await pg.screenshot(path=f"{O}/m-explode.png")
    await pg.evaluate("document.querySelector('[data-close]').click()")
    await pg.evaluate("document.querySelector('.card[data-id=twister]').click()"); await pg.wait_for_timeout(2600)
    await pg.screenshot(path=f"{O}/m-twister.png")
    await pg.evaluate("document.querySelector('[data-close]').click()")
    await pg.evaluate("document.querySelector('#brand').scrollIntoView()"); await pg.wait_for_timeout(900)
    await pg.screenshot(path=f"{O}/m-brand.png")
    # desktop
    pg=await b.new_page(viewport={"width":1440,"height":900},device_scale_factor=2)
    await pg.goto(SRC); await pg.add_style_tag(content=HIDE[7:-8]); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(1500)
    await pg.screenshot(path=f"{O}/d-hero.png")
    await pg.evaluate("document.querySelector('.card[data-id=classic]').click()"); await pg.wait_for_timeout(2600)
    await pg.evaluate("document.querySelector('#exp').click()"); await pg.wait_for_timeout(1200)
    await pg.screenshot(path=f"{O}/d-detail.png")
    await pg.evaluate("document.querySelector('[data-close]').click()")
    br=await pg.query_selector('.bgrid'); await br.scroll_into_view_if_needed(); await pg.wait_for_timeout(600)
    await br.screenshot(path=f"{O}/d-brand.png")
    # trifold native
    await pg.add_style_tag(content=".tri{transform:none!important}.sheetwrap{height:794px!important;width:1123px!important;border-radius:0!important}.paper .wrap{max-width:none}")
    await pg.wait_for_timeout(500)
    for k in ("triOut","triIn"):
      el=await pg.query_selector('#'+k); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(400)
      await el.screenshot(path=f"{O}/{k}.png")
    await b.close()
asyncio.run(main())
