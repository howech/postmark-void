import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/poe"); F="file:///home/claude/fonts/"
INK="#3d1f1f"; PAPER="#efe5cc"
POEM="<div class='sz'><div class='ln'>Once upon a midnight dreary, while I pondered, weak and weary,</div><div class='ln'>Over many a quaint and curious volume of forgotten lore—</div><div class='ln'>While I nodded, nearly napping, suddenly there came a tapping,</div><div class='ln'>As of some one gently rapping, rapping at my chamber door.</div><div class='ln'>“’Tis some visiter,” I muttered, “tapping at my chamber door—</div><div class='rf'>Only this and nothing more.”</div></div><div class='sz'><div class='ln'>Ah, distinctly I remember it was in the bleak December,</div><div class='ln'>And each separate dying ember wrought its ghost upon the floor.</div><div class='ln'>Eagerly I wished the morrow;—vainly I had sought to borrow</div><div class='ln'>From my books surcease of sorrow—sorrow for the lost Lenore—</div><div class='ln'>For the rare and radiant maiden whom the angels name Lenore—</div><div class='rf'>Nameless here for evermore.</div></div><div class='sz'><div class='ln'>And the silken sad uncertain rustling of each purple curtain</div><div class='ln'>Thrilled me—filled me with fantastic terrors never felt before;</div><div class='ln'>So that now, to still the beating of my heart, I stood repeating</div><div class='ln'>“’Tis some visiter entreating entrance at my chamber door—</div><div class='ln'>Some late visiter entreating entrance at my chamber door;</div><div class='rf'>This it is and nothing more.”</div></div><div class='sz'><div class='ln'>Presently my soul grew stronger; hesitating then no longer,</div><div class='ln'>“Sir,” said I, “or Madam, truly your forgiveness I implore;</div><div class='ln'>But the fact is I was napping, and so gently you came rapping,</div><div class='ln'>And so faintly you came tapping, tapping at my chamber door,</div><div class='ln'>That I scarce was sure I heard you”—here I opened wide the door—</div><div class='rf'>Darkness there and nothing more.</div></div><div class='sz'><div class='ln'>Deep into that darkness peering, long I stood there wondering, fearing,</div><div class='ln'>Doubting, dreaming dreams no mortals ever dared to dream before;</div><div class='ln'>But the silence was unbroken, and the stillness gave no token,</div><div class='ln'>And the only word there spoken was the whispered word, “Lenore?”</div><div class='ln'>This I whispered, and an echo murmured back the word, “Lenore!”—</div><div class='rf'>Merely this and nothing more.</div></div><div class='sz'><div class='ln'>Back into the chamber turning, all my soul within me burning,</div><div class='ln'>Soon again I heard a tapping something louder than before.</div><div class='ln'>“Surely,” said I, “surely that is something at my window lattice;</div><div class='ln'>Let me see, then, what thereat is and this mystery explore—</div><div class='ln'>Let my heart be still a moment and this mystery explore;—</div><div class='rf'>’Tis the wind and nothing more.”</div></div><div class='sz'><div class='ln'>Open here I flung the shutter, when, with many a flirt and flutter,</div><div class='ln'>In there stepped a stately Raven of the saintly days of yore.</div><div class='ln'>Not the least obeisance made he; not a minute stopped or stayed he,</div><div class='ln'>But, with mien of lord or lady, perched above my chamber door—</div><div class='ln'>Perched upon a bust of Pallas just above my chamber door—</div><div class='rf'>Perched, and sat, and nothing more.</div></div><div class='sz'><div class='ln'>Then the ebony bird beguiling my sad fancy into smiling,</div><div class='ln'>By the grave and stern decorum of the countenance it wore,</div><div class='ln'>“Though thy crest be shorn and shaven, thou,” I said, “art sure no craven,</div><div class='ln'>Ghastly grim and ancient Raven wandering from the Nightly shore—</div><div class='ln'>Tell me what thy lordly name is on the Night’s Plutonian shore!”</div><div class='rf'>Quoth the Raven, “Nevermore.”</div></div><div class='sz'><div class='ln'>Much I marvelled this ungainly fowl to hear discourse so plainly,</div><div class='ln'>Though its answer little meaning—little relevancy bore;</div><div class='ln'>For we cannot help agreeing that no living human being</div><div class='ln'>Ever yet was blessed with seeing bird above his chamber door—</div><div class='ln'>Bird or beast upon the sculptured bust above his chamber door,</div><div class='rf'>With such name as “Nevermore.”</div></div><div class='sz'><div class='ln'>But the Raven, sitting lonely on that placid bust, spoke only</div><div class='ln'>That one word, as if its soul in that one word he did outpour</div><div class='ln'>Nothing farther then he uttered; not a feather then he fluttered—</div><div class='ln'>Till I scarcely more than muttered: “Other friends have flown before—</div><div class='ln'>On the morrow he will leave me, as my Hopes have flown before.”</div><div class='rf'>Then the bird said “Nevermore.”</div></div><div class='sz'><div class='ln'>Startled at the stillness broken by reply so aptly spoken,</div><div class='ln'>“Doubtless,” said I, “what it utters is its only stock and store,</div><div class='ln'>Caught from some unhappy master whom unmerciful Disaster</div><div class='ln'>Followed fast and followed faster till his songs one burden bore—</div><div class='ln'>Till the dirges of his Hope that melancholy burden bore</div><div class='rf'>Of ‘Never—nevermore.’”</div></div><div class='sz'><div class='ln'>But the Raven still beguiling all my sad soul into smiling,</div><div class='ln'>Straight I wheeled a cushioned seat in front of bird and bust and door;</div><div class='ln'>Then, upon the velvet sinking, I betook myself to linking</div><div class='ln'>Fancy unto fancy, thinking what this ominous bird of yore—</div><div class='ln'>What this grim, ungainly, ghastly, gaunt, and ominous bird of yore</div><div class='rf'>Meant in croaking “Nevermore.”</div></div>"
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
.page .cols{{column-count:2;column-gap:40px;font-size:15px;line-height:20px}} .sz{{break-inside:avoid;margin-bottom:12px}} .ln{{padding-left:1.2em;text-indent:-1.2em}} .rf{{text-align:right;font-family:'FellI'}}

.slip{{position:absolute;left:96px;top:150px;width:250px;padding:7px;transform:rotate(-2.2deg);background:rgba(241,233,211,.95);box-shadow:0 0 0 1px rgba(92,70,48,.17)}} .mb{{border:6px solid rgba(22,16,14,.58);outline:1px solid rgba(30,22,18,.30);outline-offset:-9px;padding:16px 14px 18px;text-align:center;color:rgba(50,36,28,.46);font-family:'Fell'}} .m0{{font-family:'FellI';font-size:14px}} .m1{{font-size:30px;letter-spacing:7px;margin:4px 0 8px;padding-left:7px}} .m2{{font-family:'FellI';font-size:13.5px;line-height:18px}} .nn{{font-family:'Playfair Display';font-style:italic;font-weight:500;font-size:30px;line-height:0;letter-spacing:6px;margin-left:2px}} .m3{{font-size:11px;letter-spacing:2px;margin-top:10px}}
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
 <div class="rh"><span>8</span><span>THE RAVEN AND OTHER POEMS.</span><span></span></div>
 <h2>THE RAVEN.</h2>
 <div class="cols">{POEM}</div>
</div>
<div class="slip"><div class="mb">
 <div class="m0">In Loving Remembrance of</div>
 <div class="m1">LE<span class="nn">N</span>ORE</div>
 <div class="m2">the rare and radiant maiden<br>whom the angels name Lenore.</div>
 <div class="m3">Nameless here for evermore.</div>
</div></div>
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
 <p class="cap">The chamber, at midnight.</p>
 <div class="foot"><span>THE RAVEN</span></div>
 <div class="qr"><img src="file:///home/claude/poe/qr-raven.png" alt=""><span>READ THE POEM!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-raven.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-raven.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"raven-back.png")); b.close()
print("ok")
