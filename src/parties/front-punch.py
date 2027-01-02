import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
HTML=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Gar';src:url('{F}EBGaramond.ttf');font-weight:400 800}}
@font-face{{font-family:'GarI';src:url('{F}EBGaramond-Italic.ttf');font-weight:400 800}}
html,body{{margin:0}}
body{{width:918px;height:618px;position:relative;overflow:hidden;background:url('file://{D}/punch-art.png') 0 0/918px 618px}}
.cap{{position:absolute;left:104px;top:22px;color:#f4ecd8;text-shadow:0 0 3px rgba(30,18,8,.85),0 1px 2px rgba(30,18,8,.9)}}
.l1{{font-family:'Gar';font-weight:600;font-size:15px;letter-spacing:2.6px}}
.l2{{font-family:'GarI';font-style:italic;font-size:14px;letter-spacing:.3px;margin-top:-1px}}
@font-face{{font-family:'Fell';src:url('{F}IMFeENrm28P.ttf')}}
@font-face{{font-family:'FellI';src:url('{F}IMFeENit28P.ttf')}}
.rx{{position:absolute;right:30px;top:203px;width:262px;text-align:left;color:#f4ecd8;text-shadow:0 0 3px rgba(30,18,8,.95),0 0 7px rgba(30,18,8,.8),0 1px 2px rgba(30,18,8,.95)}}
.rx .t{{font-family:'Gar';font-weight:600;font-size:13px;letter-spacing:2.2px}}
.rx .s{{font-family:'GarI';font-style:italic;font-size:12.5px;margin:0 0 5px}}
.rx .e{{font-family:'GarI';font-style:italic;font-size:12.5px;margin-top:5px}}
.rx .i{{font-family:'GarI';font-style:italic;font-size:13.5px;line-height:15px}}
</style></head><body>
<div class="cap"><div class="l1">ADMIRAL RUSSELL’S PUNCH, 1694</div><div class="l2">A garden in Cádiz, on Christmas Day.</div></div>
<div class="rx"><div class="t">A RECEIPT FOR PUNCH.</div><div class="s">To be made in the fountain.</div>
<div class="i">Six butts of water.<br>Half a hogshead of strong mountain Malaga.<br>Two hundred gallons of brandy.<br>Six hundred weight of sugar.<br>Twelve thousand lemons.<br>Nutmegs in proportion.</div>
<div class="e">Serve from a small boat, with a boy in it.</div>
</div>
<script>document.fonts.ready.then(()=>document.title='done')</script></body></html>"""
(D/"front-maelstrom.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'front-maelstrom.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"punch-front.png")); b.close()
