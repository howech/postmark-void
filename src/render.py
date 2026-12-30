import re, sys, pathlib
from playwright.sync_api import sync_playwright

SRC = pathlib.Path("/home/claude/pc/project")
OUT = pathlib.Path("/home/claude/render/out")
OUT.mkdir(parents=True, exist_ok=True)
FONTS = "/home/claude/fonts"

FONT_CSS = f"""
@font-face{{font-family:'Alfa Slab One';src:url('file://{FONTS}/AlfaSlabOne-Regular.ttf')}}
@font-face{{font-family:'Pinyon Script';src:url('file://{FONTS}/PinyonScript-Regular.ttf')}}
@font-face{{font-family:'Special Elite';src:url('file://{FONTS}/SpecialElite-Regular.ttf')}}
"""

CARDS = {
    "Arkham": "Main", "Innsmouth": "Innsmouth", "Dunwich": "Dunwich", "Kingsport": "Kingsport",
    "Rlyeh": "Rlyeh", "Antarctica": "Antarctica", "Ulthar": "Ulthar", "Yuggoth": "Yuggoth",
}

def to_html(src: str, edge: str) -> str:
    s = re.sub(r'<script src="./support.js"></script>', '', src)
    s = re.sub(r'<script type="text/x-dc".*?</script>', '', s, flags=re.S)
    s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^"]*">', '', s)
    s = s.replace('<x-dc>', '').replace('</x-dc>', '').replace('<helmet>', '').replace('</helmet>', '')
    page_css = (f"<style>{FONT_CSS} html,body{{margin:0;background:{edge}}}"
                f" body{{width:918px;height:618px;padding:9px;box-sizing:border-box}}</style>")
    return s.replace('</head>', page_css + '</head>')

def edge_color(src: str) -> str:
    m = re.search(r'height: 600px; box-sizing: border-box;[^"]*?background: (#[0-9a-fA-F]{6})', src)
    return m.group(1)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 918, "height": 618}, device_scale_factor=2)
    for name, front in CARDS.items():
        for side, fname in (("front", f"{front}.dc.html"), ("back", f"{name}-back.dc.html")):
            src = (SRC / fname).read_text()
            html = to_html(src, edge_color(src))
            tmp = OUT / f"_{name}-{side}.html"
            tmp.write_text(html)
            pg.goto(f"file://{tmp}")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f"{name}-{side}.png"))
            print("rendered", name, side)
    b.close()
