import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/poe"); F="file:///home/claude/fonts/"
INK="#3d1f1f"; PAPER="#efe5cc"
ramus = 'A slight noise attracted my notice, and, looking to the floor, I saw several enormous rats traversing it. They had issued from the well, which lay just within view to my right. Even then, while I gazed, they came up in troops, hurriedly, with ravenous eyes, allured by the scent of the meat. From this it required much effort and attention to scare them away. It might have been half an hour, perhaps even an hour, (for I could take but imperfect note of time) before I again cast my eyes upward. What I then saw confounded and amazed me. The sweep of the pendulum had increased in extent by nearly a yard. As a natural consequence, its velocity was also much greater. But what mainly disturbed me was the idea that had perceptibly descended. I now observed—with what horror it is needless to say—that its nether extremity was formed of a crescent of glittering steel, about a foot in length from horn to horn; the horns upward, and the under edge evidently as keen as that of a razor. Like a razor also, it seemed massy and heavy, tapering from the edge into a solid and broad structure above. It was appended to a weighty rod of brass, and the whole hissed as it swung through the air. I could no longer doubt the doom prepared for me by monkish ingenuity in torture. My cognizance of the pit had become known to the inquisitorial agents—the pit, whose horrors had been destined for so bold a recusant as myself—the pit, typical of hell, and regarded by rumor as the Ultima Thule of all their punishments. The plunge into this pit I had avoided by the merest of accidents, I knew that surprise, or entrapment into torment, formed an important portion of all the grotesquerie of these dungeon deaths. Having failed to fall, it was no part of the demon plan to hurl me into the abyss; and thus (there being no alternative) a different and a milder destruction awaited me. Milder! I half smiled in my agony as I thought of such application of such a term. What boots it to tell of the long, long hours of horror more than mortal, during which I counted the rushing vibrations of the steel! Inch by inch—line by line—with a descent only appreciable at intervals that seemed ages—down and still down it came! Days passed—it might have been that many days passed—ere it swept so closely over me as to fan me with its acrid breath. The odor of the sharp steel forced itself into my nostrils. I prayed—I wearied heaven with my prayer for its more speedy descent. I grew frantically mad, and struggled to force myself upward against the sweep of the fearful scimitar. And then I fell suddenly calm, and lay smiling at the glittering death, as a child at some rare bauble. There was another interval of utter insensibility; it was brief; for, upon again lapsing into life there had been no perceptible descent in the pendulum. But it might have been long; for I knew there were demons who took note of my swoon, and who could have arrested the vibration at pleasure. Upon my recovery, too, I felt very—oh! inexpressibly—sick and weak, as if through long inanition. Even amid the agonies of that period, the human nature craved food. With painful effort I outstretched my left arm as far as my bonds permitted, and took possession of the small remnant which had been spared me by the rats. As I put a portion of it within my lips, there rushed to my mind a half formed thought of joy—of hope. Yet what business had I with hope? It was, as I say, a half formed thought—man has many such, which are never completed. I felt that it was of joy—of hope; but felt also that it had perished in its formation. In vain I struggled to perfect—to regain it. Long suffering had nearly annihilated all my ordinary powers of mind. I was an imbecile—an idiot. The vibration of the pendulum was at right angles to my length.'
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

.slip{{position:absolute;left:78px;top:150px;width:310px;padding:14px 14px 12px;transform:rotate(-1.2deg);background:rgba(241,233,211,.95);box-shadow:0 0 0 1px rgba(92,70,48,.17);color:rgba(50,36,28,.6);font-family:'Fell';text-align:center}} .slip .q{{font-family:'FellI';font-size:13px;line-height:19px}} .slip .src{{font-size:10px;letter-spacing:1px;margin-top:9px;padding-top:6px;border-top:1px solid rgba(92,70,48,.3)}}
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
 <div class="rh"><span>THE PIT AND THE PENDULUM.</span><span>97</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="q">Impia tortorum longos hic turba furores<br>Sanguinis innocui, non satiata, aluit.<br>Sospite nunc patria, fracto nunc funeris antro,<br>Mors ubi dira fuit vita salusque patent.</div>
 <div class="src">For the gates of a market, upon the site<br>of the Jacobin Club House at Paris.</div>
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
 <p class="cap">The cell, beneath the pendulum.</p>
 <div class="foot"><span>THE PIT AND THE PENDULUM</span></div>
 <div class="qr"><img src="file:///home/claude/poe/qr-poe.png" alt=""><span>READ THE STORY!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-pit.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-pit.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"pit-back.png")); b.close()
print("ok")
