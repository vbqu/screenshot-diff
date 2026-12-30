"""Offline integration checks for BlinkDelta by vbqu."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    p = browser.new_page(offline=True, timezone_id="Europe/Prague",
                         viewport={"width": 1180, "height": 830})
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.set_default_timeout(4000)
    p.goto(Path(__file__).resolve().with_name("index.html").as_uri())
    assert not errors, errors
    if os.getenv("SCREENSHOT"):
        p.screenshot(path="preview.png", full_page=True)
    p.set_viewport_size({"width": 360, "height": 800})
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    def out():
        return p.input_value("#out")

    import base64
    def load(field,width,color):
        url=p.evaluate("""([width,color])=>{
            const c=document.createElement('canvas')
            c.width=width;c.height=1
            const g=c.getContext('2d')
            g.fillStyle=color;g.fillRect(0,0,1,1)
            return c.toDataURL()
        }""",[width,color])
        p.set_input_files(field,dict(name='sample.png',mimeType='image/png',
                                    buffer=base64.b64decode(url.split(',')[1])))
    load('#before',2,'black')
    load('#after',3,'red')
    p.get_by_text('Dimensions differ.',exact=False).wait_for()
    load('#after',2,'red')
    p.get_by_text('50.00%',exact=True).wait_for()
    p.focus('#limit')
    p.keyboard.press('End')
    assert p.inner_text('#ratio')=='0.00%'
    p.keyboard.press('Home')
    assert p.inner_text('#ratio')=='50.00%'
    p.click('#toggle')
    with p.expect_download() as save:
        p.click('#export')
    data=save.value.path().read_bytes()
    assert data.startswith(b'\x89PNG') and int.from_bytes(data[16:20],'big')==2

    assert not errors, errors
    browser.close()
    print("BlinkDelta passed")
