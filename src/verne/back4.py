import json, pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path("/home/claude/verne")
F = "file:///home/claude/fonts/"
cdt = json.load(open(D / "cdt.json"))

# hourly log rows (P.M.) : H, K, F, course, wind, weather, bar, ther
cdt_rows = "".join(f"<tr><td>{r['d']}</td><td>{r['wd']}</td><td>{r['ra']}</td><td>{r['dec']}</td><td>{r['tm']}</td><td>{r['sd']}</td></tr>" for r in cdt)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Fell';src:url('{F}IMFeENrm28P.ttf')}}
@font-face{{font-family:'FellI';src:url('{F}IMFeENit28P.ttf')}}
@font-face{{font-family:'Playfair Display';src:url('{F}PlayfairItalic.ttf');font-style:italic;font-weight:400 900}}
@font-face{{font-family:'EB Garamond';src:url('{F}EBGaramond.ttf');font-weight:400 800}}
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
.cdt{{position:absolute;left:10px;top:12px;width:900px;transform:rotate(-0.8deg);transform-origin:0 0;color:rgba(92,70,48,.30);font-family:'Fell'}}
.rh3{{display:flex;justify-content:space-between;margin:0 0 4px 30px;font-size:13px;letter-spacing:2px;border-bottom:1px solid rgba(92,70,48,.25);padding-bottom:3px}}
.ttl{{text-align:center;font-size:20px;letter-spacing:4px;margin-top:4px}} .sub{{text-align:center;font-family:'FellI';font-size:14px;margin-bottom:6px}}
table.ct{{border-collapse:collapse;margin-left:30px;width:870px}} .ct th{{font-weight:400;font-family:'FellI';font-size:13px;line-height:1.1;border-top:1px solid rgba(92,70,48,.3);border-bottom:1px solid rgba(92,70,48,.3);padding:3px 4px}}
.ct td{{text-align:center;font-size:17px;height:27px;border-left:1px solid rgba(92,70,48,.14)}} .ct td:first-child{{border-left:none}}
.ws{{position:absolute;left:60px;top:120px;width:300px;padding:6px 12px 8px;transform:rotate(1.3deg);background:rgba(241,233,211,.93);box-shadow:0 0 0 1px rgba(92,70,48,.16);font-family:'Hand';color:rgba(50,38,26,.36);font-size:10.5px}}
.ws .w0{{font-size:10.5px;white-space:nowrap;margin-bottom:3px;border-bottom:1px solid rgba(92,70,48,.18)}} .ws .w1{{margin-top:8px}}
.ws .wr{{display:flex;justify-content:space-between;line-height:14.5px}} .ws .wr b{{font-weight:400;white-space:nowrap}}
.ws .ul b{{border-top:1px solid rgba(50,38,26,.3)}}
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
.stamp{{position:absolute;right:48px;top:34px;width:96px;height:116px;box-sizing:border-box;border:2px dashed #1f3550;background:rgba(239,229,204,.85);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-weight:500;font-size:12px;letter-spacing:1.5px;line-height:1.35;text-align:center}}
.addr{{position:absolute;left:500px;top:250px;width:322px}}
.addr div{{height:54px;border-bottom:1.5px solid #1f3550}}
.cap{{position:absolute;left:150px;bottom:150px;width:auto;margin:0;padding:4px 6px;background:rgba(239,229,204,.9);font-family:'Special Elite';font-size:12px;line-height:17px;color:#2c3a4e}}
.foot span{{background:rgba(239,229,204,.9);padding:2px 6px;margin:0 -6px}} .foot{{position:absolute;left:156px;bottom:178px;display:flex;gap:18px;font-weight:500;font-size:12px;letter-spacing:1.6px}}
.qr{{position:absolute;left:40px;top:0;width:110px;background:#efe5cc;padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:110px;height:110px;display:block}}
</style></head><body>
<div class="cdt">
 <div class="rh3"><span>148</span><span>CONNAISSANCE DES TEMPS POUR L'AN 1867.</span><span></span></div>
 <div class="ttl">NOVEMBRE 1867. — SOLEIL.</div>
 <div class="sub">Au midi moyen de Paris.</div>
 <table class="ct"><tr><th>Jours<br>du mois.</th><th>Jours de<br>la semaine.</th><th>Ascension<br>droite.<br>h &nbsp; m &nbsp; s</th><th>Déclinaison<br>australe.<br>° &nbsp; ′ &nbsp; ″</th><th>Temps moyen<br>au midi vrai.<br>h &nbsp; m &nbsp; s</th><th>Demi-<br>diamètre.<br>′ &nbsp; ″</th></tr>{cdt_rows}</table>
</div>
<div class="ws">
 <div class="w0">8 novembre 1867, à midi. — Hauteur méridienne du ☉.</div>
 <div class="wr"><span>Hauteur observée, bord inférieur</span><b>43° 15′ 53″</b></div>
 <div class="wr"><span>Dépression de l'horizon</span><b>- 3′ 03″</b></div>
 <div class="wr"><span>Réfraction moins parallaxe</span><b>- 0′ 57″</b></div>
 <div class="wr"><span>Demi-diamètre</span><b>+ 16′ 09″</b></div>
 <div class="wr ul"><span>Hauteur vraie du centre</span><b>43° 28′ 02″</b></div>
 <div class="wr"><span>Distance zénithale</span><b>46° 31′ 58″</b></div>
 <div class="wr"><span>Déclinaison australe</span><b>16° 24′ 57″</b></div>
 <div class="wr ul"><span>Latitude nord</span><b>30° 07′ 01″</b></div>
 <div class="w0 w1">Longitude par le chronomètre (Paris).</div>
 <div class="wr"><span>Temps moyen local au midi vrai</span><b>11h 43m 50s</b></div>
 <div class="wr"><span>Chronomètre de Paris</span><b>2h 34m 50s</b></div>
 <div class="wr ul"><span>Différence, en temps</span><b>9h 09m 00s</b></div>
 <div class="wr"><span>Longitude</span><b>137° 15′ E.</b></div>
</div>
<div class="addrfade"></div><div class="clear"></div>
<div class="card">
 <div class="hdr"><span>CARTE POSTALE</span></div>
 <div class="lbl" style="left:48px">CORRESPONDANCE</div>
 <div class="lbl" style="left:500px">ADRESSE</div>
 <div class="div"></div>
 <div class="stamp">
  <svg aria-hidden="true" viewBox="0 0 300 300" width="80" height="80"><defs><path id="st" d="M58.5 192.7 A101 101 0 1 1 241.5 192.7" fill="none"></path><path id="sb" d="M39.1 190.4 A118 118 0 0 0 260.9 190.4" fill="none"></path></defs><g fill="none" stroke="#1f3550"><circle cx="150" cy="150" r="142" stroke-width="3"></circle><circle cx="150" cy="150" r="134" stroke-width="1"></circle><circle cx="150" cy="150" r="88" stroke-width="1.5"></circle></g><text font-family="EB Garamond" font-weight="500" font-size="22" letter-spacing="7" fill="#1f3550"><textPath href="#st" startOffset="50%" text-anchor="middle">MOBILIS · IN · MOBILI</textPath></text>
<text font-family="EB Garamond" font-weight="500" font-size="14" letter-spacing="8" fill="#1f3550"><textPath href="#sb" startOffset="50%" text-anchor="middle">NAUTILUS</textPath></text>
<g fill="#1f3550"><path d="M66.6 233.4 l4 -4 l4 4 l-4 4z"></path><path d="M225.4 233.4 l4 -4 l4 4 l-4 4z"></path></g>
<text x="148" y="186" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="600" font-size="104" fill="#1f3550">N</text></svg>
  <span>TIMBRE</span>
 </div>
 <div class="addr"><div></div><div></div><div></div><div></div></div>
 <p class="cap">La chambre du professeur Aronnax.</p>
 <div class="foot"><span>LE «&#8239;NAUTILUS&#8239;»</span></div>
 <div class="qr"><img src="file:///home/claude/verne/qr-fr.png" alt=""><span>LISEZ LE LIVRE&#8239;!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.bottom='auto';cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.bottom='auto';ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""

(D / "back4.html").write_text(HTML)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 918, "height": 618}, device_scale_factor=2)
    pg.goto(f"file://{D/'back4.html'}")
    pg.wait_for_function("document.title==='done'")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(D / "4-Nautilus-back.png"))
    b.close()
print("ok")
