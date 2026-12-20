import asyncio, sys, os
from playwright.async_api import async_playwright
D=sys.argv[1]; SRC="file://"+os.path.join(D,"site.html"); O=os.path.join(D,"shots")
CSS=".price,.pr,.big-add,.bar,.cartbtn b{visibility:hidden!important}.card{opacity:1!important;transform:none!important}header{display:none!important}*{animation-play-state:paused!important}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    pg=await b.new_page(viewport={"width":1240,"height":900},device_scale_factor=2)
    await pg.goto(SRC); await pg.add_style_tag(content=CSS); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(1500)
    for sel,n in ((".b.logo-big","b-logo"),(".b.cols","b-cols"),(".b.type","b-type"),(".b.use","b-use"),(".photo","b-photo")):
      el=await pg.query_selector(sel); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300); await el.screenshot(path=f"{O}/{n}.png")
    pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=3,is_mobile=True,has_touch=True)
    await pg.goto(SRC); await pg.add_style_tag(content=".price,.pr,.big-add,.bar,.cartbtn b{visibility:hidden!important}.card{opacity:1!important;transform:none!important}"); await pg.wait_for_timeout(1500)
    await pg.evaluate("window.scrollTo(0, document.querySelector('#menu').offsetTop-62)"); await pg.wait_for_timeout(1200)
    await pg.screenshot(path=f"{O}/m-menu.png")
    await pg.evaluate("document.querySelector('#tabs [data-c=drinks]').click()"); await pg.wait_for_timeout(300)
    await pg.evaluate("window.scrollTo(0, document.querySelector('#menu').offsetTop+40)"); await pg.wait_for_timeout(1500)
    await pg.screenshot(path=f"{O}/m-drinks.png")
    await b.close()
asyncio.run(main())
