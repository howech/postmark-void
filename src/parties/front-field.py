import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
HTML=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Gar';src:url('{F}EBGaramond.ttf');font-weight:400 800}}
@font-face{{font-family:'GarI';src:url('{F}EBGaramond-Italic.ttf');font-weight:400 800}}
html,body{{margin:0}}
body{{width:918px;height:618px;position:relative;overflow:hidden;background:url('file://{D}/field-art.png') 0 0/918px 618px}}
.cap{{position:absolute;right:40px;bottom:24px;text-align:right;color:#f4ecd8;text-shadow:0 0 3px rgba(30,18,8,.85),0 1px 2px rgba(30,18,8,.9)}}
.l1{{font-family:'Gar';font-weight:600;font-size:15px;letter-spacing:2.6px}}
.l2{{font-family:'GarI';font-style:italic;font-size:14px;letter-spacing:.3px;margin-top:-1px}}
</style></head><body>
<div class="cap"><div class="l1">THE FIELD OF THE CLOTH OF GOLD, 1520</div><div class="l2">The English camp at Guînes, and the dragon.</div></div>
<script>document.fonts.ready.then(()=>document.title='done')</script></body></html>"""
(D/"front-field.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'front-field.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"field-front.png")); b.close()
