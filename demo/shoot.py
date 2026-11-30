# Takes full-page screenshots of the live testnet pages for the demo video.
import sys
from playwright.sync_api import sync_playwright

B = "https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1"
H = "g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7"
P = "g1r5v0d73x7umwfx2kefvu90hmzrrthjnjrxhpm5"
A = "g1r659fg4tx0raddujl282j7jgqglc3f5g68s5va"
pages = dict(
    home=B,
    addr_h=f"{B}:addr/{H}",
    addr_p=f"{B}:addr/{P}",
    addr_a=f"{B}:addr/{A}",
    pair=f"{B}:pair/{H}/{P}",
    entry1=f"{B}:entry/1",
    entry2=f"{B}:entry/2",
    entry3=f"{B}:entry/3",
    help_record=f"{B}$help&func=Record",
    source=f"{B}$source&file=ledger.gno",
)
want = sys.argv[1:] or list(pages)
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = br.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=1, color_scheme="light")
    pg = ctx.new_page()
    for name in want:
        pg.goto(pages[name], wait_until="networkidle")
        pg.wait_for_timeout(800)
        pg.screenshot(path=f"demo/raw/{name}.png", full_page=True)
        print(name, "ok")
    br.close()
