import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/poe"); F="file:///home/claude/fonts/"
INK="#3d1f1f"; PAPER="#efe5cc"
ramus = ("Between Lofoden and Moskoe, the depth of the water is between thirty-six and forty fathoms; but on the other side, "
"toward Ver, this depth decreases so as not to afford a convenient passage for a vessel, without the risk of splitting on the rocks, "
"which happens even in the calmest weather. When it is flood, the stream runs up the country between Lofoden and Moskoe with a boisterous "
"rapidity; but the roar of its impetuous ebb to the sea is scarce equalled by the loudest and most dreadful cataracts; the noise being heard "
"several leagues off, and the vortices or pits are of such an extent and depth, that if a ship comes within its attraction, it is inevitably "
"absorbed and carried down to the bottom, and there beat to pieces against the rocks; and when the water relaxes, the fragments thereof are "
"thrown up again. But these intervals of tranquility are only at the turn of the ebb and flood, and in calm weather, and last but a quarter "
"of an hour, its violence gradually returning. When the stream is most boisterous, and its fury heightened by a storm, it is dangerous to "
"come within a Norway mile of it. Boats, yachts, and ships have been carried away by not guarding against it before they were within its "
"reach. It likewise happens frequently, that whales come too near the stream, and are overpowered by its violence; and then it is impossible "
"to describe their howlings and bellowings in their fruitless struggles to disengage themselves. A bear once, attempting to swim from Lofoden "
"to Moskoe, was caught by the stream and borne down, while he roared terribly, so as to be heard on shore. Large stocks of firs and pine trees, "
"after being absorbed by the current, rise again broken and torn to such a degree as if bristles grew upon them. This plainly shows the bottom "
"to consist of craggy rocks, among which they are whirled to and fro. This stream is regulated by the flux and reflux of the sea, it being "
"constantly high and low water every six hours.")
# slack-water table, July 7-13; P.M. slack on the 10th at 8.00
def fmt(m):
    m%=1440; h,mm=divmod(m,60); ap="A.M." if h<12 else "P.M."; h=h%12 or 12; return f"{h}.{mm:02d}",ap
rows=""
P=372; t10=10*1440+20*60; start=t10-30*P
seq=[start+k*P for k in range(60)]
for d in range(7,14):
    ts=sorted(x-d*1440 for x in seq if d*1440<=x+0<(d+1)*1440)
    am=[x for x in ts if x<720]; pm=[x for x in ts if x>=720]
    f=lambda x:f"{(x//60)%12 or 12}.{x%60:02d}"
    def cell(lst,hit=False):
        out=[f(x) for x in lst]
        if hit: out[-1]=f'<span class="hit">{out[-1]}</span>'
        return "&emsp;".join(out)
    rows+=f"<tr><td class='dd'>{d}</td><td>{cell(am)}</td><td>{cell(pm,d==10)}</td></tr>"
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
.page p{{margin:0;font-size:15px;line-height:22px;text-align:justify;column-count:2;column-gap:36px;text-indent:1.4em}}

.slip{{position:absolute;left:58px;top:126px;width:330px;padding:7px 12px 9px;transform:rotate(1.4deg);background:rgba(241,233,211,.94);box-shadow:0 0 0 1px rgba(92,70,48,.17);color:rgba(80,58,40,.40);font-family:'Fell'}}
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
 <div class="rh"><span>124</span><span>THE COAST OF NORWAY.</span><span></span></div>
 <h2>OF THE MOSKOE-STRÖM.</h2>
 <div class="sub">An account of the great Vortex off the Coast of Lofoden.</div>
 <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">SLACK WATER IN THE MOSKOE-STRÖM.</div>
 <div class="t2">July. Turn of the ebb and flood. Lasts but a quarter of an hour.</div>
 <table><tr><th>Day.</th><th>Morning.</th><th>Afternoon.</th></tr>{rows}</table>
 <div class="hw">The 10th. Fish plenty. Weigh at seven,<br>by my watch, for the slack at eight.</div>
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
 <p class="cap">The Moskoe-ström, from the cask.</p>
 <div class="foot"><span>A DESCENT INTO THE MAELSTRÖM</span></div>
 <div class="qr"><img src="file:///home/claude/poe/qr-poe.png" alt=""><span>READ THE STORY!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-maelstrom.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-maelstrom.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"maelstrom-back.png")); b.close()
print("ok")
