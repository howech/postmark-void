import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = "The Spanish government expressed warm gratitude for this seasonable assistance, and presented to the English Admiral a jewel which was popularly said to be worth near twenty thousand pounds sterling. There was no difficulty in finding such a jewel among the hoards of gorgeous trinkets which had been left by Charles the Fifth and Philip the Second to a degenerate race. But, in all that constitutes the true wealth of states, Spain was poor indeed. Her treasury was empty; her arsenals were unfurnished; her ships were so rotten that they seemed likely to fly asunder at the discharge of their own guns. Her ragged and starving soldiers often mingled with the crowd of beggars at the doors of convents, and battled there for a mess of pottage and a crust of bread. Russell underwent those trials which no English commander whose hard fate it has been to cooperate with Spaniards has escaped. The Viceroy of Catalonia promised much, did nothing, and expected every thing. He declared that three hundred and fifty thousand rations were ready to be served out to the fleet at Carthagena. It turned out that there were not in all the stores of that port provisions sufficient to victual a single frigate for a single week. Yet His Excellency thought himself entitled to complain because England had not sent an army as well as a fleet, and because the heretic Admiral did not choose to expose the fleet to utter destruction by attacking the French under the guns of Toulon. Russell implored the Spanish authorities to look well to their dockyards, and to try to have, by the next spring, a small squadron which might at least be able to float; but he could not prevail on them to careen a single ship. He could with difficulty obtain, on hard conditions, permission to send a few of his sick men to marine hospitals on shore. Yet, in spite of all the trouble given him by the imbecility and ingratitude of a government which has generally caused more annoyance to its allies than to its enemies, he acquitted himself well. It is but just to him to say that, from the time at which he became First Lord of the Admiralty, there was a decided improvement in the naval administration. Though he lay with his fleet many months near an inhospitable shore, and at a great distance from England, there were no complaints about the quality or the quantity of provisions. The crews had better food and drink than they had ever had before; comforts which Spain did not afford were supplied from home; and yet the charge was not greater than when, in Torrington's time, the sailor was poisoned with mouldy biscuit and nauseous beer. As almost the whole maritime force of France was in the Mediterranean, and as it seemed likely that an attempt would be made on Barcelona in the following year, Russell received orders to winter at Cadiz. In October he sailed to that port; and there he employed himself in refitting his ships with an activity unintelligible to the Spanish functionaries, who calmly suffered the miserable remains of what had once been the greatest navy in the world to rot under their eyes. Along the eastern frontier of France the war during this year seemed to languish. In Piedmont and on the Rhine the most important events of the campaign were petty skirmishes and predatory incursions. Lewis remained at Versailles, and sent his son, the Dauphin, to represent him in the Netherlands; but the Dauphin was placed under the tutelage of Luxemburg, and proved a most submissive pupil. During several months the hostile armies observed each other. The allies made one bold push with the intention of carrying the war into the French territory; but Luxemburg, by a forced march, which excited the admiration of persons versed in the military art, frustrated the design. William on the other hand succeeded in taking Huy, then a fortress of the third rank. No battle was fought; no important town was besieged; but the confederates were satisfied with their campaign. Of the four previous years every one had been marked by some great disaster. In 1690 Waldeck had been defeated at Fleurus. In 1691 Mons had fallen. In 1692 Namur had been taken in sight of the allied army; and this calamity had been speedily followed by the defeat of Steinkirk. In 1693 the battle of Landen had been lost; and Charleroy had submitted to the conqueror. At length in 1694 the tide had begun to turn. The French arms had made no progress. What had been gained by the allies was indeed not much; but the smallest gain was welcome to those whom a long run of evil fortune had discouraged. In England, the general opinion was that, notwithstanding the disaster in Camaret Bay, the war was on the whole proceeding satisfactorily both by land and by sea. But some parts of the internal administration excited, during this autumn, much discontent. Since Trenchard had been appointed Secretary of State, the Jacobite agitators had found their situation much more unpleasant than before. Sidney had been too indulgent and too fond of pleasure to give them much trouble. Nottingham was a diligent and honest minister; but he was as high a Tory as a faithful subject of William and Mary could be; he loved and esteemed many of the nonjurors; and, though he might force himself to be severe when nothing but severity could save the State, he was not extreme to mark the transgressions of his old friends; nor did he encourage talebearers to come to Whitehall with reports of conspiracies. But Trenchard was both an active public servant and an earnest Whig. Even if he had himself been inclined to lenity, he would have been urged to severity by those who surrounded him. He had constantly at his side Hugh Speke and Aar"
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
.qr{{position:absolute;left:40px;top:0;width:110px;background:{PAPER};padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:112.5px;height:112.5px;display:block;image-rendering:pixelated}}
.slip .o{{font-size:12.5px;line-height:17px;text-align:justify;text-indent:1.2em;margin-bottom:4px}}
.slip > *{{opacity:.6}}
</style></head><body>
<div class="page">
 <div class="rh"><span>HISTORY OF ENGLAND.</span><span>214</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">ORDERS FOR THE FLEET.</div>
 <div class="t2">Cadiz, the 25th of December, 1694.</div>
 <div class="o">The Admiral presents his compliments to the Captains and Officers of the Fleet, and desires their company in the garden this afternoon at two o’clock.</div>
 <div class="o">Cups will be provided. No boats will be required, save one.</div>
 <div class="g">Punch will be served until the fountain runs dry.</div>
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
 <p class="cap">The fountain, before the fleet came ashore.</p>
 <div class="foot"><span>ADMIRAL RUSSELL’S PUNCH, CÁDIZ, 1694</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-punch.png" alt=""><span>MEET THE ADMIRAL!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-punch.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-punch.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"punch-back.png")); b.close()
print("ok")
