import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = 'When Jefferson was President, the agricultural town of Cheshire, in Western Massachusetts, which had been drilled by its Democratic pastor, named Leland, into the unanimous support of the Sage of Monticello, determined to present him with the biggest cheese that had ever been seen. So on a given day every cow-owner brought his quota of freshly made curd to a large cider-press, which had been converted into a cheese-press, and in which a cheese was pressed that weighted one thousand six hundred pounds. It was brought to Washington in the following winter on a sled, under the charge of Parson Leland, and in the name of the people of Cheshire, was formally presented to President Jefferson in the then unfinished East Room. Jefferson, of course, returned thanks, and after having a great wedge cut from the cheese, to send back to the donors, he invited all present to help themselves. The cheese was variegated in appearance, owing to so many dairies having contributed the curd, but the flavor was pronounced the best ever tasted in Washington. Jackson’s admirers thought that every honor which Jefferson had ever received should be paid to him, so some of them, residing in a rural district of New York, got up, under the superintendence of a Mr. Meacham, a mammoth cheese for “Old Hickory.” After having been exhibited at New York, Philadelphia, and Baltimore, it was kept for some time in the vestibule at the White House, and was finally cut at an afternoon reception on the 22d of February, 1837. For hours did a crowd of men, women, and boys hack at the cheese, many taking large hunks of it away with them. When they commenced, the cheese weighted one thousand four hundred pounds, and only a small piece was saved for the President’s use. The air was redolent with cheese, the carpet was slippery with cheese, and nothing else was talked about at Washington that day. Even the scandal about the wife of the President’s Secretary of War was forgotten in the tumultuous jubilation of that grand occasion. General Jackson received that day for the last time at the White House, and was so feeble that he had to remain seated. Mrs. Donelson stood on one side, and on the other was Van Buren, who was inaugurated as President a fortnight later. [Facsimile] your obt. sert. William R. King WILLIAM RUFUS KING was born in North Carolina, April 1st, 1786; was a Representative in Congress from Alabama from November 4th, 1811, until he resigned to accompany William Pinkney to Russia as Secretary of Legation, April 23d, 1816; was United States Senator from Alabama from March 4th, 1819, until he resigned to go as Minister to France, April 9th, 1844; was again United States Senator from December 7th, 1846 to March 4th, 1853; was elected Vice- President on the Pierce ticket in 1852, as a Democrat, receiving two hundred and fifty-four electoral votes, against forty-two electoral votes for W. R. Graham, a Whig; having gone to Europe for his health, he took the oath of office near Havana, March 4th, 1853; returning to his home at Catawba, Alabama, where he died, April 18th, 1853, the day following his arrival. CHAPTER XIV. VAN BUREN’S STORMY ADMINISTRATION. While the electoral votes for the eighth President of the United States were being counted, in the presence of the two Houses of Congress, Senator Clay remarked to the Vice-President Van Buren, with courteous significance, “It is a cloudy day, sir!” “The sun will shine on the 4th of March, sir!” was the Little Magician’s confident reply. The prediction was fulfilled, for on Van Buren’s inaugural morning, March 4th, 1837, the sun shone brightly, and there was not a cloud to be seen. Washington was crowded with strangers from all parts of the country, and in anticipation of the time set for the ceremony great numbers began to direct their way at an early hour to the Capitol. Congregating before the eastern portico of the Capitol, the dense mass of humanity reminded those who had traveled abroad of the assembled multitude in front of St. Peter’s on Easter Sunday waiting to receive the Papal blessing. President Jackson and President-elect Van Buren were escorted from the White House to the Capitol by a volunteer brigade of cavalry and infantry and by several Democratic political organizations. General Jackson and his successor rode in an elegant phaeton, constructed of oak from the original timber of the frigate Constitution. It had been made at Amherst, Massachusetts, and was presented by sixty admirers. It had one seat, holding two persons, and a high box for the driver in front, bordered with a deep hammer- cloth. The unpainted wood was highly polished, and its fine grain was brought out by a coat of varnish, while on a panel on either side was a representation of “Old Ironsides” under full sail. The phaeton was drawn by General Jackson’s four iron-grey carriage- horses, with elaborate brass-mounted harness. Arriving at the Capitol, General Jackson and Mr. Van Buren went to the Senate Chamber, where they witnessed Colonel Johnson take his oath of office as Vice-President. They then repaired to a platform erected over the steps of the eastern portico, followed by the Diplomatic Corps, the Senators, and the principal executive officers. A cheer greeted the old hero, who had risen from a sick-bed, against the protest of his physician, that he might grace the scene, and a smile of satisfaction lit up his wan, stern features as he stood leaning on his cane with one hand and holding with the other his crape-bound white fur hat, while he acknowledged the compliment paid him by a succession of bows. Mr. Van Buren then advanced to the front of the platform, and with impressive dignity read in a clear, distinct voice his inaugural address. His manner and emphasis were excellent, yet the effect upon the multitude was not what might have been expected from so great a collection of men devoted to his support. When he had concluded Chief Justice Taney administ'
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
 <div class="rh"><span>PERLEY’S REMINISCENCES.</span><span>196</span></div>
  <p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">THE MAMMOTH CHEESE.</div>
 <div class="t2">From the dairy of Col. Thomas Meacham, Sandy Creek, New York.</div>
 <table style="width:100%"><tr><td>Weight</td><td class='r'>fourteen hundred pounds</td></tr><tr><td>Across</td><td class='r'>four feet</td></tr><tr><td>Thick</td><td class='r'>two feet</td></tr><tr><td>Milk</td><td class='r'>four days, a hundred and fifty cows</td></tr><tr><td>Aged</td><td class='r'>in the vestibule, about two years</td></tr></table>
 <div class="g">Saved for the President’s use: a small piece.</div>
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
 <p class="cap">Poll, attending to what was left.</p>
 <div class="foot"><span>THE PRESIDENT’S CHEESE, 1837</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-cheese.png" alt=""><span>SAY CHEESE!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-cheese.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-cheese.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"cheese-back.png")); b.close()
print("ok")
