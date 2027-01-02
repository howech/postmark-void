import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = "Collecting together my old excavators from the Shemutti and Jehesh (the Arab tribes who inhabit Nimroud and Naifa), and from the tents of a few Jebours who still lingered round the village to glean a scanty subsistence after the harvest, I placed workmen in different parts of the mound. The north-west palace had not been fully explored. Most of the chambers which did not contain sculptured slabs, but were simply built of sundried bricks, had been left unopened. I consequently directed a party of workmen to resume the excavations where they had been formerly abandoned. New trenches were also opened in the ruins of the centre palace, where, as yet, no sculptures had been discovered in their original position against the walls. The high conical mound forming the north-west corner of Nimroud, the pyramid as it has usually been called, had always been an object of peculiar interest, which want of means had hitherto prevented me fully examining. With the exception of a shaft, about forty feet deep, sunk nearly in the centre, and passing through a solid mass of sun-dried bricks, no other opening had been made into this singular ruin. I now ordered a tunnel to be carried into its base on the western face, and on a level with the conglomerate rock upon which it rested. As I ascended the mound next morning I perceived a group of travellers on its summit, their horses picketted in the stubble. Ere I could learn what strangers had thus wandered to this remote region, my hand was seized by the faithful Bairakdar. Beneath, in an excavated chamber, wrapped in his travelling cloak, was Rawlinson deep in sleep, wearied by a long and harassing night's ride. For the first time we met in the Assyrian ruins, and besides the greetings of old friendship there was much to be seen together, and much to be talked over. The fatigues of the journey had, however, brought on fever, and we were soon compelled, after visiting the principal excavations, to take refuge from the heat of the sun in the mud huts of the village. The attack increasing in the evening it was deemed prudent to ride into Mosul at once, and we mounted our horses in the middle of the night. During two days Col. Rawlinson was too ill to visit the excavations at Kouyunjik. On the third we rode together to the mound. After a hasty survey of the ruins we parted, and he continued his journey to Constantinople and to England, to reap the laurels of a well-earned fame. My readers would be wearied were I to relate, day by day, the progress of the excavations, and to record, as they were gradually made, the discoveries in the various ruins. It will give a more complete idea of the results of the researches to describe the sculptured walls of a whole chamber when entirely explored, instead of noting, one by one, as dug out, bas-reliefs which form but part of the same subject. I will, therefore, merely mention that during the months of October and November, my time was spent between Kouyunjik and Nimroud, and that the excavations were carried on at both places without interruption. Mr. Cooper was occupied in drawing the bas-reliefs discovered at Kouyunjik, living in Mosul, and riding over daily to the ruins. To Mr. Hormuzd Rassam, who usually accompanied me in my journeys, were confided, as before, the general superintendence of the operations, the payment of the workmen, the settlement of disputes, &c. His services were invaluable, and of the greatest consequence to the success of my labors. The Arab workmen were divided into several classes, and their wages varied according to their respective occupations, as well as according to the time of year. They were generally paid weekly by Hormuzd. The diggers, who were exposed to very severe labor, and even to considerable risk, received from two piastres and a half to three piastres (from 5d. to 6d.) a-day; those who filled the baskets from two piastres to two and a half; and the general workmen from one and a half to two piastres. The earth, when removed, was sifted by boys, who earned about one piastre for their day's labor. These wages may appear low, but they are amply sufficient for the support of a family in a country where the camel-load of wheat (nearly 480 lbs."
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
.qr{{position:absolute;left:40px;top:0;width:110px;background:{PAPER};padding-bottom:5px;display:flex;flex-direction:column;align-items:center;gap:1px;font-weight:500;font-size:9px;letter-spacing:1.2px;line-height:1.25;text-align:center}} .qr img{{width:110px;height:110px;display:block}}
.slip > *{{opacity:.6}}
</style></head><body>
<div class="page">
 <div class="rh"><span>DISCOVERIES AT NINEVEH.</span><span>117</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">THE KING’S PROVISIONS.</div>
 <div class="t2">For the feast at Kalhu. Ten days.</div>
 <div class="cols"><table><tr><td>Fattened oxen</td><td class='r'>1,000</td></tr><tr><td>Calves</td><td class='r'>1,000</td></tr><tr><td>Sheep of the stable</td><td class='r'>10,000</td></tr><tr><td>Lambs</td><td class='r'>15,000</td></tr><tr><td>Stags</td><td class='r'>500</td></tr><tr><td>Gazelles</td><td class='r'>500</td></tr><tr><td>Ducks</td><td class='r'>1,000</td></tr><tr><td>Geese</td><td class='r'>500</td></tr></table><table><tr><td>Doves</td><td class='r'>20,000</td></tr><tr><td>Fish</td><td class='r'>10,000</td></tr><tr><td>Jerboa</td><td class='r'>10,000</td></tr><tr><td>Eggs</td><td class='r'>10,000</td></tr><tr><td>Loaves of bread</td><td class='r'>10,000</td></tr><tr><td>Jars of beer</td><td class='r'>10,000</td></tr><tr><td>Skins of wine</td><td class='r'>10,000</td></tr></table></div>
 <div class="g">Guests: 69,574. Sent home healthy and happy.</div>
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
 <p class="cap">The throne-room courtyard, Northwest Palace.</p>
 <div class="foot"><span>THE FEAST AT KALHU, 879 B.C.</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-kalhu.png" alt=""><span>READ THE STELE!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-kalhu.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-kalhu.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"kalhu-back.png")); b.close()
print("ok")
