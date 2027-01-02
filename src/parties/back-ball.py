import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = 'There never was, since the days of Darius, such a brilliant train of camp-followers as hung round the Duke of Wellington’s army in the Low Countries, in 1815; and led it dancing and feasting, as it were, up to the very brink of battle. A certain ball which a noble Duchess gave at Brussels on the 15th of June in the above-named year is historical. All Brussels had been in a state of excitement about it, and I have heard from ladies who were in that town at the period, that the talk and interest of persons of their own sex regarding the ball was much greater even than in respect of the enemy in their front. The struggles, intrigues, and prayers to get tickets were such as only English ladies will employ, in order to gain admission to the society of the great of their own nation. Jos and Mrs. O’Dowd, who were panting to be asked, strove in vain to procure tickets; but others of our friends were more lucky. For instance, through the interest of my Lord Bareacres, and as a set-off for the dinner at the restaurateur’s, George got a card for Captain and Mrs. Osborne; which circumstance greatly elated him. Dobbin, who was a friend of the General commanding the division in which their regiment was, came laughing one day to Mrs. Osborne, and displayed a similar invitation, which made Jos envious, and George wonder how the deuce he should be getting into society. Mr. and Mrs. Rawdon, finally, were of course invited; as became the friends of a General commanding a cavalry brigade. On the appointed night, George, having commanded new dresses and ornaments of all sorts for Amelia, drove to the famous ball, where his wife did not know a single soul. After looking about for Lady Bareacres, who cut him, thinking the card was quite enough--and after placing Amelia on a bench, he left her to her own cogitations there, thinking, on his own part, that he had behaved very handsomely in getting her new clothes, and bringing her to the ball, where she was free to amuse herself as she liked. Her thoughts were not of the pleasantest, and nobody except honest Dobbin came to disturb them. Whilst her appearance was an utter failure (as her husband felt with a sort of rage), Mrs. Rawdon Crawley’s debut was, on the contrary, very brilliant. She arrived very late. Her face was radiant; her dress perfection. In the midst of the great persons assembled, and the eye-glasses directed to her, Rebecca seemed to be as cool and collected as when she used to marshal Miss Pinkerton’s little girls to church. Numbers of the men she knew already, and the dandies thronged round her. As for the ladies, it was whispered among them that Rawdon had run away with her from out of a convent, and that she was a relation of the Montmorency family. She spoke French so perfectly that there might be some truth in this report, and it was agreed that her manners were fine, and her air distingue. Fifty would-be partners thronged round her at once, and pressed to have the honour to dance with her. But she said she was engaged, and only going to dance very little; and made her way at once to the place where Emmy sate quite unnoticed, and dismally unhappy. And so, to finish the poor child at once, Mrs. Rawdon ran and greeted affectionately her dearest Amelia, and began forthwith to patronise her. She found fault with her friend’s dress, and her hairdresser, and wondered how she could be so chaussee, and vowed that she must send her corsetiere the next morning. She vowed that it was a delightful ball; that there was everybody that every one knew, and only a VERY few nobodies in the whole room. It is a fact, that in a fortnight, and after three dinners in general society, this young woman had got up the genteel jargon so well, that a native could not speak it better; and it was only from her French being so good, that you could know she was not a born woman of fashion. George, who had left Emmy on her bench on entering the ball-room, very soon found his way back when Rebecca was by her dear friend’s side. Becky was just lecturing Mrs. Osborne upon the follies which her husband was committing. “For God’s sake, stop him from gambling, my dear,” she said, “or he will ruin himself. He and Rawdon are playing at cards every night, and you know he is very poor, and Rawdon will win every shilling from him if he does not take care. Why don’t you prevent him, you little careless creature? Why don’t you come to us of an evening, instead of moping at home with that Captain Dobbin? I dare say he is tres aimable; but how could one love a man with feet of such size? Your husband’s feet are darlings--Here he comes. Where have you been, wretch? Here is Emmy crying her eyes out for you. Are you coming to fetch me for the quadrille?” And she left her bouquet and shawl by Amelia’s side, and tripped off with George to dance. Women only know how to wound so. There is a poison on the tips of their little shafts, which stings a thousand times more than a man’s blunter weapon. Our poor Emmy, who had never hated, never sneered all her life, was powerless in the hands of her remorseless little enemy. George danced with Rebecca twice or thrice--how many times Amelia scarcely knew. She sat quite unnoticed in her corner, except when Rawdon came up with some words of clumsy conversation: and later in the evening, when Captain Dobbin made so bold as to bring her refreshments and sit beside her. He did not like to ask her why she was so sad; but as a pretext for the tears which were filling in her eyes, she told him that Mrs. Crawley had alarmed her by telling her that George would go on playing. “It is curious, when a man is bent upon play, by what clumsy rogues he will allow himself to be cheated,” Dobbin said; and Emmy said, “Indeed.” She was thinking of something else. It was not the loss of the money that grieved her. At last George came back for Rebecca’s shawl and flowers. She was going away. She did not even condescend to come back and say g'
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
.cap{{position:absolute;left:170px;margin:0;padding:4px 6px;background:rgba(239,229,204,.9);font-family:'Special Elite';font-size:12px;line-height:17px;color:#3a2a24}}
.foot{{position:absolute;left:176px;display:flex;font-weight:500;font-size:12px;letter-spacing:1.6px}} .foot span{{background:rgba(239,229,204,.9);padding:2px 6px;margin:0 -6px}}
.qr{{position:absolute;left:40px;top:0;width:111.0px;background:{PAPER};padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:111.0px;height:111.0px;display:block;image-rendering:pixelated}}
.slip .o{{font-size:12.5px;line-height:17px;text-align:justify;text-indent:1.2em;margin-bottom:4px}}
.slip .m{{font-family:'FellI';font-size:17px;text-align:center;margin:4px 0 6px}}
.slip > *{{opacity:.6}}
</style></head><body>
<div class="page">
 <div class="rh"><span>VANITY FAIR.</span><span>287</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">THE DUCHESS OF RICHMOND.</div>
 <div class="t2">At home. Brussels, Thursday, the 15th of June.</div>
 <table style="width:100%"><tr><td>Quadrille</td><td class='r'>&nbsp;</td></tr><tr><td>Waltz</td><td class='r'>&nbsp;</td></tr><tr><td>Country dance</td><td class='r'>&nbsp;</td></tr><tr><td>Reels, by the Gordon Highlanders</td><td class='r'>&nbsp;</td></tr><tr><td>The sword dance, by the same</td><td class='r'>&nbsp;</td></tr><tr><td>Supper</td><td class='r'>&nbsp;</td></tr></table>
 <div class="g">Officers are requested to rejoin their regiments at once.</div>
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
 <p class="cap">“Napoleon has humbugged me, by God!”</p>
 <div class="foot"><span>THE DUCHESS OF RICHMOND’S BALL, 1815</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-ball.png" alt=""><span>READ THE NOVEL!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-ball.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-ball.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"ball-back.png")); b.close()
print("ok")
