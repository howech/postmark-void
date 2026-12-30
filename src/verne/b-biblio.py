import json, pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path("/home/claude/verne")
F = "file:///home/claude/fonts/"

# hourly log rows (P.M.) : H, K, F, course, wind, weather, bar, ther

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
.cat td{{text-align:left !important;font-size:12.5px !important;height:27px !important;padding-left:8px}} .cat td.hw{{font-family:'Hand';color:rgba(50,38,26,.22)}} .cat th{{text-align:left;padding-left:8px}} .cat tr td{{border-bottom:1px solid rgba(92,70,48,.14)}}
.fiche{{width:300px !important;font-family:'Fell' !important;color:rgba(60,44,30,.42) !important;font-size:11.5px !important;line-height:16px}} .fiche .fh{{font-size:9.5px;letter-spacing:1.5px;border-bottom:1px solid rgba(92,70,48,.25);padding-bottom:3px;margin-bottom:5px;text-align:center}} .fiche .fl{{font-family:'Hand';font-size:11px;line-height:17px}} .fiche .ind{{padding-left:14px}} .fiche .t{{font-size:12px;margin-top:2px}}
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
 <div class="rh3"><span>214</span><span>CATALOGUE DE LA BIBLIOTHÈQUE.</span><span></span></div>
 <table class="ct cat"><tr><th>N°</th><th>Auteurs.</th><th>Titres des ouvrages.</th><th>Langue.</th><th>Rayon.</th></tr><tr><td class="hw">2841</td><td class="hw">Homère</td><td class="hw">Odyssée</td><td class="hw">grec</td><td class="hw">I</td></tr><tr><td class="hw">2842</td><td class="hw">Xénophon</td><td class="hw">Anabase</td><td class="hw">grec</td><td class="hw">I</td></tr><tr><td class="hw">5310</td><td class="hw">Michelet (J.)</td><td class="hw">La Mer</td><td class="hw">français</td><td class="hw">IV</td></tr><tr><td class="hw">5311</td><td class="hw">Hugo (V.)</td><td class="hw">Les Contemplations</td><td class="hw">français</td><td class="hw">IV</td></tr><tr><td class="hw">7102</td><td class="hw">Humboldt (A. de)</td><td class="hw">Kosmos</td><td class="hw">allemand</td><td class="hw">XI</td></tr><tr><td class="hw">7118</td><td class="hw">Arago (F.)</td><td class="hw">Astronomie populaire</td><td class="hw">français</td><td class="hw">XI</td></tr><tr><td class="hw">7120</td><td class="hw">Bertrand (J.)</td><td class="hw">Les Fondateurs de l'astronomie moderne</td><td class="hw">français</td><td class="hw">XI</td></tr><tr><td class="hw">7206</td><td class="hw">Foucault (L.)</td><td class="hw">Démonstration du mouvement de la terre</td><td class="hw">français</td><td class="hw">XII</td></tr><tr><td class="hw">7310</td><td class="hw">Faraday (M.)</td><td class="hw">Experimental Researches in Electricity</td><td class="hw">anglais</td><td class="hw">XII</td></tr><tr><td class="hw">7311</td><td class="hw">Tyndall (J.)</td><td class="hw">Heat considered as a mode of motion</td><td class="hw">anglais</td><td class="hw">XII</td></tr><tr><td class="hw">7408</td><td class="hw">Secchi (A.)</td><td class="hw">L'unità delle forze fisiche</td><td class="hw">italien</td><td class="hw">XII</td></tr><tr><td class="hw">8012</td><td class="hw">Maury (M. F.)</td><td class="hw">The Physical Geography of the Sea</td><td class="hw">anglais</td><td class="hw">XV</td></tr><tr><td class="hw">8130</td><td class="hw">Agassiz (L.)</td><td class="hw">Recherches sur les poissons fossiles</td><td class="hw">français</td><td class="hw">XVI</td></tr><tr><td class="hw">8131</td><td class="hw">Milne-Edwards (H.)</td><td class="hw">Leçons sur la physiologie comparée</td><td class="hw">français</td><td class="hw">XVI</td></tr><tr><td class="hw">8240</td><td class="hw">Aronnax (P.)</td><td class="hw">Les Mystères des grands fonds sous-marins</td><td class="hw">français</td><td class="hw">XVII</td></tr></table>
</div>
<div class="ws fiche">
 <div class="fh">BIBLIOTHÈQUE DU « NAUTILUS ». &nbsp; N° 8240.</div>
 <div class="fl">ARONNAX (Pierre),</div>
 <div class="fl ind">professeur suppléant au Muséum d'histoire naturelle de Paris.</div>
 <div class="fl t">Les Mystères des grands fonds sous-marins.</div>
 <div class="fl">Paris. 2 vol. in-4°.</div>
 <div class="fl">Sciences naturelles. — Rayon XVII.</div>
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
 <p class="cap">La bibliothèque.</p>
 <div class="foot"><span>LE «&#8239;NAUTILUS&#8239;»</span></div>
 <div class="qr"><img src="file:///home/claude/verne/qr-fr.png" alt=""><span>LISEZ LE LIVRE&#8239;!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.bottom='auto';cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.bottom='auto';ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""

(D / "back7.html").write_text(HTML)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 918, "height": 618}, device_scale_factor=2)
    pg.goto(f"file://{D/'back7.html'}")
    pg.wait_for_function("document.title==='done'")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(D / "6-Nautilus-back.png"))
    b.close()
print("ok")
