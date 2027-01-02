import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = 'She received several letters, both from Antony and from his friends, to summon her, but she took no account of these orders; and at last, as if in mockery of them, she came sailing up the river Cydnus, in a barge with gilded stern and outspread sails of purple, while oars of silver beat time to the music of flutes and fifes and harps. She herself lay all along, under a canopy of cloth of gold, dressed as Venus in a picture, and beautiful young boys, like painted Cupids, stood on each side to fan her. Her maids were dressed like Sea Nymphs and Graces, some steering at the rudder, some working at the ropes. The perfumes diffused themselves from the vessel to the shore, which was covered with multitudes, part following the galley up the river on either bank, part running out of the city to see the sight. The market-place was quite emptied, and Antony at last was left alone sitting upon the tribunal; while the word went through all the multitude, that Venus was come to feast with Bacchus, for the common good of Asia. On her arrival, Antony sent to invite her to supper. She thought it fitter he should come to her; so, willing to show his good-humor and courtesy, he complied, and went. He found the preparations to receive him magnificent beyond expression, but nothing so admirable as the great number of lights; for on a sudden there was let down altogether so great a number of branches with lights in them so ingeniously disposed, some in squares, and some in circles, that the whole thing was a spectacle that has seldom been equaled for beauty. The next day, Antony invited her to supper, and was very desirous to outdo her as well in magnificence as contrivance; but he found he was altogether beaten in both, and was so well convinced of it, that he was himself the first to jest and mock at his poverty of wit, and his rustic awkwardness. She, perceiving that his raillery was broad and gross, and savored more of the soldier than the courtier, rejoined in the same taste, and fell into it at once, without any sort of reluctance or reserve. For her actual beauty, it is said, was not in itself so remarkable that none could be compared with her, or that no one could see her without being struck by it, but the contact of her presence, if you lived with her, was irresistible; the attraction of her person, joining with the charm of her conversation, and the character that attended all she said or did, was something bewitching. It was a pleasure merely to hear the sound of her voice, with which, like an instrument of many strings, she could pass from one language to another; so that there were few of the barbarian nations that she answered by an interpreter; to most of them she spoke herself, as to the Ethiopians, Troglodytes, Hebrews, Arabians, Syrians, Medes, Parthians, and many others, whose language she had learnt; which was all the more surprising, because most of the kings her predecessors scarcely gave themselves the trouble to acquire the Egyptian tongue, and several of them quite abandoned the Macedonian. Antony was so captivated by her, that, while Fulvia his wife maintained his quarrels in Rome against Caesar by actual force of arms, and the Parthian troops, commanded by Labienus (the king\'s generals having made him commander-in-chief), were assembled in Mesopotamia, and ready to enter Syria, he could yet suffer himself to be carried away by her to Alexandria, there to keep holiday, like a boy, in play and diversion, squandering and fooling away in enjoyments that most costly, as Antiphon says, of all valuables, time. They had a sort of company, to which they gave a particular name, calling it that of the Inimitable Livers. The members entertained one another daily in turn, with an extravagance of expenditure beyond measure or belief. Philotas, a physician of Amphissa, who was at that time a student of medicine in Alexandria, used to tell my grandfather Lamprias, that, having some acquaintance with one of the royal cooks, he was invited by him, being a young man, to come and see the sumptuous preparations for supper. So he was taken into the kitchen, where he admired the prodigious variety of all things; but particularly, seeing eight wild boars roasting whole, says he, "Surely you have a great number of guests." The cook laughed at his simplicity, and told him there were not above twelve to sup, but that every dish was to be served up just roasted to a turn, and if anything was but one minute ill-timed, it was spoiled; "And," said he, "maybe Antony will sup just now, maybe not this hour, maybe he will call for wine, or begin to talk, and will put it off. So that," he continued, "it is not one, but many suppers must be had in readiness, as it is impossible to guess at his hour." This was Philotas\'s story; who related besides, that he afterwards came to be one of the medical attendants of Antony\'s eldest son by Fulvia, and used to be invited pretty often, among other companions, to his table, when he was not supping with his father. One day another physician had talked loudly, and given great disturbance to the company, whose mouth Philotas stopped with this sophistical syllogism: "In some states of fever the patient should take cold water; everyone who has a fever is in some state of fever; therefore in a fever cold water should always be taken." The man was quite struck dumb, and Antony\'s son, very much pleased, laughed aloud, and said, Philotas, "I make you a present of all you see there," pointing to a sideboard covered with plate. Philotas thanked him much, but was far enough from ever imagining that a boy of his age could dispose of things of that value. Soon after, however, the plate was all brought to him, and he was desired to set his mark upon it; and when he put it away from him, and was afraid to accept the present, "What ails the man?" said he that brought it; "do you know that he who gives you this is Antony\'s son, who is free to give it, if it were all gold? but'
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

.slip{{position:absolute;left:66px;top:140px;width:340px;padding:9px 13px 10px;transform:rotate(-1.2deg);background:rgba(236,222,196,.95);box-shadow:0 0 0 1px rgba(92,70,48,.22);border-radius:6px;color:rgba(58,36,24,.5);font-family:'Fell'}} .slip .t1{{text-align:center;font-size:13.5px;letter-spacing:2.5px}} .slip .t2{{text-align:center;font-family:'FellI';font-size:11.5px;margin-bottom:5px;padding-bottom:4px;border-bottom:1px solid rgba(92,70,48,.3)}} .slip .cols{{display:flex;gap:14px}} .slip table{{flex:1;border-collapse:collapse;font-size:11.5px;line-height:15.5px}} .slip td{{padding:0;border-bottom:1px dotted rgba(92,70,48,.28);text-align:left}} .slip td.r{{text-align:right}} .slip .g{{font-family:'FellI';font-size:11.5px;text-align:center;margin-top:6px}}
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
.qr{{position:absolute;left:40px;top:0;width:110px;background:{PAPER};padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:111.0px;height:111.0px;display:block;image-rendering:pixelated}}
.slip .o{{font-size:12.5px;line-height:17px;text-align:justify;text-indent:1.2em;margin-bottom:4px}}
.slip > *{{opacity:.6}}
</style></head><body>
<div class="page">
 <div class="rh"><span>ANTONY.</span><span>657</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">PARTING GIFTS.</div>
 <div class="t2">For each guest at supper. Tarsus, four nights.</div>
 <table style="width:100%"><tr><td>The couch on which he dined</td><td class='r'>one</td></tr><tr><td>The gold cups set before him</td><td class='r'>all</td></tr><tr><td>A litter, with its bearers</td><td class='r'>one</td></tr><tr><td>A horse in silver harness</td><td class='r'>for the more distinguished</td></tr></table>
 <div class="g">The fourth night: roses, a cubit deep, held down with nets.</div>
</div>
<div class="addrfade"></div><div class="clear"></div>
<div class="card">
 <div class="hdr"><span>POST CARD</span></div>
 <div class="lbl" style="left:48px">CORRESPONDENCE</div>
 <div class="lbl" style="left:500px">ADDRESS</div>
 <div class="div"></div>
 <div class="stamp">
  <svg aria-hidden="true" viewBox="0 0 300 300" width="80" height="80"><defs><path id="st" d="M58.5 192.7 A101 101 0 1 1 241.5 192.7" fill="none"/><path id="sb" d="M39.1 190.4 A118 118 0 0 0 260.9 190.4" fill="none"/></defs><g fill="none" stroke="{INK}"><circle cx="150" cy="150" r="142" stroke-width="3"/><circle cx="150" cy="150" r="134" stroke-width="1"/><circle cx="150" cy="150" r="88" stroke-width="1.5"/></g>
  <text font-family="EB Garamond" font-weight="500" font-size="30" letter-spacing="8" fill="{INK}"><textPath href="#st" startOffset="50%" text-anchor="middle">R · S · V · P</textPath></text>
  <text font-family="EB Garamond" font-weight="500" font-size="19" letter-spacing="5" fill="{INK}"><textPath href="#sb" startOffset="50%" text-anchor="middle">WITH · REGRETS</textPath></text>
  
  <g fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M112 96 H188 C188 136 172 158 150 162 C128 158 112 136 112 96 Z"/><path d="M150 162 V196"/><path d="M124 204 H176"/></g></svg>
  <span>STAMP</span>
 </div>
 <div class="addr"><div></div><div></div><div></div><div></div></div>
 <p class="cap">The barge, as the lamps were being lit.</p>
 <div class="foot"><span>CLEOPATRA AT TARSUS, 41 B.C.</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-barge.png" alt=""><span>READ PLUTARCH!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-barge.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-barge.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"barge-back.png")); b.close()
print("ok")
