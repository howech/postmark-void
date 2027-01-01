import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/poe"); F="file:///home/claude/fonts/"
INK="#3d1f1f"; PAPER="#efe5cc"
ramus = 'Extraordinary Murders.—This morning, about three o’clock, the inhabitants of the Quartier St. Roch were aroused from sleep by a succession of terrific shrieks, issuing, apparently, from the fourth story of a house in the Rue Morgue, known to be in the sole occupancy of one Madame L’Espanaye, and her daughter, Mademoiselle Camille L’Espanaye. After some delay, occasioned by a fruitless attempt to procure admission in the usual manner, the gateway was broken in with a crowbar, and eight or ten of the neighbors entered accompanied by two gendarmes. By this time the cries had ceased; but, as the party rushed up the first flight of stairs, two or more rough voices in angry contention were distinguished and seemed to proceed from the upper part of the house. As the second landing was reached, these sounds, also, had ceased and everything remained perfectly quiet. The party spread themselves and hurried from room to room. Upon arriving at a large back chamber in the fourth story, (the door of which, being found locked, with the key inside, was forced open,) a spectacle presented itself which struck every one present not less with horror than with astonishment. “The apartment was in the wildest disorder—the furniture broken and thrown about in all directions. There was only one bedstead; and from this the bed had been removed, and thrown into the middle of the floor. On a chair lay a razor, besmeared with blood. On the hearth were two or three long and thick tresses of grey human hair, also dabbled in blood, and seeming to have been pulled out by the roots. Upon the floor were found four Napoleons, an ear-ring of topaz, three large silver spoons, three smaller of métal d’Alger, and two bags, containing nearly four thousand francs in gold. The drawers of a bureau, which stood in one corner were open, and had been, apparently, rifled, although many articles still remained in them. A small iron safe was discovered under the bed (not under the bedstead). It was open, with the key still in the door. It had no contents beyond a few old letters, and other papers of little consequence. “Of Madame L’Espanaye no traces were here seen; but an unusual quantity of soot being observed in the fire-place, a search was made in the chimney, and (horrible to relate!) the corpse of the daughter, head downward, was dragged therefrom; it having been thus forced up the narrow aperture for a considerable distance. The body was quite warm. Upon examining it, many excoriations were perceived, no doubt occasioned by the violence with which it had been thrust up and disengaged. Upon the face were many severe scratches, and, upon the throat, dark bruises, and deep indentations of finger nails, as if the deceased had been throttled to death. “After a thorough investigation of every portion of the house, without farther discovery, the party made its way into a small paved yard in the rear of the building, where lay the corpse of the old lady, with her throat so entirely cut that, upon an attempt to raise her, the head fell off. The body, as well as the head, was fearfully mutilated—the former so much so as scarcely to retain any semblance of humanity. “To this horrible mystery there is not as yet, we believe, the slightest clew.” The next day’s paper had these additional particulars. “The Tragedy in the Rue Morgue.—Many individuals have been examined in relation to this most extraordinary and frightful affair” [The word ‘affaire’ has not yet, in France, that levity of import which it conveys with us], “but nothing whatever has transpired to throw light upon it. We give below all the material testimony elicited. “Pauline Dubourg, laundress, deposes that she has known both the deceased for three years, having washed for them during that period. The old lady and her daughter seemed on good terms—very affectionate towards each other. They were excellent pay. Could not speak in regard to their mode or means of living. Believed that Madame L. told fortunes for a living. Was reputed to have money put by. Never met any persons in the house when she called for the clothes or took them home. Was sure that they had no servant in employ. There appeared to be no furniture in any part of the building except in the fourth story. “Pierre Moreau, tobacconist, deposes that he has been in the habit of selling small quantities of tobacco and snuff to Madame L’Espanaye for nearly four years. Was born in the neighborhood, and has always resided there. The deceased and her daughter had occupied the house in which the corpses were found, for more than six years. It was formerly occupied by a jeweller, who under-let the upper rooms to various persons.'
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
.page p{{margin:0;font-size:12.5px;line-height:17px;text-align:justify;column-count:3;column-gap:22px;column-rule:1px solid rgba(92,70,48,.4);text-indent:1.4em}}

.slip{{position:absolute;left:84px;top:138px;width:290px;padding:9px 14px 10px;transform:rotate(1.6deg);background:rgba(241,233,211,.95);box-shadow:0 0 0 1px rgba(92,70,48,.17);color:rgba(50,36,28,.6);font-family:'Fell'}} .slip .t1{{text-align:center;font-size:13.5px;letter-spacing:2.5px}} .slip .t2{{text-align:center;font-family:'FellI';font-size:11px;margin-bottom:5px;padding-bottom:4px;border-bottom:1px solid rgba(92,70,48,.3)}} .slip table{{width:100%;border-collapse:collapse;font-size:12.5px;line-height:19px}} .slip td{{padding:0;border-bottom:1px dotted rgba(92,70,48,.3);text-align:left;vertical-align:baseline}} .slip td.r{{text-align:right}} .slip .hw{{font-family:'Hand';font-size:16px;margin-top:5px;text-align:right}}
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
 <div class="rh"><span>No. 1,204.</span><span>GAZETTE DES TRIBUNAUX.</span><span>PARIS.</span></div>
  <h2 style="font-size:30px;letter-spacing:3px;margin:6px 0 2px">Gazette des Tribunaux</h2><div class="sub" style="border-bottom:3px double rgba(92,70,48,.5);padding-bottom:4px">Journal de Jurisprudence et des Débats Judiciaires.</div><p>{ramus}</p>
</div>
<div class="slip">
 <div class="t1">PRÉFECTURE DE POLICE.</div>
 <div class="t2">Rue Morgue, au quatrième. Objets trouvés sur le plancher.</div>
 <table>
  <tr><td>Napoléons</td><td class="r">4</td></tr>
  <tr><td>Boucle d’oreille, topaze</td><td class="r">1</td></tr>
  <tr><td>Cuillers d’argent, grandes</td><td class="r">3</td></tr>
  <tr><td>Cuillers, <i>métal d’Alger</i></td><td class="r">3</td></tr>
  <tr><td>Sacs, or, env. 4 000 francs</td><td class="r">2</td></tr>
 </table>
 <div class="hw">Rien de volé. — G.</div>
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
 <p class="cap">A large back chamber, the fourth storey.</p>
 <div class="foot"><span>THE MURDERS IN THE RUE MORGUE</span></div>
 <div class="qr"><img src="file:///home/claude/poe/qr-morgue.png" alt=""><span>READ THE STORY!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-morgue.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-morgue.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"morgue-back.png")); b.close()
print("ok")
