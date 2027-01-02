import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = 'The ceremonious routine of the days at Versailles was enlivened at certain times of the year by festivities of astounding brilliance, and, on occasion, by gorgeous receptions offered to visiting rulers and ambassadors, It has already been related that the arrival of Louis XIV and his family at Versailles in the fall of 1663 was celebrated by a fete at which a troupe headed by Moliere was heard in a piece by the great dramatist called Impromptu de Versailles, In the month of May, 1664, Louis commanded a performance of “Pleasures of the Enchanted Isle,” in which his favorite actor and playwright furnished the comedy, Lully the music and the ballets, and an Italian mechanician the decorations and illuminations. On the first day there was tilting at the ring, in which pastime Louis XIV played a part, wearing a diamond-embroidered costume. The next day, on an outdoor stage, Moliere and his company played the “Princesse d’Elide.” There followed ballets, races, tourneys and a lottery, “in which the prizes were pieces of furniture, silverware and precious stones.” In September, 1665, a hunt was organized in the woods of Versailles, at which the royal ladies wore Amazonian habits. A mid-winter day in the year 1667 was chosen for a tournament “that over-passed the limits of magnificence.” The Queen herself led a cortege of Court beauties on a white horse that was set off by brocaded and gem-sewn trappings. The Gazette of 1667 described the appearance of the youthful Master of Versailles at this tournament, he being “not less easily recognized by the lofty mien peculiar to him than by his rich Hungarian habit covered with gold and precious stones, his helmet with waving plumes, his horse that was arrayed in magnificent accouterments and a jeweled saddle-cloth.” Again in the summers of 1668 and 1672 Moliere and Lully entertained the guests at the King’s chateau, while in the gardens there were statues, vases and chandeliers so lighted as to give the impression that they glowed with interior names. In the summer of 1674, Moliere “was no longer alive to arrange dramatic performances among the green and flowery coppices of Versailles. But there was no lack of entertainment at the splendid fetes that marked that year. We have the recital of Felebien, a fastidious chronicler of Court doings, referring to this period of merry-making, which lasted during most of the summer and fall. “The King,” says Felebien, “ordained as soon as he arrived at Versailles that festivities be arranged at once, and that, at intervals, new diversions should be prepared for the pleasure of the Court. The things most noticeable at such times as these were the promptitude, minute pains and silent ease with which the King’s orders were invariably executed. Like a miracle--all in a moment--theaters rose, wooded places were made gay with fountains, collations were spread, and a thousand other things were accomplished that one would have supposed would require a long time and a vast bustle of workers.” The “Grand Fetes” occupied six days of the months of July and August. The celebrations of the fourth of July began with a feast laid on the verdant site later usurped by the basin called the Baths of Apollo. Here the beauty of nature was enhanced by an infinity of ornate vases filled with garlands of flowers. Fruits of every clime were served on platters of porcelain, in silver baskets and in bowls of priceless glass. In the evening the Court attended a production of “Alceste”--an opera by Quinault and Lully, executed by artists from the Royal Academy of Music. The stage was set in the Marble Court. The windows facing the court were ablaze with two rows of candles. The walls of the chateau were screened with orange trees, festooned with flowers, illumined by candelabra made of silver and crystal. The marble fountain in the center of the court was surrounded by tall candlesticks and blossoming urns. The spraying waters escaped through vases of flowers, that their falling should not interrupt the voices of those on the stage. Artificial waters, silver-sconced tapers, bowers of fragrant shrubs united to create the richest of settings for this outdoor theater. It was the King’s wish that the grounds of the little “porcelain house” at Trianon be chosen as the scene of the second fete, which took place a week later. In an open-air enclosure, decorated by “a prodigious quantity of flowers,” the guests listened to the “Eglogue de Versailles,” composed for the occasion by Lully, leader of the Petits-Violons, Louis’ favorite Court orchestra. Afterwards all the nobles and their fair companions returned to sup at Versailles in a wood where the Basin of the Obelisk now is. Seven days later, at the third fete of the series, the King gave a banquet to ladies in the pavilion at the Menagerie. The guests were conveyed in superbly decorated gondolas down the Grand Canal. In a large boat were violinists and hautboy-players that made sweet music. Finally, in a theater arranged this time before the Grotto, all the ladies were regaled with a performance of “La Malade Imaginaire,” the last of Moliere’s comedies. For the fourth festal day, the twenty-eighth of July, the King commanded a fete of surpassing beauty. The feast was laid in the center of the Theatre-d’Eau. The steps forming the amphitheater served as tables for the arrangement of the viands. Orange trees heavy with blossoms and golden fruit, apple trees, apricot trees, trees laden with peaches, and tall oleanders--all set out in ornamental tubs; three hundred vessels of fine porcelain filled with fruit; one hundred and twenty baskets of dried preserves; four hundred crystal cups containing ices, an uncounted number of carafes sparkling with rare liqueurs--all created a picture of colorful luxury, which, we are assured, struck those that looked upon it as “most agreeable.” Threading their musical murmurings through all the laughter and badinage, the tos'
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
 <div class="rh"><span>THE STORY OF VERSAILLES.</span><span>112</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">ORDER OF THE PROCESSION.</div>
 <div class="t2">The first day. Versailles, the 7th of May, 1664.</div>
 <div class="o" style="text-align:center;text-indent:0">The Chariot of Apollo, followed by the Seasons:</div>
 <table style="width:100%"><tr><td>Spring</td><td class='r'>on a Spanish horse</td></tr><tr><td>Summer</td><td class='r'>on an elephant</td></tr><tr><td>Autumn</td><td class='r'>on a camel</td></tr><tr><td>Winter</td><td class='r'>on a bear</td></tr></table>
 <div class="g">The 12th of May: Tartuffe, by M. de Molière. Banned shortly after.</div>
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
 <p class="cap">Alcina’s palace, as the spell broke.</p>
 <div class="foot"><span>THE ENCHANTED ISLAND, VERSAILLES, 1664</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-isle.png" alt=""><span>READ THE STORY!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-isle.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-isle.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"isle-back.png")); b.close()
print("ok")
