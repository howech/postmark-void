import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = 'On the last day of May Charles took ship at Sandwich for Flanders. Henry embarked at Dover for France. The painting at Hampton Court depicting the scene has, like almost every other picture of Henry\'s reign, been ascribed to Holbein; but six years were to pass before the great artist visited England. The King himself is represented as being on board the four-masted Henry Grace a Dieu, commonly called the Great Harry, the finest ship afloat; though the vessel originally fitted out for his passage was the Katherine Pleasaunce. At eleven o\'clock he landed at Calais. On Monday, the 4th of June, Henry and all his Court proceeded to Guisnes. There a temporary palace of art had been erected, the splendour of which is inadequately set forth in pages upon pages of contemporary descriptions. One Italian likened it to the palaces described in Boiardo\'s Orlando Innamorato and Ariosto\'s Orlando Furioso; another declared that it could not have been better designed by Leonardo da Vinci himself. Everything was in harmony with this architectural pomp. Wolsey was accompanied, it was said in Paris, by two hundred gentlemen clad in crimson velvet, and had a body-guard of two hundred archers. He was himself clothed in crimson satin from head to foot, his mule was covered with crimson velvet, and her trappings were all of gold. Henry, "the most goodliest prince that ever reigned over the realm of England," appeared even to Frenchmen as a very handsome prince, "honnete, hault et droit," in manner gentle and gracious, rather fat, and--in spite of his Queen--with a red beard, large enough and very becoming. Another eye-witness adds the curious remark that, while Francis was the taller of the two, Henry had the handsomer and more feminine face! On the 7th of June the two Kings started simultaneously from Guisnes and Ardres for their personal meeting in the valley mid-way between the two towns, already known as the Val Dore. The obscure but familiar phrase, Field of Cloth of Gold, is a mistranslation of the French Camp du Drap d\'Or. As they came in sight a temporary suspicion of French designs seized the English, but it was overcome. Henry and Francis rode forward alone, embraced each other first on horseback and then again on foot, and made show of being the closest friends in Christendom. On Sunday the 10th Henry dined with the French Queen, and Francis with Catherine of Aragon. The following week was devoted to tourneys, which the two Kings opened by holding the field against all comers. The official accounts are naturally silent on the royal wrestling match, recorded in French memoirs and histories. On the 17th Francis, as a final effort to win Henry\'s alliance, paid a surprise visit to him at breakfast with only four attendants. The jousts were concluded with a solemn mass said by Wolsey in a chapel built on the field. The Cardinal of Bourbon presented the Gospel to Francis to kiss; he refused, offering it to Henry who was too polite to accept the honour. The same respect for each other\'s dignity was observed with the Pax, and the two Queens behaved with a similarly courteous punctilio. After a friendly dispute as to who should kiss the Pax first, they kissed each other instead. On the 24th Henry and Francis met to interchange gifts, to make their final professions of friendship, and to bid each other adieu. Francis set out for Abbeville, and Henry returned to Calais. The Field of Cloth of Gold was the last and most gorgeous display of the departing spirit of chivalry; it was also perhaps the most portentous deception on record. "These sovereigns," wrote a Venetian, "are not at peace. They adapt themselves to circumstances, but they hate each other very cordially." Beneath the profusion of friendly pretences lay rooted suspicions and even deliberate hostile intentions. Before Henry left England the rumour of ships fitting out in French ports had stopped preparations for the interview; and they were not resumed till a promise under the broad seal of France was given that no French ship should sail before Henry\'s return. On the eve of the meeting Henry is said to have discovered that three or four thousand French troops were concealed in the neighbouring country; (p. 143) he insisted on their removal, and Francis\'s unguarded visit to Henry was probably designed to disarm the English distrust. No sooner was Henry\'s back turned than the French began the fortification of Ardres, while Henry on his part went to Calais to negotiate a less showy but genuine friendship with Charles. No such magnificence adorned their meeting as had been displayed at the Field of Cloth of Gold, but its solid results were far more lasting. On 10th July Henry rode to Gravelines where the Emperor was waiting. On the 11th they returned together to Calais, where during a three days\' visit the negotiations begun at Canterbury were completed. The ostensible purport of the treaty signed on the 14th was to bind Henry to proceed no further in the marriage between the Princess Mary and the Dauphin, and Charles no further in that between himself and Francis\'s daughter, Charlotte. But more topics were discussed than appeared on the surface; and among them was a proposal to marry Mary to the Emperor himself. The design proves that Henry and Wolsey had already made up their minds to side with Charles, whenever his disputes with Francis should develop into open hostilities. [Footnote 393: Ven. Cal., iii., 119.] [Footnote 394: L. and P., iii., 836, 842, 843.] [Footnote 395: Ven. Cal., iii., 80.] [Footnote 396: Ibid., iii., 90.] [Footnote 397: Ibid., iii., 121.] [Footnote 398: L. and P., iii., 914.] [Footnote 399: Ibid., iii., 1149, 1150.] That consummation could not be far off. Charles had scarcely turned his back upon Spain when murmurs of disaffection were heard through the length and breadth of the land; and while he was discussing with Henry at Calais the prospects of a war with France, his commons in Spain broke out into open revolt. The rising had attained'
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
.qr{{position:absolute;left:40px;top:0;width:123.0px;background:{PAPER};padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:123.0px;height:123.0px;display:block;image-rendering:pixelated}}
.slip .o{{font-size:12.5px;line-height:17px;text-align:justify;text-indent:1.2em;margin-bottom:4px}}
.slip .m{{font-family:'FellI';font-size:17px;text-align:center;margin:4px 0 6px}}
.slip > *{{opacity:.6}}
</style></head><body>
<div class="page">
 <div class="rh"><span>HENRY VIII.</span><span>141</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">AT THE SIGN OF BACCHUS.</div>
 <div class="t2">The fountain before the palace at Guisnes.</div>
 <div class="m">Faicte bonne chere quy vouldra.</div>
 <div class="o" style="text-align:center;text-indent:0">Red wine, white wine and claret, free to all comers.</div>
 <div class="g">Wrestling, the King of England against the King of France.<br>Won by France, by a fall.</div>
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
 <p class="cap">The English camp at Guînes, and the dragon.</p>
 <div class="foot"><span>THE FIELD OF THE CLOTH OF GOLD, 1520</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-field.png" alt=""><span>READ ALL ABOUT IT!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-field.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-field.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"field-back.png")); b.close()
print("ok")
