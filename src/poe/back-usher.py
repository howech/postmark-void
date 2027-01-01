import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/poe"); F="file:///home/claude/fonts/"
INK="#3d1f1f"; PAPER="#efe5cc"
POEM="<div class='sz'><div class='ln'>In the greenest of our valleys,</div><div class='ln ind'>By good angels tenanted,</div><div class='ln'>Once a fair and stately palace—</div><div class='ln ind'>Radiant palace—reared its head.</div><div class='ln'>In the monarch Thought’s dominion—</div><div class='ln ind'>It stood there!</div><div class='ln'>Never seraph spread a pinion</div><div class='ln ind'>Over fabric half so fair.</div></div><div class='sz'><div class='ln'>Banners yellow, glorious, golden,</div><div class='ln ind'>On its roof did float and flow;</div><div class='ln'>(This—all this—was in the olden</div><div class='ln ind'>Time long ago)</div><div class='ln'>And every gentle air that dallied,</div><div class='ln ind'>In that sweet day,</div><div class='ln'>Along the ramparts plumed and pallid,</div><div class='ln ind'>A winged odor went away.</div></div><div class='sz'><div class='ln'>Wanderers in that happy valley</div><div class='ln ind'>Through two luminous windows saw</div><div class='ln'>Spirits moving musically</div><div class='ln ind'>To a lute’s well-tunéd law,</div><div class='ln'>Round about a throne, where sitting</div><div class='ln ind'>(Porphyrogene!)</div><div class='ln'>In state his glory well befitting,</div><div class='ln ind'>The ruler of the realm was seen.</div></div><div class='sz'><div class='ln'>And all with pearl and ruby glowing</div><div class='ln ind'>Was the fair palace door,</div><div class='ln'>Through which came flowing, flowing, flowing,</div><div class='ln ind'>And sparkling evermore,</div><div class='ln'>A troop of Echoes whose sweet duty</div><div class='ln ind'>Was but to sing,</div><div class='ln'>In voices of surpassing beauty,</div><div class='ln ind'>The wit and wisdom of their king.</div></div><div class='sz'><div class='ln'>But evil things, in robes of sorrow,</div><div class='ln ind'>Assailed the monarch’s high estate;</div><div class='ln'>(Ah, let us mourn, for never morrow</div><div class='ln ind'>Shall dawn upon him, desolate!)</div><div class='ln'>And, round about his home, the glory</div><div class='ln ind'>That blushed and bloomed</div><div class='ln'>Is but a dim-remembered story</div><div class='ln ind'>Of the old time entombed.</div></div><div class='sz'><div class='ln'>And travellers now within that valley,</div><div class='ln ind'>Through the red-litten windows, see</div><div class='ln'>Vast forms that move fantastically</div><div class='ln ind'>To a discordant melody;</div><div class='ln'>While, like a rapid ghastly river,</div><div class='ln ind'>Through the pale door,</div><div class='ln'>A hideous throng rush out forever,</div></div>"
HTML=f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Fell';src:url('{F}IMFeENrm28P.ttf')}}
@font-face{{font-family:'FellI';src:url('{F}IMFeENit28P.ttf')}}
@font-face{{font-family:'EB Garamond';src:url('{F}EBGaramond.ttf');font-weight:400 800}}
@font-face{{font-family:'Playfair Display';src:url('{F}PlayfairItalic.ttf');font-style:italic;font-weight:400 900}}
@font-face{{font-family:'Hand';src:url('{F}Meddon.ttf')}}
@font-face{{font-family:'Oswald';src:url('{F}Oswald.ttf');font-weight:200 700}}
@font-face{{font-family:'Special Elite';src:url('{F}SpecialElite-Regular.ttf')}}
html,body{{margin:0}}
body{{width:918px;height:618px;position:relative;overflow:hidden;background:{PAPER};color:{INK};font-family:'Oswald'}}
.page{{position:absolute;left:24px;top:6px;width:880px;transform:rotate(-1deg);transform-origin:0 0;color:rgba(92,70,48,.11);font-family:'Fell'}}
.page .rh{{display:flex;justify-content:space-between;font-size:13px;letter-spacing:2px;border-bottom:1px solid rgba(92,70,48,.25);padding:0 4px 3px}}
.page h2{{margin:8px 0 2px;text-align:center;font-weight:400;font-size:21px;letter-spacing:5px}}
.page .sub{{text-align:center;font-family:'FellI';font-size:14px;margin-bottom:6px}}
.page .cols{{column-count:2;column-gap:40px;font-size:15px;line-height:20px}} .sz{{break-inside:avoid;margin-bottom:12px}} .ln{{padding-left:1.2em;text-indent:-1.2em}} .ind{{padding-left:2.4em}}

.slip{{position:absolute;left:70px;top:118px;width:318px;padding:8px 13px 10px;transform:rotate(1.5deg);background:rgba(241,233,211,.95);box-shadow:0 0 0 1px rgba(92,70,48,.17);color:rgba(50,36,28,.48);font-family:'Fell'}} .slip .t1{{text-align:center;font-size:12.5px;letter-spacing:1.8px}} .slip .t2{{text-align:center;font-family:'FellI';font-size:11px;margin-bottom:4px;padding-bottom:3px;border-bottom:1px solid rgba(92,70,48,.28)}} .slip table{{border-collapse:collapse;font-size:11.5px;line-height:14.5px;text-align:left}} .slip td{{vertical-align:top;padding:0 0 1px;text-align:left !important}} .slip td.n{{padding-right:6px;text-align:right}} .slip .hw{{font-family:'Hand';font-size:14px;color:rgba(55,38,26,.45);margin-top:2px;text-align:right}}
.slip .t1{{text-align:center;font-size:12px;letter-spacing:1.6px}} .slip .t2{{text-align:center;font-family:'FellI';font-size:11px;margin-bottom:3px}}
.slip table{{border-collapse:collapse;width:100%;font-size:12px}}
.slip th{{font-weight:400;font-family:'FellI';font-size:10px;line-height:1.1;padding:0 4px 2px;border-bottom:1px solid rgba(92,70,48,.30);vertical-align:bottom}}
.slip td{{text-align:center;padding:0 6px;line-height:16px}} .slip td.dd{{text-align:center}}
.slip .hit{{border:1.3px solid rgba(60,40,28,.40);border-radius:50%;padding:0 5px;margin:0 -6px}}
.slip .hw{{font-family:'Hand';font-size:15px;color:rgba(55,38,26,.42);margin-top:5px;line-height:19px}}
.addrfade{{position:absolute;left:470px;top:70px;right:0;height:470px;backdrop-filter:blur(1.8px);background:rgba(239,229,204,.72);-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 28px,#000 430px,transparent 470px)}}
.clear{{position:absolute;left:176px;right:0;bottom:0;height:126px;background:linear-gradient(to bottom,rgba(239,229,204,0),{PAPER} 18px)}}
.clear::before{{content:'';position:absolute;left:-18px;top:0;bottom:0;width:18px;background:linear-gradient(to right,rgba(239,229,204,0),{PAPER})}}
.card{{position:absolute;left:9px;top:9px;width:900px;height:600px}}
.hdr{{position:absolute;left:0;right:0;top:34px;text-align:center}} .hdr span{{background:rgba(239,229,204,.88);padding:0 4px 0 20px;font-weight:600;font-size:30px;letter-spacing:16px}}
.lbl{{position:absolute;top:90px;background:rgba(239,229,204,.88);padding:2px 6px;margin-left:-6px;font-weight:500;font-size:12px;letter-spacing:2.5px}}
.div{{position:absolute;left:470px;top:88px;bottom:104px;width:2px;background:{INK}}}
.stamp{{position:absolute;right:48px;top:34px;width:96px;height:116px;box-sizing:border-box;border:2px dashed {INK};background:rgba(239,229,204,.85);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-weight:500;font-size:12px;letter-spacing:1.5px;line-height:1.35;text-align:center}}
.addr{{position:absolute;left:500px;top:250px;width:322px}} .addr div{{height:54px;border-bottom:1.5px solid {INK}}}
.cap{{position:absolute;left:150px;margin:0;padding:4px 6px;background:rgba(239,229,204,.9);font-family:'Special Elite';font-size:12px;line-height:17px;color:#3a2a24}}
.foot{{position:absolute;left:156px;display:flex;font-weight:500;font-size:12px;letter-spacing:1.6px}} .foot span{{background:rgba(239,229,204,.9);padding:2px 6px;margin:0 -6px}}
.qr{{position:absolute;left:40px;top:0;width:110px;background:{PAPER};padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:110px;height:110px;display:block}}
.slip > *{{opacity:.6}}
</style></head><body>
<div class="page">
 <div class="rh"><span>THE FALL OF THE HOUSE OF USHER.</span><span>49</span><span></span></div>
 <h2>THE HAUNTED PALACE.</h2>
 <div class="cols">{POEM}</div>
</div>
<div class="slip">
 <div class="t1">CATALOGUE OF THE LIBRARY.</div>
 <div class="t2">Usher. West Study, upper shelves.</div>
 <table><tr><td class='n'>1.</td><td><i>Ververt et Chartreuse</i>, Gresset</td></tr><tr><td class='n'>2.</td><td><i>Belphegor</i>, Machiavelli</td></tr><tr><td class='n'>3.</td><td><i>Heaven and Hell</i>, Swedenborg</td></tr><tr><td class='n'>4.</td><td><i>Subterranean Voyage of Nicholas Klimm</i>, Holberg</td></tr><tr><td class='n'>5.</td><td><i>Chiromancy</i>, Flud</td></tr><tr><td class='n'>6.</td><td><i>Journey into the Blue Distance</i>, Tieck</td></tr><tr><td class='n'>7.</td><td><i>City of the Sun</i>, Campanella</td></tr><tr><td class='n'>8.</td><td><i>Directorium Inquisitorium</i>, Eymeric de Gironne</td></tr><tr><td class='n'>9.</td><td><i>De Situ Orbis</i>, Pomponius Mela</td></tr><tr><td class='n'>10.</td><td><i>Vigiliae Mortuorum secundum Chorum Ecclesiae Maguntinae</i></td></tr></table>
 <div class="hw">The Vigiliae to the study, R. U.</div>
</div>
<div class="addrfade"></div><div class="clear"></div>
<div class="card">
 <div class="hdr"><span>POST CARD</span></div>
 <div class="lbl" style="left:48px">CORRESPONDENCE</div>
 <div class="lbl" style="left:500px">ADDRESS</div>
 <div class="div"></div>
 <div class="stamp">
  <svg aria-hidden="true" viewBox="0 0 300 300" width="80" height="80"><defs><path id="st" d="M58.5 192.7 A101 101 0 1 1 241.5 192.7" fill="none"/><path id="sb" d="M39.1 190.4 A118 118 0 0 0 260.9 190.4" fill="none"/></defs><g fill="none" stroke="{INK}"><circle cx="150" cy="150" r="142" stroke-width="3"/><circle cx="150" cy="150" r="134" stroke-width="1"/><circle cx="150" cy="150" r="88" stroke-width="1.5"/></g>
  <text font-family="EB Garamond" font-weight="500" font-size="21" letter-spacing="5" fill="{INK}"><textPath href="#st" startOffset="50%" text-anchor="middle">QUOTH · THE · RAVEN</textPath></text>
  <text font-family="EB Garamond" font-weight="500" font-size="14" letter-spacing="7" fill="{INK}"><textPath href="#sb" startOffset="50%" text-anchor="middle">NEVERMORE</textPath></text>
  <g fill="{INK}"><path d="M66.6 233.4 l4 -4 l4 4 l-4 4z"/><path d="M225.4 233.4 l4 -4 l4 4 l-4 4z"/></g>
  <text x="146" y="186" text-anchor="middle" font-family="Playfair Display" font-style="italic" font-weight="600" font-size="104" fill="{INK}">P</text></svg>
  <span>STAMP</span>
 </div>
 <div class="addr"><div></div><div></div><div></div><div></div></div>
 <p class="cap">The tarn, at evening.</p>
 <div class="foot"><span>THE FALL OF THE HOUSE OF USHER</span></div>
 <div class="qr"><img src="file:///home/claude/poe/qr-poe.png" alt=""><span>READ THE STORY!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-usher.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-usher.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"usher-back.png")); b.close()
print("ok")
