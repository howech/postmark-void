import json, pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path("/home/claude/verne")
F = "file:///home/claude/fonts/"
eph = json.load(open(D / "eph.json"))

# hourly log rows (P.M.) : H, K, F, course, wind, weather, bar, ther
rows = [
    (1, "4", "2", "Various", "S.W.", "b.c.", "30.12", "78"),
    (2, "6", "4", "Various", "S.W.", "b.c.", "30.12", "79"),
    (3, "8", "", "S.E. by E.", "S.W.", "b.c.", "30.11", "79"),
    (4, "11", "4", "E. by N.", "S.W.", "b.", "30.10", "77"),
    (5, "12", "", "E. by N.", "S.W.", "b.", "30.10", "76"),
    (6, "12", "2", "E. by N.", "S.S.W.", "b.", "30.09", "75"),
    (7, "13", "", "E. by N.", "S.S.W.", "b.c.", "30.08", "74"),
    (8, "13", "4", "E. by N.", "S.S.W.", "b.c.", "30.08", "73"),
    (9, "", "", "", "", "", "", ""),
    (10, "", "", "", "", "", "", ""),
    (11, "", "", "", "", "", "", ""),
    (12, "", "", "", "", "", "", ""),
]
tr = "".join(
    f"<tr><td class=pr>{h}</td>" + "".join(f"<td class=hw>{v}</td>" for v in r) + "</tr>"
    for h, *r in rows)
eph_rows = "".join(
    f"<tr><td>{e['wd']}.</td><td>{e['d']}</td><td>{e['ra']}</td><td>{e['dec']}</td><td>{e['sd']}</td><td>{e['eq']}</td></tr>"
    for e in eph)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Fell';src:url('{F}IMFeENrm28P.ttf')}}
@font-face{{font-family:'FellI';src:url('{F}IMFeENit28P.ttf')}}
@font-face{{font-family:'Hand';src:url('{F}Meddon.ttf')}}
@font-face{{font-family:'Oswald';src:url('{F}Oswald.ttf');font-weight:200 700}}
@font-face{{font-family:'Special Elite';src:url('{F}SpecialElite-Regular.ttf')}}
html,body{{margin:0}}
body{{width:918px;height:618px;position:relative;overflow:hidden;background:#efe5cc;color:#1f3550;font-family:'Oswald'}}
/* ---- faint log page (background) ---- */
.log{{position:absolute;left:-26px;top:-4px;width:1000px;transform:rotate(-1.2deg);transform-origin:0 0;color:rgba(92,70,48,.28);font-family:'Fell'}}
.log h1{{margin:0 0 2px 46px;font-weight:400;font-size:21px;white-space:nowrap;letter-spacing:.5px}}
.log h1 .dt{{font-family:'Hand';font-size:22px;color:rgba(60,44,30,.30);margin-left:150px}}
.grid{{display:flex}}
table.lg{{border-collapse:collapse;margin-left:40px}}
table.lg th,table.lg td{{border:1px solid rgba(92,70,48,.30);height:41px;padding:0 4px;text-align:center;font-weight:400}}
table.lg th{{font-size:12px;height:40px;line-height:1.1}}
td.pr{{font-size:15px;width:22px}}
td.hw{{font-family:'Hand';font-size:15px;color:rgba(60,44,30,.30);white-space:nowrap}}
.rem{{width:470px;border:1px solid rgba(92,70,48,.30);border-left:none;position:relative}}
.rem .rh{{height:40px;border-bottom:1px solid rgba(92,70,48,.30);text-align:center;font-size:14px;line-height:40px;letter-spacing:3px}}
.rem p{{margin:0;padding:8px 14px 0;font-family:'Hand';font-size:15px;line-height:41px;color:rgba(60,44,30,.28)}}
.rem .ruled{{position:absolute;inset:40px 0 0 0;background:repeating-linear-gradient(to bottom,transparent 0 40px,rgba(92,70,48,.14) 40px 41px)}}
/* ---- almanac slip ---- */
.eph{{position:absolute;left:44px;top:150px;transform:rotate(1.4deg);padding:6px 10px 8px;background:rgba(240,231,207,.92);box-shadow:0 0 0 1px rgba(92,70,48,.16);color:rgba(92,70,48,.34);font-family:'Fell'}}
.eph .t1{{text-align:center;font-size:10.5px;letter-spacing:1.5px}}
.eph .t2{{text-align:center;font-family:'FellI';font-size:10px;margin-bottom:3px}}
.eph table{{border-collapse:collapse;font-size:10.5px}}
.eph th{{font-weight:400;font-family:'FellI';font-size:8.5px;line-height:1.05;padding:0 5px 2px;border-bottom:1px solid rgba(92,70,48,.30);vertical-align:bottom}}
.eph td{{padding:0 6px;text-align:right;white-space:nowrap;line-height:13px}}
.addrfade{{position:absolute;left:470px;top:70px;right:0;height:470px;backdrop-filter:blur(1.8px);background:rgba(239,229,204,.70);-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 28px,#000 430px,transparent 470px);mask-image:linear-gradient(to bottom,transparent 0,#000 28px,#000 430px,transparent 470px)}}
/* ---- USPS barcode clear zone: bottom 5/8 in from 1.25 in to right edge ---- */
.clear{{position:absolute;left:176px;right:0;bottom:0;height:126px;background:linear-gradient(to bottom,rgba(239,229,204,0),#efe5cc 18px);}}
.clear::before{{content:'';position:absolute;left:-18px;top:0;bottom:0;width:18px;background:linear-gradient(to right,rgba(239,229,204,0),#efe5cc)}}
/* ---- postcard furniture (as Dulcibella set) ---- */
.card{{position:absolute;left:9px;top:9px;width:900px;height:600px}}
.hdr{{position:absolute;left:0;right:0;top:34px;text-align:center;}} .hdr span{{background:rgba(239,229,204,.88);padding:0 4px 0 20px;font-weight:600;font-size:30px;letter-spacing:16px}}
.lbl{{position:absolute;top:90px;background:rgba(239,229,204,.88);padding:2px 6px;margin-left:-6px;font-weight:500;font-size:12px;letter-spacing:2.5px}}
.div{{position:absolute;left:470px;top:88px;bottom:104px;width:2px;background:#1f3550}}
.stamp{{position:absolute;right:48px;top:34px;width:96px;height:116px;box-sizing:border-box;border:2px dashed #1f3550;background:rgba(239,229,204,.85);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;font-weight:500;font-size:12px;letter-spacing:1.5px;line-height:1.35;text-align:center}}
.addr{{position:absolute;left:500px;top:250px;width:322px}}
.addr div{{height:54px;border-bottom:1.5px solid #1f3550}}
.cap{{position:absolute;left:150px;bottom:150px;width:auto;margin:0;padding:4px 6px;background:rgba(239,229,204,.9);font-family:'Special Elite';font-size:12px;line-height:17px;color:#2c3a4e}}
.foot span{{background:rgba(239,229,204,.9);padding:2px 6px;margin:0 -6px}} .foot{{position:absolute;left:156px;bottom:178px;display:flex;gap:18px;font-weight:500;font-size:12px;letter-spacing:1.6px}}
.qr{{position:absolute;left:40px;top:0;width:110px;background:#efe5cc;padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:110px;height:110px;display:block}}
</style></head><body>
<div class="log">
 <h1>LOG of the U.S. Steam Frigate <i style="font-family:'FellI'">Abraham Lincoln</i>, Commander Farragut, commanding.<span class="dt">Tuesday, July 2nd, 1867.</span></h1>
 <div class="grid">
  <table class="lg"><tr><th>H.</th><th>K.</th><th>F.</th><th style="width:96px">Courses.</th><th style="width:62px">Winds.</th><th>Wea-<br>ther.</th><th>Bar.</th><th>Ther.<br>Air.</th></tr>{tr}</table>
  <div class="rem"><div class="rh">REMARKS.</div><div class="ruled"></div>
   <p>From Meridian to 4. Moderate breezes from S.W. &amp; pleasant. At 1.30 received on board Prof. P. Aronnax, of the Museum of Paris, &amp; servant, as passengers by order of the Hon. Sec. of the Navy. Cast off from Brooklyn pier &amp; stood down the East River under steam, saluted by the forts. At 3 discharged the Pilot abreast the light vessel off Sandy Hook.</p>
   <p>From 4 to 8. Steaming along the coast of Long Island. At 8 lost sight of Fire Island light, bearing N.W. Fires urged; full speed.</p>
  </div>
 </div>
</div>
<div class="eph">
 <div class="t1">THE AMERICAN EPHEMERIS AND NAUTICAL ALMANAC. — JULY, 1867.</div>
 <div class="t2">The Sun, at Greenwich Apparent Noon.</div>
 <table><tr><th>Day of<br>the Week.</th><th>Day of<br>Month.</th><th>Apparent Right<br>Ascension. h m s</th><th>Apparent<br>Declination. ° ′ ″</th><th>Semi-<br>diameter. ′ ″</th><th>Equation of Time,<br>to be added. m s</th></tr>{eph_rows}</table>
</div>
<div class="addrfade"></div><div class="clear"></div>
<div class="card">
 <div class="hdr"><span>POST CARD</span></div>
 <div class="lbl" style="left:48px">THIS SPACE FOR CORRESPONDENCE</div>
 <div class="lbl" style="left:500px">NAME AND ADDRESS</div>
 <div class="div"></div>
 <div class="stamp">
  <svg width="34" height="40" viewBox="0 0 34 40" aria-hidden="true"><g fill="none" stroke="#1f3550" stroke-width="2" stroke-linecap="round"><circle cx="17" cy="5" r="3.2"/><path d="M17 8.5V36M9 14H25M4 25C5 32 11 36 17 36C23 36 29 32 30 25M1.5 27.5L4 25L7 27.5M27 27.5L30 25L32.5 27.5"/></g></svg>
  <span>PLACE<br>STAMP<br>HERE</span>
 </div>
 <div class="addr"><div></div><div></div><div></div><div></div></div>
 <p class="cap">Professor Aronnax's cabin.</p>
 <div class="foot"><span>U.S.S. ABRAHAM LINCOLN</span></div>
 <div class="qr"><img src="file:///home/claude/verne/qr.png" alt=""><span>READ THE BOOK!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.bottom='auto';cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.bottom='auto';ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""

(D / "back1.html").write_text(HTML)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 918, "height": 618}, device_scale_factor=2)
    pg.goto(f"file://{D/'back1.html'}")
    pg.wait_for_function("document.title==='done'")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(D / "1-Lincoln-back.png"))
    b.close()
print("ok")
