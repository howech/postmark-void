# Stamp version: lettering converted to outlines, placed exactly where Chrome lays it out
import re, os, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from playwright.sync_api import sync_playwright
s=open('/home/claude/pv/final/postmark-void-roundel.svg').read().replace('#1f2a44','#000000')
s=s.replace('r="134" stroke-width="1"','r="134" stroke-width="1.6"')
s=s.replace('x="151.5" y="112"','x="151.7" y="112"').replace('font-size="13" letter-spacing="3"','font-size="16" letter-spacing="3.4"')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page()
    pg.set_content('<html><body>'+s+'</body></html>'); pg.wait_for_timeout(600)
    T=pg.evaluate('''()=>[...document.querySelectorAll("svg text")].map(t=>{const n=t.getNumberOfChars();const out=[];for(let i=0;i<n;i++){const p=t.getStartPositionOfChar(i);out.push([t.textContent[i],p.x,p.y,t.getRotationOfChar(i)])}return {fam:t.getAttribute("font-family"),size:+t.getAttribute("font-size"),chars:out}})''')
    b.close()
fonts={"PV Garamond":TTFont(os.path.expanduser("~/.fonts/PVGaramond.ttf")),"PV Oswald":TTFont(os.path.expanduser("~/.fonts/PVOswald.ttf"))}
paths=[]
import math
for t in T:
    f=fonts[t['fam']]; gs=f.getGlyphSet(); cm=f.getBestCmap(); k=t['size']/f['head'].unitsPerEm
    for ch,x,y,rot in t['chars']:
        if ch==' ': continue
        a=math.radians(rot); c,sn=math.cos(a),math.sin(a)
        # glyph units -> scale(k,-k) -> rotate(rot) -> translate(x,y)
        m=(k*c, k*sn, k*sn, -k*c, x, y)
        pen=SVGPathPen(gs); gs[cm[ord(ch)]].draw(TransformPen(pen,m))
        d=pen.getCommands()
        if d: paths.append(d)
body=re.sub(r'<text.*?</text>','',s,flags=re.S)
body=re.sub(r'<defs>.*?</defs>','',body,flags=re.S)
body=body.replace('width="1200" height="1200"','width="1.5in" height="1.5in"').replace('viewBox="0 0 300 300"','viewBox="6.5 6.5 287 287"')
body=body.replace('</svg>','<path fill="#000000" d="'+' '.join(paths)+'"></path></svg>')
open('postmark-void-stamp.svg','w').write(body)
print(len(paths),'glyphs')
