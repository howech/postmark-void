import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path("/home/claude/parties"); F="file:///home/claude/fonts/"
INK="#3e2238"; PAPER="#efe5cc"
ramus = 'The ball was only just beginning as Kitty and her mother walked up the great staircase, flooded with light, and lined with flowers and footmen in powder and red coats. From the rooms came a constant, steady hum, as from a hive, and the rustle of movement; and while on the landing between trees they gave last touches to their hair and dresses before the mirror, they heard from the ballroom the careful, distinct notes of the fiddles of the orchestra beginning the first waltz. A little old man in civilian dress, arranging his gray curls before another mirror, and diffusing an odor of scent, stumbled against them on the stairs, and stood aside, evidently admiring Kitty, whom he did not know. A beardless youth, one of those society youths whom the old Prince Shtcherbatsky called “young bucks,” in an exceedingly open waistcoat, straightening his white tie as he went, bowed to them, and after running by, came back to ask Kitty for a quadrille. As the first quadrille had already been given to Vronsky, she had to promise this youth the second. An officer, buttoning his glove, stood aside in the doorway, and stroking his mustache, admired rosy Kitty. Although her dress, her coiffure, and all the preparations for the ball had cost Kitty great trouble and consideration, at this moment she walked into the ballroom in her elaborate tulle dress over a pink slip as easily and simply as though all the rosettes and lace, all the minute details of her attire, had not cost her or her family a moment’s attention, as though she had been born in that tulle and lace, with her hair done up high on her head, and a rose and two leaves on the top of it. When, just before entering the ballroom, the princess, her mother, tried to turn right side out of the ribbon of her sash, Kitty had drawn back a little. She felt that everything must be right of itself, and graceful, and nothing could need setting straight. It was one of Kitty’s best days. Her dress was not uncomfortable anywhere; her lace berthe did not droop anywhere; her rosettes were not crushed nor torn off; her pink slippers with high, hollowed-out heels did not pinch, but gladdened her feet; and the thick rolls of fair chignon kept up on her head as if they were her own hair. All the three buttons buttoned up without tearing on the long glove that covered her hand without concealing its lines. The black velvet of her locket nestled with special softness round her neck. That velvet was delicious; at home, looking at her neck in the looking-glass, Kitty had felt that that velvet was speaking. About all the rest there might be a doubt, but the velvet was delicious. Kitty smiled here too, at the ball, when she glanced at it in the glass. Her bare shoulders and arms gave Kitty a sense of chill marble, a feeling she particularly liked. Her eyes sparkled, and her rosy lips could not keep from smiling from the consciousness of her own attractiveness. She had scarcely entered the ballroom and reached the throng of ladies, all tulle, ribbons, lace, and flowers, waiting to be asked to dance—Kitty was never one of that throng—when she was asked for a waltz, and asked by the best partner, the first star in the hierarchy of the ballroom, a renowned director of dances, a married man, handsome and well-built, Yegorushka Korsunsky. He had only just left the Countess Bonina, with whom he had danced the first half of the waltz, and, scanning his kingdom—that is to say, a few couples who had started dancing—he caught sight of Kitty, entering, and flew up to her with that peculiar, easy amble which is confined to directors of balls. Without even asking her if she cared to dance, he put out his arm to encircle her slender waist. She looked round for someone to give her fan to, and their hostess, smiling to her, took it. “How nice you’ve come in good time,” he said to her, embracing her waist; “such a bad habit to be late.” Bending her left hand, she laid it on his shoulder, and her little feet in their pink slippers began swiftly, lightly, and rhythmically moving over the slippery floor in time to the music. “It’s a rest to waltz with you,” he said to her, as they fell into the first slow steps of the waltz. “It’s exquisite—such lightness, precision.'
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

.slip{{position:absolute;left:92px;top:122px;width:292px;padding:7px;transform:rotate(1.6deg);background:rgba(245,240,228,.96);box-shadow:0 0 0 1px rgba(92,70,48,.17)}} .ib{{border:1px solid rgba(62,34,56,.32);outline:1px solid rgba(62,34,56,.22);outline-offset:-5px;padding:12px 12px 10px;text-align:center;color:rgba(62,34,56,.55);font-family:'Fell'}} .i0{{font-size:15px;letter-spacing:1px}} .i1{{font-size:15px;letter-spacing:4px;margin:6px 0 0}} .i2{{font-family:'FellI';font-size:12px;line-height:16px}} .i3{{font-family:'Playfair Display';font-style:italic;font-weight:600;font-size:28px;margin:1px 0 3px}} .rule{{width:60px;height:1px;background:rgba(62,34,56,.3);margin:8px auto 6px}} .i4{{font-size:10.5px;letter-spacing:.5px;line-height:14px}}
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
 <div class="rh"><span>ANNA KARENINA.</span><span>83</span></div>
  <p>{ramus}</p>
</div>
<div class="slip"><div class="ib">
 <div class="i0">The American Ambassador</div>
 <div class="i2">requests the pleasure of your company<br>at a</div>
 <div class="i3">Spring Festival</div>
 <div class="i2">on Wednesday, the twenty-fourth of April,<br>nineteen hundred and thirty-five</div>
 <div class="i1">SPASO HOUSE</div>
 <div class="rule"></div>
 <div class="i4">Spasopeskovsky Square, Moscow. Black tie.<br>R.S.V.P.</div>
</div></div>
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
 <p class="cap">The chandelier hall, before the doors opened.</p>
 <div class="foot"><span>THE SPRING FESTIVAL, MOSCOW, 1935</span></div>
 <div class="qr"><img src="file:///home/claude/parties/qr-spaso.png" alt=""><span>READ THE STORY!</span></div>
</div>
<script>document.fonts.ready.then(()=>{{const c=document.querySelector('.card').getBoundingClientRect();const q=document.querySelector('.qr');q.style.top='396px';let L=q.querySelector('span').getBoundingClientRect();q.style.top=(396-(L.bottom-c.top-484))+'px';L=q.querySelector('span').getBoundingClientRect();const cap=document.querySelector('.cap');const ch=cap.getBoundingClientRect().height;const ct=L.bottom-c.top-(ch-4)+4;cap.style.top=ct+'px';const ft=document.querySelector('.foot');const fh=ft.getBoundingClientRect().height;ft.style.top=(ct-fh-2)+'px';document.title='done'}});</script>
</body></html>"""
(D/"back-spaso.html").write_text(HTML)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":918,"height":618},device_scale_factor=2)
    pg.goto(f"file://{D/'back-spaso.html'}"); pg.wait_for_function("document.title==='done'"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(D/"spaso-back.png")); b.close()
print("ok")
