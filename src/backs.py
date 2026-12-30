import pathlib
from PIL import Image, ImageOps, ImageFilter
from playwright.sync_api import sync_playwright

IMG = pathlib.Path("/home/claude/gutenberg-dl/x/images")
OUT = pathlib.Path("/home/claude/riddle/backs")
OUT.mkdir(exist_ok=True)
W, H = 1836, 1236  # 6.12 x 4.12 in at 300 dpi, incl. bleed
PAPER = (239, 229, 204)
INK = (96, 80, 58)
STRENGTH = 0.30  # how dark the map prints (0 = invisible, 1 = full ink)

CARDS = [
    ("Flensburg", "mapa.jpg", (1060, 110, 1500, 403), "#8a2e22",
     "FLENSBURG — where Carruthers first came aboard the Dulcibella. Map: General Map to illustrate the cruise of the Dulcibella, 1903."),
    ("KaiserWilhelmKanal", "mapa.jpg", (1080, 200, 1500, 480), "#8a2e22",
     "KAISER-WILHELM-KANAL — the short cut from the Baltic to the Elbe. Map: General Map to illustrate the cruise of the Dulcibella, 1903."),
    ("Elbe", "charta.jpg", (330, 0, 941, 407), "#8a2e22",
     "THE ELBE — Cuxhaven, Neuwerk and the great estuaries. Chart A, from Admiralty Chart No. 407, 1903."),
    ("FrisianSands", "charta.jpg", (0, 120, 600, 520), "#8a2e22",
     "THE FRISIAN SANDS — the track of the Dulcibella and the point of her stranding. Chart A, 1903."),
    ("Norderney", "chartb.jpg", (500, 0, 1026, 351), "#8a2e22",
     "NORDERNEY — the island town, its harbour and the Riff Gat. Chart B, Juist, Memmert and part of Norderney, 1903."),
    ("Memmert", "sketch.jpg", (53, 0, 947, 596), "#8a2e22",
     "MEMMERT — the salvage depot, with Carruthers's track to the office window. Sketch from the 1903 edition."),
    ("Fog", "chartb.jpg", (0, 0, 1026, 684), "#8a2e22",
     "THE WATTS — the dinghy's course through the fog from Norderney to Memmert. Chart B, 1903."),
    ("Wangerooge", "mapb.jpg", (380, 0, 1014, 423), "#8a2e22",
     "WANGEROOGE — the eastern islands, Bensersiel and the Jade. Map B, East Friesland, 1903."),
]

def faint_map(src, box, dst):
    im = Image.open(IMG / src).convert("L").crop(box)
    im = im.resize((W, H), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.2)) if src == "mapa.jpg" else im.filter(ImageFilter.UnsharpMask(radius=2, percent=60))
    s = 0.22 if src == "mapa.jpg" else STRENGTH
    dark = ImageOps.invert(im)  # 0 = paper, 255 = full ink
    a = dark.point(lambda v: int(v * s))
    base = Image.new("RGB", (W, H), PAPER)
    ink = Image.new("RGB", (W, H), INK)
    out = Image.composite(ink, base, a)
    from PIL import ImageDraw
    # clear zone in px at 300dpi incl. 0.06in bleed: bottom 0.625in+bleed, from x = bleed+1.25in to right edge
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    top = H - int((0.625 + 0.06) * 300) - 24
    d.rectangle([int((0.06 + 1.25) * 300) - 24, top, W, H], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14))
    Image.composite(base, out, m).save(dst)

HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Oswald';src:url('file:///home/claude/fonts/Oswald.ttf');font-weight:200 700}}
@font-face{{font-family:'Special Elite';src:url('file:///home/claude/fonts/SpecialElite-Regular.ttf')}}
html,body{{margin:0}}
body{{width:918px;height:618px;position:relative;overflow:hidden;color:#1f3550;font-family:'Oswald'}}
.map{{position:absolute;inset:0;width:918px;height:618px}}
.card{{position:absolute;left:9px;top:9px;width:900px;height:600px}}
.hdr{{position:absolute;left:0;right:0;top:34px;text-align:center;}} .hdr span{{background:rgba(239,229,204,.88);padding:0 4px 0 20px;font-weight:600;font-size:30px;letter-spacing:16px}}
.lbl{{position:absolute;top:90px;background:rgba(239,229,204,.88);padding:2px 6px;margin-left:-6px;font-weight:500;font-size:12px;letter-spacing:2.5px}}
.div{{position:absolute;left:470px;top:88px;bottom:104px;width:2px;background:#1f3550}}
.stamp{{position:absolute;right:48px;top:34px;width:96px;height:116px;box-sizing:border-box;border:2px dashed #1f3550;background:rgba(239,229,204,.75);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;font-weight:500;font-size:12px;letter-spacing:1.5px;line-height:1.35;text-align:center}}
.addr{{position:absolute;left:500px;top:250px;width:352px}}
.addr div{{height:54px;border-bottom:1.5px solid #1f3550}}
.cap{{position:absolute;left:150px;bottom:104px;width:292px;margin:0;padding:4px 6px;background:rgba(239,229,204,.88);font-family:'Special Elite';font-size:12px;line-height:17px;color:#2c3a4e}}
.foot span{{background:rgba(239,229,204,.88);padding:2px 6px;margin:0 -6px}} .foot{{position:absolute;left:156px;bottom:178px;display:flex;gap:18px;font-weight:500;font-size:12px;letter-spacing:1.6px}}
.qr{{position:absolute;left:36px;top:0;width:110px;background:#efe5cc;padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:110px;height:110px;display:block}}
</style></head><body>
<img class="map" src="file://{map}">
<div class="card">
<div class="hdr"><span>POST CARD</span></div>
<div class="lbl" style="left:48px">THIS SPACE FOR CORRESPONDENCE</div>
<div class="lbl" style="left:500px">NAME AND ADDRESS</div>
<div class="div"></div>
<div class="stamp">
<svg width="40" height="38" viewBox="0 0 40 38" aria-hidden="true"><g fill="none" stroke="#1f3550" stroke-width="2" stroke-linejoin="round"><path d="M4 28 H36 L32 34 H8 Z"/><path d="M17 26 V3 L30 24 Z"/><path d="M15 25 L15 7 L6 24 Z"/><path d="M32 26 V12 L37 24 Z"/></g></svg>
<span>PLACE<br>STAMP<br>HERE</span>
</div>
<div class="addr"><div></div><div></div><div></div><div></div></div>
<p class="cap">{cap}</p>
<div class="foot"><span>THE VOYAGE OF THE DULCIBELLA · {n} OF 8</span></div>
<div class="qr"><img src="file:///home/claude/riddle/qr.png" alt=""><span>READ THE BOOK!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const f=document.querySelector('.foot span').getBoundingClientRect();const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top=(f.top-c.top+4.5-110*4/37)+'px';}});</script>
</body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 918, "height": 618}, device_scale_factor=2)
    for i, (name, src, box, _, cap) in enumerate(CARDS, 1):
        mp = OUT / f"_{name}-map.png"
        faint_map(src, box, mp)
        hp = OUT / f"_{name}.html"
        hp.write_text(HTML.format(map=mp, cap=cap, n=i))
        pg.goto(f"file://{hp}")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(250)
        pg.screenshot(path=str(OUT / f"{name}-back.png"))
        print("done", name)
    b.close()
